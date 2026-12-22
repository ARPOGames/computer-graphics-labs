import tkinter as tk
from tkinter import ttk, messagebox
import math

def add(a,b):return tuple(x+y for x,y in zip(a,b))
def mul(a,s):return tuple(x*s for x in a)
def bern(n,i,t):return math.comb(n,i)*t**i*(1-t)**(n-i)
def bezier(grid,u,v):
    out=(0,0,0)
    for i,row in enumerate(grid):
        for j,p in enumerate(row):out=add(out,mul(p,bern(len(grid)-1,i,u)*bern(len(row)-1,j,v)))
    return out
def rotate_project(p):
    x,y,z=p; ax,ay=.58,-.62; y,z=y*math.cos(ax)-z*math.sin(ax),y*math.sin(ax)+z*math.cos(ax); x,z=x*math.cos(ay)+z*math.sin(ay),-x*math.sin(ay)+z*math.cos(ay); f=3.8/(3.8-z); return 450+x*195*f,285-y*195*f,z
def doo_sabin(vertices,faces):
    corners={}; outv=[]; outf=[]
    for fi,face in enumerate(faces):
        n=len(face)
        for i,vi in enumerate(face):
            p=(0,0,0)
            for j,vj in enumerate(face):
                d=(i-j+n)%n; a=(n+5)/(4*n) if d==0 else (3+2*math.cos(2*math.pi*d/n))/(4*n); p=add(p,mul(vertices[vj],a))
            corners[fi,vi]=len(outv);outv.append(p)
        outf.append(( [corners[fi,vi] for vi in face],'#3c9f96'))
    edge_map={}
    for fi,face in enumerate(faces):
        for a,b in zip(face,face[1:]+face[:1]):edge_map.setdefault(tuple(sorted((a,b))),[]).append((fi,a,b))
    for inc in edge_map.values():
        if len(inc)==2:
            (f,a,b),(g,_,_)=inc;outf.append(([corners[f,a],corners[f,b],corners[g,b],corners[g,a]],'#e9a15b'))
    centers=[tuple(sum(vertices[i][k] for i in f)/len(f) for k in range(3)) for f in faces]
    for vi,p in enumerate(vertices):
        around=[fi for fi,f in enumerate(faces) if vi in f]
        if len(around)<3:continue
        axis=tuple(x/(math.sqrt(sum(t*t for t in p)) or 1) for x in p);u=(axis[1],-axis[0],0);ln=math.hypot(u[0],u[1]) or 1;u=(u[0]/ln,u[1]/ln,0);v=(axis[1]*u[2]-axis[2]*u[1],axis[2]*u[0]-axis[0]*u[2],axis[0]*u[1]-axis[1]*u[0])
        def ang(fi):
            q=tuple(centers[fi][k]-p[k] for k in range(3));return math.atan2(sum(q[k]*v[k] for k in range(3)),sum(q[k]*u[k] for k in range(3)))
        around.sort(key=ang);outf.append(([corners[fi,vi] for fi in around],'#668ab8'))
    return outv,outf

class App:
    def __init__(self,r):
        r.title('ЛР 12 — Поверхности Безье и Ду–Сабина');bar=ttk.Frame(r,padding=8);bar.pack(fill='x')
        self.mode=tk.StringVar(value='Поверхность Безье');ttk.Combobox(bar,textvariable=self.mode,values=['Поверхность Безье','Ду–Сабин'],state='readonly',width=22).pack(side='left');ttk.Label(bar,text='Итерации').pack(side='left',padx=(10,3));self.steps=tk.IntVar(value=1);ttk.Spinbox(bar,from_=1,to=3,textvariable=self.steps,width=4).pack(side='left');ttk.Button(bar,text='Построить',command=self.draw).pack(side='left',padx=8)
        self.c=tk.Canvas(r,width=900,height=560,bg='white');self.c.pack(padx=8,pady=8);self.status=ttk.Label(r);self.status.pack();self.mode.trace_add('write',lambda *_:self.draw());self.draw()
    def draw(self):
        self.c.delete('all')
        for x in range(0,901,40):self.c.create_line(x,0,x,560,fill='#eef2f3')
        for y in range(0,561,40):self.c.create_line(0,y,900,y,fill='#eef2f3')
        if self.mode.get()=='Поверхность Безье':
            grid=[]
            for i in range(4):
                row=[]
                for j in range(4):
                    x=-1+2*j/3;y=-1+2*i/3;z=.85*(1-x*x)*(1-y*y)+.18*x*y;row.append((x,y,z))
                grid.append(row)
            n=16
            for i in range(n+1):
                t=i/n; self.path([rotate_project(bezier(grid,t,j/n))[:2] for j in range(n+1)],'#168c82');self.path([rotate_project(bezier(grid,j/n,t))[:2] for j in range(n+1)],'#477db3')
            self.status.config(text='Поверхность Безье: тензорное произведение базисных функций Бернштейна, контрольная сетка 4×4.')
        else:
            v=[(-1,-1,-1),(1,-1,-1),(1,1,-1),(-1,1,-1),(-1,-1,1),(1,-1,1),(1,1,1),(-1,1,1)];f=[[0,3,2,1],[4,5,6,7],[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7]];iterations=max(1,min(3,self.steps.get()))
            for _ in range(iterations):v,items=doo_sabin(v,f);f=[q for q,_ in items]
            for face,color in items:self.path([rotate_project(v[i])[:2] for i in face],color,True)
            self.status.config(text=f'Ду–Сабин: выполнено итераций {iterations}; F-, E- и V-грани показаны разными цветами.')
    def path(self,pts,color,closed=False):
        if len(pts)<2:return
        self.c.create_line(*[v for p in pts for v in p],fill=color,width=2,smooth=False)
        if closed:self.c.create_line(*pts[-1],*pts[0],fill=color,width=2)
if __name__=='__main__':
    root=tk.Tk();App(root);root.mainloop()
