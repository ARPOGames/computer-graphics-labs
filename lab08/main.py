import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from PIL import Image, ImageDraw, ImageTk
import math

W, H = 480, 320

def demo_image():
    im = Image.new('RGB', (W, H), '#b8dce0')
    d = ImageDraw.Draw(im)
    for y in range(H):
        c = (int(225-45*y/H), int(245-35*y/H), int(238-15*y/H))
        d.line((0, y, W, y), fill=c)
    d.rectangle((35, 38, 175, 125), fill='#17465a')
    d.ellipse((248, 65, 380, 197), fill='#e99448')
    d.polygon([(72, 280), (198, 145), (272, 280)], fill='#168c82')
    d.text((340, 265), 'CG', fill='white', stroke_width=1)
    return im

class App:
    def __init__(self, root):
        self.root = root; root.title('ЛР 8 — Интерполяция и аффинные преобразования')
        self.source = demo_image()
        bar = ttk.Frame(root, padding=8); bar.pack(fill='x')
        ttk.Button(bar, text='Открыть изображение', command=self.open_image).pack(side='left', padx=3)
        self.transform = tk.StringVar(value='Масштабирование')
        ttk.Combobox(bar, textvariable=self.transform, values=['Масштабирование','Поворот','Скос'], state='readonly', width=18).pack(side='left', padx=3)
        self.method = tk.StringVar(value='Билинейная')
        ttk.Combobox(bar, textvariable=self.method, values=['Ближайший сосед','Билинейная','Бикубическая'], state='readonly', width=17).pack(side='left', padx=3)
        self.xv = tk.StringVar(value='1.25'); self.yv = tk.StringVar(value='0.85'); self.angle = tk.StringVar(value='25')
        ttk.Label(bar, text='X').pack(side='left'); ttk.Entry(bar, textvariable=self.xv, width=5).pack(side='left')
        ttk.Label(bar, text='Y').pack(side='left'); ttk.Entry(bar, textvariable=self.yv, width=5).pack(side='left')
        ttk.Label(bar, text='Угол°').pack(side='left'); ttk.Entry(bar, textvariable=self.angle, width=5).pack(side='left')
        ttk.Button(bar, text='Применить', command=self.render).pack(side='left', padx=5)
        self.canvas = tk.Canvas(root, width=1000, height=380, bg='#eef3f4'); self.canvas.pack(padx=8, pady=8)
        self.status = ttk.Label(root, padding=5); self.status.pack()
        self.render()

    def open_image(self):
        name = filedialog.askopenfilename(filetypes=[('Изображения','*.png *.jpg *.jpeg *.bmp *.gif')])
        if name:
            try: self.source = Image.open(name).convert('RGB'); self.render()
            except Exception as e: messagebox.showerror('Ошибка', str(e))

    def render(self):
        try:
            sx, sy, ang = float(self.xv.get()), float(self.yv.get()), math.radians(float(self.angle.get()))
            if self.transform.get() == 'Поворот': a,b,c,d = math.cos(ang), math.sin(ang), -math.sin(ang), math.cos(ang)
            elif self.transform.get() == 'Скос': a,b,c,d = 1, sy, sx, 1
            else: a,b,c,d = sx, 0, 0, sy
            det = a*d-b*c
            if abs(det) < 1e-5: raise ValueError('Матрица преобразования вырождена.')
            A,B,D,E = d/det, -c/det, -b/det, a/det
            cx,cy = self.source.width/2, self.source.height/2
            coeff = (A, B, cx-A*cx-B*cy, D, E, cy-D*cx-E*cy)
            resample = {'Ближайший сосед':Image.Resampling.NEAREST, 'Билинейная':Image.Resampling.BILINEAR, 'Бикубическая':Image.Resampling.BICUBIC}[self.method.get()]
            out = self.source.transform(self.source.size, Image.Transform.AFFINE, coeff, resample=resample)
            self.canvas.delete('all')
            for x, original, label in [(5,self.source,'Исходное изображение'),(510,out,'Результат')]:
                im=original.copy(); im.thumbnail((480,320)); photo = ImageTk.PhotoImage(im); self.canvas.create_image(x,25,anchor='nw',image=photo); setattr(self,'photo'+str(x),photo); self.canvas.create_text(x+240,355,text=label,font=('Arial',12,'bold'))
            self.status.config(text=f'{self.transform.get()} · {self.method.get()} интерполяция')
        except Exception as e: messagebox.showerror('Параметры преобразования', str(e))

if __name__ == '__main__':
    root=tk.Tk(); App(root); root.mainloop()
