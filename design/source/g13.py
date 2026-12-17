import os,glob
src=open('g8.py').read(); exec(src[:src.index("out('W6'")])
scene=wscene
def ff(n,p,w,st='normal'):
    f=os.path.abspath(f'node_modules/@fontsource/{p}/files/{p}-latin-{w}-{st}.woff2'); assert os.path.exists(f),f
    return f"@font-face{{font-family:{n};src:url(file://{f});font-weight:{w};font-style:{st}}}"
fonts=ff('LO','lora',700,'italic')+ff('LB','libre-baskerville',700)+ff('YS','young-serif',400)+ff('GL','gloock',400)+ff('FR','fraunces',700)+ff('PF','playfair-display',700)+ff('PF','playfair-display',600,'italic')+ff('DM','dm-serif-display',400)+ff('DS','dancing-script',700)
N='#12395C';O='#FF8A3D';G='#3FA05B'
def L(i,k):
    def wrap(txt,deco,h=150): return f'<svg viewBox="0 0 400 {h}" style="width:{400*k}px;display:block;margin:0 auto {14*k}px">{txt}{deco}</svg>'
    t=lambda fam,size,wt=400,x=200,extra='': f'<text x={x} y=104 text-anchor=middle font-family={fam} font-size={size} font-weight={wt} {extra} fill="{N}">WeJons</text>'
    if i==0: return wrap(t('LO',84,700,166,'font-style="italic"'),f'<g transform="translate(371 70) rotate(20) scale(.72)"><path d="M0 62 C-30 20 -28 -35 0 -68 C28 -35 30 20 0 62Z" fill="{O}"/><path d="M0 -50 V88 M0 -10 L-15 -28 M0 14 L-18 -5 M0 -10 L15 -28 M0 14 L18 -5" stroke="#fff" stroke-width=3 fill=none stroke-linecap=round /><path d="M0 62 V88" stroke="{N}" stroke-width=4 stroke-linecap=round /></g>')
    if i==1: return wrap(t('LB',72,700,185),f'<path d="M352 22 H382 V106 L367 90 L352 106Z" fill="{O}"/><path d="M367 40 l5 10 11 2 -8 8 2 11 -10 -5 -10 5 2 -11 -8 -8 11 -2Z" fill="#fff"/>')
    if i==2: return wrap(t('YS',92),f'<g transform="translate(78 126)"><path d="M0 9 L28 0 V18Z" fill="#F1C9A0"/><path d="M0 9 L10 6 V12Z" fill="{N}"/><rect x=28 width=190 height=18 fill="#FFC933"/><rect x=218 width=14 height=18 fill="#C9D3DC"/><path d="M232 0 h14 a9 9 0 0 1 0 18 h-14Z" fill="#FF7AA2"/></g>')
    star=lambda x,y,r,c: f'<path transform="translate({x} {y}) scale({r})" d="M0 -10 C1.5 -3 3 -1.5 10 0 C3 1.5 1.5 3 0 10 C-1.5 3 -3 1.5 -10 0 C-3 -1.5 -1.5 -3 0 -10Z" fill="{c}"/>'
    return wrap(t('GL',98,400,190),star(363,28,2.4,O)+star(336,0+10,1.1,'#FFC933')+star(382,70,1.2,G)+f'<path d="M110 131 H290" stroke="{N}" stroke-width=2.5 opacity=".35" stroke-linecap=round />')
names=['E · 羽毛笔','F · 书签','G · 铅笔','H · 童话']
import re as _r
def card7(w,p,k,logok,chips=True):
    c=_wc0(w,p,k,chips)
    c=_r.sub(r'<img src="a/logo.png"[^>]*>',lambda m:L(0,logok),c)
    moe=f'<div style="display:inline-flex;align-items:center;gap:{7*k}px;background:#E6F6EE;color:#12395C;border-radius:99px;padding:{7*k}px {14*k}px;font-size:{16*k}px;font-weight:600;white-space:nowrap;margin-bottom:{22*k}px"><span style="background:#22A06B;color:#fff;border-radius:50%;width:{21*k}px;height:{21*k}px;display:flex;align-items:center;justify-content:center;font-size:{13*k}px">✓</span>Follows the latest Singapore MOE syllabus</div><br>'
    sub="Let's learn Primary Maths together.</div>"
    old=f"margin:{6*k}px 0 {26*k}px\">"+sub
    assert old in c
    c=c.replace(old,f"margin:{6*k}px 0 {14*k}px\">"+sub+f'<div>{moe.replace("<br>","")}</div>')
    return c
def card8(w,p,k,logok,th):
    c=card7(w,p,k,logok,False)
    g=12*k; gw=(w-2*p-2*g-1)/3
    gr=f'<div style="display:flex;flex-wrap:wrap;gap:{g}px;margin-bottom:{24*k}px">{grades(gw,th,30*k)}</div>'
    j=c.index('<div class=btn')
    return c[:j]+gr+c[j:]
def name_card(w,p,k):
    return f'''<div class=c style="position:relative;width:{w}px;padding:{p}px;text-align:center">
<div style="font-size:{36*k}px;font-weight:600;color:#12395C">Nice to meet you!</div>
<div style="font-size:{20*k}px;color:#6E8396;margin:{6*k}px 0 {28*k}px">What should Jons call you?</div>
<div style="background:#fff;border:3px solid #CFE6F7;border-radius:20px;display:flex;align-items:center;justify-content:center;height:{66*k}px;font-size:{25*k}px;font-weight:600">Emma</div>
<div class=btn style="height:{66*k}px;font-size:{24*k}px;margin-top:{26*k}px">Start learning ▶</div></div>'''
def page(fn,title,L1,P1,H1):
    html=f'<!doctype html><meta charset=utf-8><style>{base}{fonts}body{{width:2650px;height:1370px}}.s{{{v}}}.c{{background:#ffffffe6;box-shadow:{S};border-radius:36px}}.lab{{position:absolute;font-size:25px;font-weight:500;color:#5F7387}}</style><div class=t>{title}</div>'
    html+=dev('iPad · Landscape',40,310,1208,848,38,L1,1180,820)+dev('iPad · Portrait',1300,130,848,1208,38,P1,820,1180)+dev('iPhone · Portrait',2205,310,404,876,58,H1,376,848)
    open(fn,'w').write(html)
def bub(txt,fs,pos,tail):
    t={'right':'right:-7px;top:50%;margin-top:-9px','down':f'right:{fs*1.6}px;bottom:-7px'}[tail]
    return f'<div style="position:absolute;{pos};background:#fff;border-radius:{fs}px;padding:{fs*.55}px {fs*.85}px;font-size:{fs}px;font-weight:600;color:#12395C;line-height:1.2;white-space:nowrap;text-align:center;box-shadow:0 6px 18px #12395C22">{txt}<span style="position:absolute;{t};width:18px;height:18px;background:#fff;transform:rotate(45deg);border-radius:3px"></span></div>'
def c9(*a):
    c=card8(*a); o=_r.sub(r'<div style="font-size:[^"]*font-weight:600">Hi, I\'m Jons!</div>','',c); assert o!=c; return o
def jons(iw,b,st=''): return f'<div style="position:relative;width:{iw}px;{st}"><img src="a/jons-hi.svg" style="display:block;width:100%">{b}</div>'
def row9(iw,card,gap,b): return f'<div class=x style="inset:0;display:flex;align-items:center;justify-content:center;gap:{gap}px">{jons(iw,b)}{card}</div>'
def col9(iw,card,ov,dy,b): return f'<div class=x style="inset:0;display:flex;align-items:center;justify-content:center;padding-top:{dy}px"><div style="position:relative">{jons(iw,b,f"position:absolute;left:50%;margin-left:{-iw/2}px;bottom:calc(100% - {ov}px)")}{card}</div></div>'
def bal(x,y,c,t,sc): return f'<g transform="translate({x:.0f} {y:.0f}) scale({sc})"><path d="M0 62 q-18 40 4 80 t-6 70" stroke="#5B7C99" stroke-width=2.5 fill=none /><ellipse rx=52 ry=64 fill="{c}"/><ellipse cx=-20 cy=-28 rx=13 ry=20 fill="#fff" opacity=".35"/><text y=22 font-size=72 font-weight=700 font-family="F" fill="#fff" text-anchor=middle>{t}</text></g>'
C={'−':'#FF7A59','+':'#8B5CF6','×':'#22A06B','÷':'#1D9BD1'}
def mkscene(pos):
    def f(w,h):
        o=_r.sub(r'<g transform="translate\([^)]*\) scale\([^)]*\)"><path d="M0 62 .*?</text></g>','',_sc(w,h))
        o=o.replace('translate(230 115) scale(0.9)','translate(230 115) scale(0)')
        key='L' if w>h else ('P' if w>500 else 'H')
        b=''
        for t,(x,y,sc) in pos[key].items():
            if key=='P': x,y=x/1.439+305,y/1.439
            if key=='H': x,y=x/1.034+408,y/1.034
            b+=bal(x,y,C[t],t,sc)
        return o.replace('</svg>',b+'</svg>')
    return f
L4={'−':(120,108,.68),'÷':(295,92,.62),'+':(468,128,.62),'×':(1140,200,.6)}
P4={'−':(72,240,.53),'÷':(72,545,.53),'+':(748,240,.53),'×':(748,545,.53)}
scene=mkscene({'L':L4,'P':P4,'H':{'−':(38,100,.37),'÷':(30,216,.34),'+':(343,215,.34),'×':(336,100,.37)}})

def calc(kind):
    body,dark,scr={'A':('#FF8A3D','#D9681F','#FFF7E0'),'B':('#4FB3F0','#2A86C0','#E8F7FF'),'C':('#FFC933','#D99E00','#E9F9EE')}[kind]
    o=f'<ellipse cx=100 cy=262 rx=98 ry=15 fill="#1F5C33" opacity=".18"/><rect x=14 y=14 width=172 height=248 rx=34 fill="{dark}"/><rect x=14 y=2 width=172 height=248 rx=34 fill="{body}"/><rect x=26 y=12 width=14 height=120 rx=7 fill="#fff" opacity=".25"/><rect x=36 y=26 width=128 height=66 rx=20 fill="{scr}" stroke="{dark}" stroke-width=4 />'
    if kind=='B':
        o+='<circle cx=76 cy=52 r=10 fill="#2B1B12"/><circle cx=124 cy=52 r=10 fill="#2B1B12"/><circle cx=80 cy=48 r=3.5 fill="#fff"/><circle cx=128 cy=48 r=3.5 fill="#fff"/><path d="M84 66 q16 20 32 0Z" fill="#C2413B"/><ellipse cx=54 cy=70 rx=11 ry=6 fill="#FF9DB0"/><ellipse cx=146 cy=70 rx=11 ry=6 fill="#FF9DB0"/>'
    else:
        txt='1 + 2 = 3' if kind=='A' else '123'
        o+=f'<text x={"100" if kind=="A" else "150"} y=72 text-anchor="{"middle" if kind=="A" else "end"}" font-family="F" font-weight=700 font-size={28 if kind=="A" else 42} fill="#12395C">{txt}</text>'
    lab=['7','8','9','4','5','6','+','−','=']
    cols=['#fff']*6+['#8B5CF6','#FF7A59','#22A06B']
    for n,(t,c) in enumerate(zip(lab,cols)):
        x=36+(n%3)*45; y=112+(n//3)*42
        o+=f'<rect x={x} y={y+5} width=38 height=32 rx=13 fill="#00000022"/><rect x={x} y={y} width=38 height=32 rx=13 fill="{c}"/><text x={x+19} y={y+24} text-anchor=middle font-family="F" font-weight=700 font-size=24 fill="{"#12395C" if c=="#fff" else "#fff"}">{t}</text>'
    return o
def svgc(kind,w,st): return f'<svg viewBox="0 -4 200 284" style="{st};width:{w}px">{calc(kind)}</svg>'
def cal(l,t,w): return svgc('C',w,f"position:absolute;left:{l}px;top:{t}px;transform:rotate(7deg)")
def two(p,m,sc): return {'+':(*p,sc),'−':(*m,sc)}
scene=mkscene({'L':two((130,108),(455,120),.68),'P':two((72,240),(748,335),.53),'H':two((38,100),(343,222),.34)})
_calc0=calc
def calc(kind):
    o=_calc0(kind); o=o[:o.index('<rect x=36 y=112')]
    lab=['7','8','9','4','5','6','1','2','3','+','−','=']
    cols=['#fff']*9+['#8B5CF6','#FF7A59','#22A06B']
    for n,(t,c) in enumerate(zip(lab,cols)):
        x=36+(n%3)*45; y=103+(n//3)*35
        o+=f'<rect x={x} y={y+4} width=38 height=28 rx=11 fill="#00000022"/><rect x={x} y={y} width=38 height=28 rx=11 fill="{c}"/><text x={x+19} y={y+21.5} text-anchor=middle font-family="F" font-weight=700 font-size=22 fill="{"#12395C" if c=="#fff" else "#fff"}">{t}</text>'
    return o
# v1 tweaks: portrait sun to top-right; logo and MOE line up, more room above the grade tiles
_sc0=_sc
def _sc(w,h):
    o=_sc0(w,h)
    if w<h:
        x,y=(818,66) if w>500 else (723,82)
        o=o.replace('cx=650 cy=95',f'cx={x} cy={y}').replace('translate(930 70) scale(0.7)','translate(930 70) scale(0)')
    return o
_c90=c9
def c9(*a):
    k=a[2]; c=_c90(*a)
    logo='display:block;margin:0 auto'
    up=16 if logo in c else 8
    c=c.replace(logo,f'display:block;margin:{-up*k}px auto')
    if up==8: c=c.replace(f'margin:{6*k}px 0 {14*k}px',f'margin:{-2*k}px 0 {14*k}px')
    g='<div style="display:flex;flex-wrap:wrap;'
    assert g in c
    return c.replace(g,g+f'margin-top:{(16 if up==16 else 12)*k}px;')
page('W11.html','1 · Welcome (v11)',row9(450,c9(500,38,1,.95,74),45,bub("Hi, I\'m Jons!",28,'right:68%;bottom:86%','down'))+cal(443,592,142),
  col9(265,c9(560,40,1.05,1.08,86),-10,85,bub("Hi, I\'m Jons!",26,'right:84%;top:33%','right'))+cal(610,982,128),
  col9(165,c9(340,20,.68,.68,50),-6,70,bub("Hi,<br>I\'m Jons!",14,'right:84%;top:28%','right'))+cal(255,676,88))
scene=mkscene({'L':two((190,130),(455,120),.68),'P':two((72,240),(748,335),.53),'H':two((42,152),(342,235),.37)})
page('N3.html','2 · Name (v3)',back(32,30,56)+row('smile',420,name_card(500,42,1),45)+cal(455,592,142),back(32,30,56)+colc('smile',340,name_card(560,44,1.08),-12,150)+cal(590,905,140),back(16,50,46)+colc('smile',215,name_card(340,22,.7),-8,90)+cal(250,608,98))
