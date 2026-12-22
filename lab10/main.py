import tkinter as tk
from tkinter import ttk

def lerp(a,b,t):return (a[0]*(1-t)+b[0]*t,a[1]*(1-t)+b[1]*t)
def levels(points,t):
    all_levels=[points[:]]
    while len(all_levels[-1])>1:all_levels.append([lerp(a,b,t) for a,b in zip(all_levels[-1],all_levels[-1][1:])])
    return all_levels
def chaikin(points,n):
    p=points[:]
    for _ in range(n):
        if len(p)<3:break
        q=[p[0]]
        for a,b in zip(p,p[1:]):q += [lerp(a,b,.25),lerp(a,b,.75)]
        q.append(p[-1]);p=q
    return p

class App:
    def __init__(self,r):
        r.title('ЛР 10 — Кривые Безье и Чайкина');bar=ttk.Frame(r,padding=8);bar.pack(fill='x')
        self.method=tk.StringVar(value='Безье (де Кастельжо)');ttk.Combobox(bar,textvariable=self.method,values=['Безье (де Кастельжо)','Чайкин'],state='readonly',width=24).pack(side='left')
        ttk.Label(bar,text='Итерации Чайкина').pack(side='left',padx=(10,3));self.iter=tk.IntVar(value=3);ttk.Spinbox(bar,from_=1,to=6,textvariable=self.iter,width=4).pack(side='left')
        ttk.Label(bar,text='t').pack(side='left',padx=(10,3));self.t=tk.DoubleVar(value=.45);ttk.Spinbox(bar,from_=0,to=1,increment=.05,textvariable=self.t,width=5).pack(side='left')
        ttk.Button(bar,text='Пример',command=self.demo).pack(side='left',padx=6);ttk.Button(bar,text='Очистить',command=self.clear).pack(side='left')
        self.c=tk.Canvas(r,width=900,height=520,bg='white');self.c.pack(padx=8,pady=8);self.status=ttk.Label(r);self.status.pack()
        self.points=[];self.c.bind('<Button-1>',self.add);self.method.trace_add('write',lambda *_:self.draw());self.iter.trace_add('write',lambda *_:self.draw());self.t.trace_add('write',lambda *_:self.draw());self.demo()
    def add(self,e):self.points.append((e.x,e.y));self.draw()
    def clear(self):self.points=[];self.draw()
    def demo(self):self.points=[(100,400),(250,110),(420,420),(610,120),(790,300)];self.draw()
    def draw(self):
        self.c.delete('all');
        for x in range(0,901,40):self.c.create_line(x,0,x,520,fill='#eef2f3')
        for y in range(0,521,40):self.c.create_line(0,y,900,y,fill='#eef2f3')
        if not self.points:return
        self.c.create_line(*[v for p in self.points for v in p],fill='#b7c8cd',width=2)
        for i,p in enumerate(self.points):self.c.create_oval(p[0]-5,p[1]-5,p[0]+5,p[1]+5,fill='#e99448',outline='');self.c.create_text(p[0]+10,p[1]-10,text=f'P{i}',anchor='w')
        if self.method.get().startswith('Безье'):
            curve=[levels(self.points,i/240)[-1][0] for i in range(241)];self.c.create_line(*[v for p in curve for v in p],fill='#168c82',width=3,smooth=True)
            ls=levels(self.points,max(0,min(1,self.t.get())))
            for row in ls[:-1]:
                if len(row)>1:self.c.create_line(*[v for p in row for v in p],fill='#477db3',width=1)
            self.status.config(text=f'Безье степени {len(self.points)-1}; показаны шаги де Кастельжо при t={self.t.get():.2f}')
        else:
            p=chaikin(self.points,max(1,min(6,self.iter.get())));self.c.create_line(*[v for q in p for v in q],fill='#168c82',width=3,smooth=True);self.status.config(text=f'Чайкин: {self.iter.get()} итерации, точек после уточнения: {len(p)}')

if __name__=='__main__':
    root=tk.Tk();App(root);root.mainloop()
