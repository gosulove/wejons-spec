s2=open('g31.py').read(); exec(s2[:s2.index("t=lambda k: title(k,'My Progress'")])
def tabs(k,on):
    o=''.join(f'<div style="flex:1;text-align:center;border-radius:99px;padding:{10*k}px 0;font-size:{17*k}px;font-weight:600;white-space:nowrap;{"background:#FF8A3D;color:#fff;box-shadow:0 3px 0 #D9681F" if j==on else "color:#4F6B82"}">{t}</div>' for j,t in enumerate(['Lessons','Practice','Mock Exam']))
    return f'<div style="display:flex;background:#fff;border-radius:99px;padding:{5*k}px;box-shadow:0 6px 16px #12395C14">{o}</div>'
def ico(k,i):
    _,ic,c,_n=CH[i]
    return f'<div style="flex:none;width:{42*k}px;height:{42*k}px;border-radius:{14*k}px;background:{c};color:#fff;display:flex;align-items:center;justify-content:center;font-size:{(17 if len(ic)<3 else 13)*k}px;font-weight:600">{ic}</div>'
def lessons(k,n):
    d=[(6,6),(5,5),(4,6),(0,4),(0,7),(0,3),(0,6),(0,5)]; o=''
    for i in range(n):
        a,b=d[i]; lab='✓ Done' if a==b else f'{a} / {b} lessons'
        o+=f'<div style="display:flex;align-items:center;gap:{12*k}px;margin-top:{(14 if i else 0)*k}px">{ico(k,i)}<div style="flex:1"><div style="display:flex;justify-content:space-between;font-size:{15*k}px;font-weight:600;color:#12395C"><span>{CH[i][0]}</span><span style="color:{"#22A06B" if a==b else "#8297A9"}">{lab}</span></div><div style="height:{10*k}px;border-radius:9px;background:#EDF2F6;margin-top:{6*k}px"><div style="width:{a/b*100}%;height:100%;border-radius:9px;background:#22A06B"></div></div></div></div>'
    return box(k,h3(k,'Lessons by chapter')+o)
def prac(k,n,cols=1):
    d=[(5,100,95),(4,92,88),(3,68,62),None,None,None,None,None]; o=''
    for i in range(n):
        x=d[i]
        if x:
            t,b,l=x; low=b<70
            sub=f'{t} tries · Last {l}%'
            right=f'<div style="text-align:right"><div style="font-size:{21*k}px;font-weight:600;color:{"#F06F1C" if low else "#22A06B"};line-height:1">{b}%</div><div style="font-size:{11.5*k}px;color:#8297A9;margin-top:{3*k}px">Best</div></div>'
            if low: sub+=f' &nbsp;<span style="background:#FFEBDC;color:#E0600F;border-radius:99px;padding:{2*k}px {8*k}px;font-weight:600;white-space:nowrap">Needs practice</span>'
        else: sub='Not tried yet'; right=f'<div style="font-size:{19*k}px;color:#C3CFD9;font-weight:600">—</div>'
        o+=f'<div style="display:flex;align-items:center;gap:{12*k}px;padding:{10*k}px 0;{"border-top:1.5px solid #EDF2F6" if i else ""}">{ico(k,i)}<div style="flex:1;min-width:0"><div style="font-size:{15.5*k}px;font-weight:600;color:#12395C">{CH[i][0]}</div><div style="font-size:{12.5*k}px;color:#8297A9;margin-top:{2*k}px">{sub}</div></div>{right}</div>'
    return box(k,h3(k,'Practice scores')+o)
def best(k):
    def c(t,v,s,col): return box(k,f'<div style="font-size:{14*k}px;color:#8297A9;font-weight:500">{t}</div><div style="font-size:{34*k}px;font-weight:600;color:{col};line-height:1.15">{v}</div><div style="font-size:{13*k}px;color:#4F6B82">{s}</div>',16,'text-align:center')
    return f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:{12*k}px">{c("Best score","84%","42 / 50","#22A06B")}{c("Last score","78%","39 / 50","#6D3FE0")}</div>'
def trend(k,h):
    v=[62,70,84,78]; W=400; pts=[(40+j*107,h-28-(x-50)/50*(h-60)) for j,x in enumerate(v)]
    line=' '.join(f'{x:.0f},{y:.0f}' for x,y in pts)
    o=''.join(f'<circle cx={x:.0f} cy={y:.0f} r=7 fill="#fff" stroke="#8B5CF6" stroke-width=4 /><text x={x:.0f} y={y-15:.0f} text-anchor=middle font-family="F" font-size=15 font-weight=600 fill="#12395C">{p}%</text><text x={x:.0f} y={h-3} text-anchor=middle font-family="F" font-size=13 fill="#8297A9">Mock {j+1}</text>' for j,((x,y),p) in enumerate(zip(pts,v)))
    return box(k,h3(k,'Score trend')+f'<svg viewBox="0 0 {W} {h}" style="width:100%;display:block"><polyline points="{line}" fill=none stroke="#8B5CF6" stroke-width=4 stroke-linecap=round stroke-linejoin=round />{o}</svg>')
def hist(k,n):
    d=[(4,'15 Dec',39,78,41),(3,'12 Dec',42,84,38),(2,'5 Dec',35,70,45),(1,'28 Nov',31,62,49)]; o=''
    for j,(m,dt,s,p,t) in enumerate(d[:n]):
        o+=f'<div style="display:flex;align-items:center;gap:{12*k}px;padding:{11*k}px 0;{"border-top:1.5px solid #EDF2F6" if j else ""}"><div style="flex:1"><div style="font-size:{16*k}px;font-weight:600;color:#12395C">Mock {m}</div><div style="font-size:{12.5*k}px;color:#8297A9">{dt} · {t} min</div></div><div style="font-size:{15*k}px;color:#4F6B82">{s} / 50</div><div style="min-width:{54*k}px;text-align:center;background:#F0EAFE;color:#6D3FE0;border-radius:99px;font-weight:600;font-size:{16*k}px;padding:{6*k}px {8*k}px">{p}%</div><span style="color:#8297A9;font-size:{19*k}px">›</span></div>'
    return box(k,h3(k,'Past mock exams')+o)
t=lambda k: title(k,'My Progress',"You're doing great, Emma!")
def top(k,on,g): return t(k)+f'<div style="margin-top:{g}px">'+stack([stats(k),tabs(k,on)],g*.75)+'</div>'
def land(on,a,b): return wrap_('<div style="display:grid;grid-template-columns:1fr 1.15fr;gap:20px;align-items:start"><div>'+t(1)+'<div style="margin-top:22px">'+stack([stats(1),a],16)+'</div></div>'+f'<div>{stack([tabs(1,on),b],16)}</div></div>',40,28,NL(1))
def port(on,items): return wrap_(top(1.02,on,20)+'<div style="margin-top:16px">'+stack(items,16)+'</div>',36,38,NP(1))
def ph(on,items): return wrap_(top(.72,on,13)+'<div style="margin-top:10px">'+stack(items,10)+'</div>',16,54,NH(1))
ON=0
def svg_(p): return f'<svg viewBox="0 0 24 24" style="width:58%" fill="none" stroke="#fff" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round"><path d="{p}"/></svg>'
def stats(k):
    book=svg_('M12 6 C9 4 6 4 3 5 V19 C6 18 9 18 12 20 C15 18 18 18 21 19 V5 C18 4 15 4 12 6 Z M12 6 V20')
    clock=svg_('M12 3 a9 9 0 1 0 0.01 0 Z M12 7.5 V12 L15.5 14')
    pen=svg_('M4 20 L5 15 L16 4 L20 8 L9 19 Z M14 6 L18 10')
    doc=svg_('M6 3 H15 L19 7 V21 H6 Z M9 13 L11.5 15.5 L16 10.5')
    tgt=svg_('M12 3 a9 9 0 1 0 0.01 0 Z M12 7.5 a4.5 4.5 0 1 0 0.01 0 Z M12 11.8 V12.2')
    st=('★','8 / 33','Stars','#F5A400')
    d=[[st,(book,'15 / 56','Lessons done','#22A06B'),(clock,'6h 25m','Time spent','#1D9BD1')],
       [st,(pen,'12','Practice done','#22A06B'),(tgt,'84%','Avg score','#8B5CF6')],
       [st,(doc,'4','Exam papers done','#22A06B'),(tgt,'74%','Avg score','#8B5CF6')]][ON]
    o=''.join(box(k,f'<div style="width:{50*k}px;height:{50*k}px;margin:0 auto;border-radius:50%;background:{c};color:#fff;display:flex;align-items:center;justify-content:center;font-weight:600;font-size:{26*k}px">{a}</div><div style="font-size:{19*k}px;font-weight:600;color:#12395C;margin-top:{8*k}px;white-space:nowrap">{b}</div><div style="font-size:{(11.5 if len(t)>14 else 13)*k}px;color:#8297A9;white-space:nowrap">{t}</div>',14,'text-align:center;padding-left:2px;padding-right:2px') for a,b,t,c in d)
    return f'<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:{12*k}px">{o}</div>'

page('PA.html','4a · Progress · Lessons (v1.1)',land(0,week(1,190),lessons(1,8)),port(0,[week(1,95),lessons(.95,6)]),ph(0,[week(.68,55),lessons(.66,3)]))
ON=1
page('PB.html','4b · Progress · Practice (v1.1)',land(1,'',prac(.92,8)),port(1,[prac(.98,8)]),ph(1,[prac(.7,5)]))
ON=2
page('PC.html','4c · Progress · Mock Exam (v1.1)',land(2,stack([best(.95),trend(.95,175)],14),hist(1,4)),port(2,[best(.92),trend(.9,130),hist(.93,4)]),ph(2,[best(.66),trend(.66,150),hist(.64,3)]))
