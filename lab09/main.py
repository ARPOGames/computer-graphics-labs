import tkinter as tk
from tkinter import ttk

W,H=720,440
segments=[((-100,90),(660,320)),((80,330),(650,35)),((220,120),(340,220)),((10,160),(100,360)),((500,210),(790,210))]

def code(p,l,t,r,b): return (1 if p[0]<l else 0)|(2 if p[0]>r else 0)|(4 if p[1]<t else 0)|(8 if p[1]>b else 0)
def cohen(a,b,rect):
    l,t,r,bot=rect; x=list(a); y=list(b)
    for _ in range(16):
        c1,c2=code(x,l,t,r,bot),code(y,l,t,r,bot)
        if not (c1|c2): return x,y
        if c1&c2: return None
        c=c1 or c2
        if c&8: p=[x[0]+(y[0]-x[0])*(bot-x[1])/(y[1]-x[1]),bot]
        elif c&4: p=[x[0]+(y[0]-x[0])*(t-x[1])/(y[1]-x[1]),t]
        elif c&2: p=[r,x[1]+(y[1]-x[1])*(r-x[0])/(y[0]-x[0])]
        else: p=[l,x[1]+(y[1]-x[1])*(l-x[0])/(y[0]-x[0])]
        if c==c1: x=p
        else: y=p
    return None
def midpoint(a,b,rect,depth=0):
    l,t,r,bot=rect; c1,c2=code(a,l,t,r,bot),code(b,l,t,r,bot)
    if not(c1|c2): return a,b
    if c1&c2 or depth>30 or ((a[0]-b[0])**2+(a[1]-b[1])**2)<.25: return None
    m=((a[0]+b[0])/2,(a[1]+b[1])/2); left=midpoint(a,m,rect,depth+1); right=midpoint(m,b,rect,depth+1)
    if left and right:return left[0],right[1]
    return left or right

class App:
    def __init__(self,r):
        r.title('ЛР 9 — Отсечение отрезков'); top=ttk.Frame(r,padding=8);top.pack(fill='x')
        self.alg=tk.StringVar(value='Сазерленд–Коэн');ttk.Combobox(top,textvariable=self.alg,values=['Сазерленд–Коэн','Разбиение средней точкой'],state='readonly',width=28).pack(side='left')
        self.vals=[]
        for label,val in [('X слева','150'),('Y сверху','80'),('Ширина','300'),('Высота','190')]:
            ttk.Label(top,text=label).pack(side='left',padx=(8,2));v=tk.StringVar(value=val);self.vals.append(v);ttk.Entry(top,textvariable=v,width=6).pack(side='left')
        ttk.Button(top,text='Примеры',command=self.reset).pack(side='left',padx=8)
        self.c=tk.Canvas(r,width=W,height=H,bg='white');self.c.pack(padx=8,pady=8);self.status=ttk.Label(r);self.status.pack()
        self.pending=None;self.c.bind('<Button-1>',self.click);self.alg.trace_add('write',lambda *_:self.draw())
        for v in self.vals:v.trace_add('write',lambda *_:self.draw())
        self.draw()
    def reset(self):
        global segments
        segments=[((-100,90),(660,320)),((80,330),(650,35)),((220,120),(340,220)),((10,160),(100,360)),((500,210),(790,210))];self.draw()
    def click(self,e):
        p=(e.x,e.y)
        if self.pending is None:self.pending=p;self.status.config(text='Щёлкните конечную точку отрезка.')
        else:segments.append((self.pending,p));self.pending=None;self.status.config(text=f'Отрезков: {len(segments)}');self.draw()
    def draw(self):
        self.c.delete('all');l,t,w,h=[float(v.get()) for v in self.vals];rect=(l,t,l+w,t+h)
        self.c.create_rectangle(*rect,outline='#477db3',width=2,fill='#edf5fb')
        fn=cohen if self.alg.get()=='Сазерленд–Коэн' else midpoint
        for a,b in segments:
            self.c.create_line(*a,*b,fill='#c7d0d5',width=1);q=fn(a,b,rect)
            if q:self.c.create_line(*q[0],*q[1],fill='#168c82',width=3)
        self.status.config(text=f'{len(segments)} отрезков · видимые фрагменты выделены бирюзовым')

if __name__=='__main__':
    root=tk.Tk();App(root);root.mainloop()
