s1=open('g30.py').read(); s1=s1[:s1.index("L_=wash+")]
s1=s1.replace("def nav(k,w,bot,pad):","def nav(k,w,bot,pad,on=0):").replace("if j==0 else","if j==on else")
exec(s1)
def title(k,t,sub):
    return f'<div style="display:flex;align-items:center"><div style="flex:1"><div style="font-size:{32*k}px;font-weight:600;color:#12395C;line-height:1.1">{t}</div><div style="font-size:{16*k}px;color:#4F6B82;margin-top:{3*k}px">{sub}</div></div></div>'
def box(k,inner,pad=20,extra=''):
    return f'<div style="background:#fff;border-radius:{26*k}px;padding:{pad*k}px;box-shadow:0 6px 16px #12395C14;box-sizing:border-box;{extra}">{inner}</div>'
def h3(k,t): return f'<div style="font-size:{19*k}px;font-weight:600;color:#12395C;margin-bottom:{12*k}px">{t}</div>'
# Progress
def stats(k):
    d=[('★','8 / 33','Stars','#F5A400'),('5','days','Streak','#FF7A59'),('86%','correct','Accuracy','#22A06B')]
    o=''.join(box(k,f'<div style="width:{50*k}px;height:{50*k}px;margin:0 auto;border-radius:50%;background:{c};color:#fff;display:flex;align-items:center;justify-content:center;font-weight:600;font-size:{(17 if len(a)>2 else 26)*k}px">{a}</div><div style="font-size:{19*k}px;font-weight:600;color:#12395C;margin-top:{8*k}px;white-space:nowrap">{b}</div><div style="font-size:{13*k}px;color:#8297A9">{t}</div>',14,'text-align:center') for a,b,t,c in d)
    return f'<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:{12*k}px">{o}</div>'
def week(k,h):
    v=[12,25,8,30,18,0,22]; o=''
    for n,(x,dn) in enumerate(zip(v,['Mon','Tue','Wed','Thu','Fri','Sat','Sun'])):
        o+=f'<div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;gap:{6*k}px"><span style="font-size:{12*k}px;color:#4F6B82;font-weight:600">{x}</span><div style="width:56%;height:{max(6,x/30*h)*k}px;border-radius:{9*k}px;background:{"#FF8A3D" if n==3 else "#8FD3B5" if x else "#E5ECF2"}"></div><span style="font-size:{12*k}px;color:#8297A9">{dn}</span></div>'
    return box(k,h3(k,'This week · minutes')+f'<div style="display:flex;align-items:flex-end">{o}</div>')
def bars(k,n):
    p=[100,92,65,0,0,0,0,0,0,0,0]; o=''
    for i in range(n):
        name,ic,c,_=CH[i]
        o+=f'<div style="display:flex;align-items:center;gap:{12*k}px;margin-top:{(14 if i else 0)*k}px"><div style="flex:none;width:{42*k}px;height:{42*k}px;border-radius:{14*k}px;background:{c};color:#fff;display:flex;align-items:center;justify-content:center;font-size:{(17 if len(ic)<3 else 13)*k}px;font-weight:600">{ic}</div><div style="flex:1"><div style="display:flex;justify-content:space-between;font-size:{15*k}px;font-weight:600;color:#12395C"><span>{name}</span><span style="color:#8297A9">{p[i]}%</span></div><div style="height:{10*k}px;border-radius:9px;background:#EDF2F6;margin-top:{6*k}px"><div style="width:{p[i]}%;height:100%;border-radius:9px;background:#22A06B"></div></div></div></div>'
    return box(k,h3(k,'By chapter')+o)
# Mistakes
def hero(k,iw,h):
    return f'''<div style="position:relative;border-radius:{30*k}px;background:linear-gradient(120deg,#FF9A55,#F06F1C);color:#fff;padding:{22*k}px {24*k}px;height:{h}px;box-sizing:border-box;box-shadow:0 10px 24px #12395C22;overflow:hidden">
<div style="font-size:{27*k}px;font-weight:600">8 questions to fix</div>
<div style="font-size:{15.5*k}px;margin-top:{4*k}px;opacity:.95;max-width:calc(100% - {iw}px)">Mistakes help us learn. Let's try them again!</div>
<div style="position:absolute;left:{24*k}px;bottom:{22*k}px;background:#fff;color:#E0600F;border-radius:99px;font-weight:600;font-size:{18*k}px;padding:{12*k}px {24*k}px">Practise all ▶</div>
<img src="a/jons-think.svg" style="position:absolute;right:{8*k}px;bottom:{-4*k}px;width:{iw}px"></div>'''
Q=[('Multiplication &amp; Division','What is 48 ÷ 6 ?','You answered 7','#22A06B'),('Multiplication &amp; Division','7 × 9 = ?','You answered 56','#22A06B'),('Addition &amp; Subtraction','4,305 − 1,728 = ?','You answered 2,677','#F5A400'),('Addition &amp; Subtraction','2,649 + 3,584 = ?','You answered 6,123','#F5A400'),('Numbers to 10,000','Which is greater: 6,089 or 6,809?','You answered 6,089','#FF7A59'),('Numbers to 10,000','Write 7,040 in words.','You answered seven hundred and forty','#FF7A59')]
def qs(k,n,cols=1,g=12):
    o=''.join(box(k,f'''<div style="display:flex;align-items:center;gap:{12*k}px"><div style="flex:1;min-width:0"><div style="font-size:{12.5*k}px;font-weight:600;color:{c}">{ch}</div><div style="font-size:{18*k}px;font-weight:600;color:#12395C;line-height:1.2;margin:{3*k}px 0">{q}</div><div style="font-size:{13.5*k}px;color:#D9534F">✕ {a}</div></div><div style="flex:none;background:#FFEBDC;color:#E0600F;border-radius:99px;font-weight:600;font-size:{15*k}px;padding:{9*k}px {15*k}px">Try again</div></div>''',15,'display:flex;flex-direction:column;justify-content:center') for ch,q,a,c in Q[:n])
    return f'<div style="display:grid;grid-template-columns:repeat({cols},1fr);gap:{g*k}px">{o}</div>'
# Settings
def tog(k,on): return f'<div style="width:{52*k}px;height:{31*k}px;border-radius:99px;background:{"#22A06B" if on else "#D5DEE6"};position:relative"><div style="position:absolute;top:{3*k}px;{"right" if on else "left"}:{3*k}px;width:{25*k}px;height:{25*k}px;border-radius:50%;background:#fff"></div></div>'
def val(k,t): return f'<span style="font-size:{16*k}px;color:#8297A9">{t} ›</span>'
def lk(k): return f'<svg viewBox="0 0 24 24" style="width:{22*k}px" fill=none stroke="#8297A9" stroke-width=2.2 stroke-linecap=round><rect x=5 y=10.5 width=14 height=10 rx=3 /><path d="M8 10 V7.5 a4 4 0 0 1 8 0 V10"/></svg>'
def grp(k,t,rows,rh=52):
    o=''.join(f'<div style="display:flex;align-items:center;justify-content:space-between;height:{rh*k}px;{"border-top:1.5px solid #EDF2F6;" if j else ""}"><span style="font-size:{17*k}px;font-weight:500;color:#12395C">{a}</span>{b}</div>' for j,(a,b) in enumerate(rows))
    return f'<div><div style="font-size:{14*k}px;font-weight:600;color:#4F6B82;letter-spacing:1px;margin:0 {8*k}px {7*k}px">{t}</div>'+box(k,o,0,f'padding:0 {18*k}px')+'</div>'
def gs(k,rh=52):
    return [grp(k,'MY PROFILE',[('Name',val(k,'Emma')),('Grade',val(k,'P3'))],rh),
      grp(k,'SOUND',[('Sound effects',tog(k,1)),('Music',tog(k,0)),('Read questions aloud',tog(k,1))],rh),
      grp(k,'FOR PARENTS',[('Parent area',lk(k)),('Unlock full access',lk(k)),('Restore purchases',lk(k))],rh),
      grp(k,'ABOUT',[('Privacy Policy',val(k,'')),('Terms of Use',val(k,'')),('Version',f'<span style="font-size:{16*k}px;color:#8297A9">1.0.0</span>')],rh)]
def stack(items,g): return f'<div style="display:flex;flex-direction:column;gap:{g}px">{"".join(items)}</div>'
def wrap_(inner,l,t,navargs): return wash+f'<div style="position:absolute;left:{l}px;right:{l}px;top:{t}px">{inner}</div>'+nav(*navargs)
def two_(a,b,cols,g=18): return f'<div style="display:grid;grid-template-columns:{cols};gap:{g}px;align-items:start">{a}{b}</div>'
def NL(i): return (1,560,16,7,i)
def NP(i): return (1.05,590,22,8,i)
def NH(i): return (.8,350,16,8,i)
t=lambda k: title(k,'My Progress',"You're doing great, Emma!")
page('P1.html','4 · Progress · P3 (v1.1)',
 wrap_(t(1)+f'<div style="margin-top:22px">'+two_(stack([stats(1),week(1,190)],18),bars(1,8),'1fr 1fr')+'</div>',40,28,NL(1)),
 wrap_(t(1.05)+'<div style="margin-top:24px">'+stack([stats(1.05),week(1.05,150),bars(1.02,7)],18)+'</div>',36,42,NP(1)),
 wrap_(t(.78)+'<div style="margin-top:16px">'+stack([stats(.74),week(.74,80),bars(.72,3)],11)+'</div>',16,58,NH(1)))
t=lambda k: title(k,'My Mistakes',"Get them right and they disappear from here")
page('M1.html','5 · Mistakes · P3 (v1.1)',
 wrap_(t(1)+'<div style="margin-top:22px">'+two_(hero(1,190,300),qs(1,5),'1fr 1.35fr')+'</div>',40,28,NL(2)),
 wrap_(t(1.05)+'<div style="margin-top:24px">'+stack([hero(1.05,190,205),qs(1.05,6)],18)+'</div>',36,42,NP(2)),
 wrap_(t(.72)+'<div style="margin-top:16px">'+stack([hero(.75,115,160),qs(.72,4,1,11)],12)+'</div>',16,58,NH(2)))
t=lambda k: title(k,'Settings',"Make WeJons just right for you")
g=gs(1); p=gs(1.05,58); h=gs(.7,45)
page('S1.html','6 · Settings (v1.1)',
 wrap_(t(1)+'<div style="margin-top:28px">'+two_(stack(g[:2],26),stack(g[2:],26),'1fr 1fr',24)+'</div>',40,28,NL(3)),
 wrap_(t(1.05)+'<div style="margin-top:26px">'+stack(p,22)+'</div>',36,42,NP(3)),
 wrap_(t(.8)+'<div style="margin-top:16px">'+stack(h,12)+'</div>',16,58,NH(3)))
