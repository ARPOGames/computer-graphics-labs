import tkinter as tk
from tkinter import ttk
import math

TETRA=([(1,1,1),(-1,-1,1),(-1,1,-1),(1,-1,-1)],[(0,1,2),(0,3,1),(0,2,3),(1,3,2)])
OCTA=([(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)],[(0,2,4),(2,1,4),(1,3,4),(3,0,4),(2,0,5),(1,2,5),(3,1,5),(0,3,5)])
def rotate(p,ax,ay):
    x,y,z=p; y,z=y*math.cos(ax)-z*math.sin(ax),y*math.sin(ax)+z*math.cos(ax); x,z=x*math.cos(ay)+z*math.sin(ay),-x*math.sin(ay)+z*math.cos(ay); return x,y,z
class App:
    def __init__(self,r):
        r.title('ЛР 11 — Проекции, вариант 5');bar=ttk.Frame(r,padding=8);bar.pack(fill='x')
        self.proj=tk.StringVar(value='Центральная');ttk.Combobox(bar,textvariable=self.proj,values=['Центральная','Ортогональная'],state='readonly',width=18).pack(side='left')
        ttk.Label(bar,text='Поворот X').pack(side='left',padx=(10,3));self.ax=tk.IntVar(value=24);ttk.Scale(bar,from_=-180,to=180,variable=self.ax,command=lambda _:self.draw(),length=170).pack(side='left')
        ttk.Label(bar,text='Поворот Y').pack(side='left',padx=(10,3));self.ay=tk.IntVar(value=-28);ttk.Scale(bar,from_=-180,to=180,variable=self.ay,command=lambda _:self.draw(),length=170).pack(side='left')
        self.c=tk.Canvas(r,width=1000,height=560,bg='white');self.c.pack(padx=8,pady=8);self.proj.trace_add('write',lambda *_:self.draw());self.draw()
    def draw_one(self,geometry,cx,title):
        vs,faces=geometry;ax,ay=math.radians(self.ax.get()),math.radians(self.ay.get());persp=self.proj.get()=='Центральная';pts=[]
        for p in vs:
            x,y,z=rotate(p,ax,ay); f=3.8/(3.8-z) if persp else 1;pts.append((cx+x*145*f,280-y*145*f))
        edges=set()
        for face in faces:
            for a,b in zip(face,face[1:]+face[:1]):edges.add(tuple(sorted((a,b))))
        for a,b in edges:self.c.create_line(*pts[a],*pts[b],fill='#294b5a',width=2)
        for x,y in pts:self.c.create_oval(x-4,y-4,x+4,y+4,fill='#e99448',outline='')
        self.c.create_text(cx,525,text=title,font=('Arial',13,'bold'),fill='#477db3')
    def draw(self):
        self.c.delete('all')
        for x in range(0,1001,40):self.c.create_line(x,0,x,560,fill='#eef2f3')
        for y in range(0,561,40):self.c.create_line(0,y,1000,y,fill='#eef2f3')
        self.draw_one(TETRA,260,'Тетраэдр');self.draw_one(OCTA,735,'Октаэдр')
        self.c.create_text(500,25,text=f'{self.proj.get()} проекция · вариант 5',font=('Arial',12,'bold'))
if __name__=='__main__':
    root=tk.Tk();App(root);root.mainloop()
