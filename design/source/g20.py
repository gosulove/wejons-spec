s=open('g13.py').read()
exec(s[:s.index("scene=mkscene({'L':two((130,108)")])
def cloud(x,y,s): return f'<g transform="translate({x} {y}) scale({s})" fill="#fff"><circle cx=-60 cy=10 r=40 /><circle cx=0 cy=-15 r=60 /><circle cx=65 cy=8 r=44 /><rect x=-100 y=10 width=208 height=42 rx=21 /></g>'
def palm(x,y,s,m,base):
    lv=''.join(f'<path transform="rotate({a})" d="M0 0 C60 -60 160 -60 215 10 C140 -5 70 15 0 0Z" fill="{c}"/>' for a,c in [(-10,'#3FA05B'),(40,'#4DB368'),(-70,'#5FC477'),(-150,'#3FA05B'),(160,'#4DB368'),(100,'#5FC477')])
    t=f'<path d="M{x} {y} Q{x-(30*m)} {(y+base)/2} {x} {base}" stroke="#9A6A43" stroke-width={30*s:.0f} fill=none stroke-linecap=round />' if base else ''
    return t+f'<g transform="translate({x} {y}) scale({s*m} {s})">{lv}<circle cx=-12 cy=25 r=25 fill="#9A6A43"/><circle cx=30 cy=32 r=25 fill="#7E5232"/></g>'
def boat(x,y,s): return f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0V-120L80 -15Z" fill="#FF7A59"/><path d="M-10 0V-95L-70 -15Z" fill="#fff"/><path d="M-90 5 H95 L65 42 H-60Z" fill="#12395C"/></g>'
def ball(x,y,s): return f'<g transform="translate({x} {y}) scale({s})"><circle r=42 fill="#fff"/><path d="M0 -42 a42 42 0 0 1 36 63 L0 0Z" fill="#FF7A59"/><path d="M0 42 a42 42 0 0 1 -36 -63 L0 0Z" fill="#22A06B"/></g>'
def star(x,y,s): return f'<path transform="translate({x} {y}) scale({s})" d="M0 -26 L8 -8 27 -8 12 5 17 24 0 13 -17 24 -12 5 -27 -8 -8 -8Z" fill="#FF9F45" stroke="#FF9F45" stroke-width=8 stroke-linejoin=round />'
def beach(cfg):
    def f(w,h):
        c=cfg['L' if w>h else ('P' if w>500 else 'H')]; hz,sd=c['hz'],c['sand']
        o=f'<svg class=x width={w} height={h} viewBox="0 0 {w} {h}"><defs><linearGradient id=sk x2=0 y2=1><stop stop-color="#63BFFF"/><stop offset=.6 stop-color="#D9F2FF"/></linearGradient></defs><rect width={w} height={h} fill="url(#sk)"/>'
        x,y,r=c['sun']; o+=f'<circle cx={x} cy={y} r={r*2} fill="#FFF3A0" opacity=".35"/><circle cx={x} cy={y} r={r} fill="#FFD43B"/>'
        o+=''.join(cloud(*q) for q in c['clouds'])
        o+=f'<rect y={hz} width={w} height={h-hz} fill="#4FB3F0"/><rect y={hz} width={w} height=6 fill="#BDE8FF"/>'
        import random; random.seed(4)
        for _ in range(9):
            a,b=random.randint(0,w-60),random.randint(hz+25,sd-10); o+=f'<path d="M{a} {b} q30 -12 60 0" stroke="#fff" stroke-width=4 fill=none stroke-linecap=round opacity=".75"/>'
        if 'boat' in c: o+=boat(*c['boat'])
        o+=f'<path d="M0 {sd} Q{w*.28} {sd-h*.06:.0f} {w*.56} {sd+h*.015:.0f} T{w} {sd-h*.02:.0f} V{h} H0Z" fill="#FFE6A7"/>'
        o+=''.join(palm(*q) for q in c['palm'])+''.join(ball(*q) for q in c.get('ball',[]))+''.join(star(*q) for q in c.get('stars',[]))
        sc=c['bs']; (px,py),(mx,my)=c['bal']
        o+=bal(px,py,'#8B5CF6','+',sc)+bal(mx,my,'#FF7A59','−',sc)
        return o+'</svg>'
    return f
def cal(l,t,w): return svgc('C',w,f"position:absolute;left:{l}px;top:{t}px;transform:rotate(7deg)")
W={'L':dict(hz=400,sand=575,sun=(345,85,62),clouds=[(930,65,.7)],palm=[(8,62,.72,1,690)],boat=(92,452,.55),ball=[(720,776,.9)],stars=[(230,775,1.1),(1110,780,1.1),(375,708,.75)],bal=((228,95),(468,125)),bs=.6),
   'P':dict(hz=455,sand=900,sun=(590,135,100),clouds=[(800,75,.7)],palm=[(-12,5,.72,1,None)],boat=(68,585,.5),ball=[(385,1105,.95)],stars=[(110,1080,1.1),(545,1140,.9)],bal=((72,265),(748,240)),bs=.72),
   'H':dict(hz=540,sand=725,sun=(270,95,60),clouds=[],palm=[(38,752,.23,1,835)],ball=[(205,806,.6)],stars=[(130,795,.7)],bal=((38,100),(340,100)),bs=.37)}
NM={'L':dict(hz=400,sand=575,sun=(520,95,70),clouds=[(800,75,.6)],palm=[(1175,62,.72,-1,690)],boat=(92,452,.55),ball=[(720,776,.9)],stars=[(230,775,1.1),(1000,780,1.1)],bal=((210,130),(468,125)),bs=.66),
   'P':dict(hz=520,sand=905,sun=(590,140,100),clouds=[(240,75,.6)],palm=[(832,5,.72,-1,None)],boat=(68,640,.5),ball=[(385,1070,.95)],stars=[(110,1080,1.1),(470,1140,.9)],bal=((72,265),(748,240)),bs=.72),
   'H':dict(hz=455,sand=705,sun=(250,95,66),clouds=[],palm=[(38,742,.27,1,835)],boat=(125,655,.55),ball=[(210,800,.65)],stars=[(140,775,.75)],bal=((42,152),(340,115)),bs=.37)}
scene=beach(W)
page('W20.html','Version 2.0 · 1 Welcome',row9(450,c9(500,38,1,.95,74),45,bub("Hi, I\'m Jons!",28,'right:68%;bottom:86%','down'))+cal(443,592,142),
  col9(265,c9(560,40,1.05,1.08,86),-10,85,bub("Hi, I\'m Jons!",26,'right:84%;top:33%','right'))+cal(610,982,128),
  col9(165,c9(340,20,.68,.68,50),-6,70,bub("Hi,<br>I\'m Jons!",14,'right:84%;top:28%','right'))+cal(255,676,88))
scene=beach(NM)
page('N20.html','Version 2.0 · 2 Name',back(32,30,56)+row('smile',420,name_card(500,42,1),45)+cal(455,592,142),back(32,30,56)+colc('smile',340,name_card(560,44,1.08),-12,150)+cal(590,905,140),back(16,50,46)+colc('smile',215,name_card(340,22,.7),-8,90)+cal(250,608,98))
