import tkinter as tk
from tkinter import ttk, colorchooser

subject=[(105,135),(380,80),(720,145),(760,390),(450,455),(160,350)]
clipper=[(255,130),(660,155),(700,365),(330,410)]
def area(poly):return sum(poly[i][0]*poly[(i+1)%len(poly)][1]-poly[(i+1)%len(poly)][0]*poly[i][1] for i in range(len(poly)))/2 if poly else 0
def convex(poly):
    if len(poly)<3:return False
    signs=[]
    for i in range(len(poly)):
        a,b,c=poly[i],poly[(i+1)%len(poly)],poly[(i+2)%len(poly)];z=(b[0]-a[0])*(c[1]-b[1])-(b[1]-a[1])*(c[0]-b[0])
        if abs(z)>1e-8:signs.append(z>0)
    return bool(signs) and all(s==signs[0] for s in signs)
def clip_polygon(poly,window):
    out=poly[:];orientation=1 if area(window)>=0 else -1
    for a,b in zip(window,window[1:]+window[:1]):
        inp=out;out=[]
        if not inp:break
        def side(p):return orientation*((b[0]-a[0])*(p[1]-a[1])-(b[1]-a[1])*(p[0]-a[0]))
        def intersect(p,q,dp,dq):
            t=dp/(dp-dq);return (p[0]+t*(q[0]-p[0]),p[1]+t*(q[1]-p[1]))
        s=inp[-1];ds=side(s)
        for q in inp:
            dq=side(q)
            if dq>=-1e-8:
                if ds< -1e-8:out.append(intersect(s,q,ds,dq))
                out.append(q)
            elif ds>=-1e-8:out.append(intersect(s,q,ds,dq))
            s,ds=q,dq
    return out
def scanline(poly,step=4):
    spans=[]
    if len(poly)<3:return spans
    ymin=max(0,int(min(p[1] for p in poly)//step*step));ymax=min(540,int((max(p[1]//step for p in poly)+1)*step))
    for y in range(ymin,ymax,step):
        sy=y+step/2;xs=[]
        for a,b in zip(poly,poly[1:]+poly[:1]):
            if (a[1]<=sy<b[1]) or (b[1]<=sy<a[1]):xs.append(a[0]+(sy-a[1])*(b[0]-a[0])/(b[1]-a[1]))
        xs.sort()
        for x0,x1 in zip(xs[::2],xs[1::2]):spans.append((x0,y,x1,y+step))
    return spans

class App:
    def __init__(self,r):
        r.title('ЛР 13 — Отсечение многоугольников');bar=ttk.Frame(r,padding=8);bar.pack(fill='x')
        ttk.Button(bar,text='Задать многоугольник',command=lambda:self.start('subject')).pack(side='left',padx=3)
        ttk.Button(bar,text='Задать выпуклое окно',command=lambda:self.start('clip')).pack(side='left',padx=3)
        ttk.Button(bar,text='Отсечь и заполнить',command=self.run).pack(side='left',padx=8)
        ttk.Button(bar,text='Пример',command=self.demo).pack(side='left')
        self.color='#31b8a7';ttk.Button(bar,text='Цвет',command=self.choose).pack(side='left',padx=8)
        self.c=tk.Canvas(r,width=900,height=540,bg='white');self.c.pack(padx=8,pady=8);self.status=ttk.Label(r);self.status.pack();self.edit=None;self.result=[];self.c.bind('<Button-1>',self.add);self.draw()
    def start(self,which):
        global subject,clipper
        if self.edit==which:
            self.edit=None;self.status.config(text='Ввод вершин завершён.');self.draw();return
        self.edit=which
        if which=='subject':subject=[]
        else:clipper=[]
        self.result=[];self.status.config(text='Щёлкайте по холсту, чтобы добавить вершины. Нажмите эту кнопку повторно, чтобы закончить ввод.');self.draw()
    def add(self,e):
        if not self.edit:return
        (subject if self.edit=='subject' else clipper).append((e.x,e.y));self.draw()
    def choose(self):
        col=colorchooser.askcolor(self.color)[1]
        if col:self.color=col;self.draw()
    def demo(self):
        global subject,clipper
        subject=[(105,135),(380,80),(720,145),(760,390),(450,455),(160,350)];clipper=[(255,130),(660,155),(700,365),(330,410)];self.result=[];self.edit=None;self.draw()
    def run(self):
        if not convex(clipper):self.status.config(text='Окно должно быть выпуклым и содержать не менее трёх вершин.');return
        self.result=clip_polygon(subject,clipper);self.edit=None;self.draw();self.status.config(text=f'После отсечения вершин: {len(self.result)} · площадь: {abs(area(self.result)):.0f} пикс.²')
    def drawpoly(self,p,color,width=2):
        if not p:return
        flat=[v for q in p for v in q]
        if len(p)>=3:self.c.create_polygon(*flat,outline=color,fill='',width=width)
        elif len(p)>=2:self.c.create_line(*flat,fill=color,width=width)
        for i,(x,y) in enumerate(p):self.c.create_oval(x-4,y-4,x+4,y+4,fill=color,outline='');self.c.create_text(x+9,y-9,text=str(i+1),fill=color)
    def draw(self):
        self.c.delete('all')
        for x in range(0,901,20):self.c.create_line(x,0,x,540,fill='#f0f3f4')
        for y in range(0,541,20):self.c.create_line(0,y,900,y,fill='#f0f3f4')
        if len(self.result)>=3:
            for x0,y0,x1,y1 in scanline(self.result):self.c.create_rectangle(x0,y0,x1,y1,fill=self.color,outline='')
            self.drawpoly(self.result,'#e99448',3)
        self.drawpoly(subject,'#168c82',2);self.drawpoly(clipper,'#477db3',2)
if __name__=='__main__':
    root=tk.Tk();App(root);root.mainloop()
