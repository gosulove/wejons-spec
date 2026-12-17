src=open('g3.py').read()
rich = r'''
def scene(w,h):
    import random
    random.seed(7)
    def tree(x,y,s): return f'<g transform="translate({x} {y}) scale({s})"><ellipse cx=0 cy=4 rx=55 ry=12 fill="#2E7D4F" opacity=".18"/><rect x=-9 y=-70 width=18 height=76 rx=8 fill="#9A6A43"/><circle cx=-38 cy=-105 r=52 fill="#3FA05B"/><circle cx=40 cy=-110 r=56 fill="#4DB368"/><circle cx=0 cy=-160 r=64 fill="#5FC477"/><circle cx=-22 cy=-184 r=20 fill="#8BDD9B" opacity=".6"/><circle cx=-30 cy=-105 r=11 fill="#FF6B5E"/><circle cx=32 cy=-140 r=11 fill="#FF6B5E"/><circle cx=48 cy=-88 r=11 fill="#FF6B5E"/></g>'
    def flower(x,y,c,s): return f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0V28" stroke="#2E8B4E" stroke-width=4 />'+''.join(f'<circle cx=0 cy=-12 r=10 fill="{c}" transform="rotate({a})"/>' for a in range(0,360,72))+'<circle r=9 fill="#FFD43B"/></g>'
    def cloud(x,y,s): return f'<g transform="translate({x} {y}) scale({s})" fill="#fff"><circle cx=-60 cy=10 r=40 /><circle cx=0 cy=-15 r=60 /><circle cx=65 cy=8 r=44 /><rect x=-100 y=10 width=208 height=42 rx=21 /></g>'
    def balloon(x,y,c,t,s): return f'<g transform="translate({x} {y}) scale({s})"><path d="M0 62 q-18 40 4 80 t-6 70" stroke="#5B7C99" stroke-width=2.5 fill=none /><ellipse rx=52 ry=64 fill="{c}"/><ellipse cx=-20 cy=-28 rx=13 ry=20 fill="#fff" opacity=".35"/><text y=20 font-size=58 font-weight=700 font-family="F" fill="#fff" text-anchor=middle>{t}</text></g>'
    o=f'<svg class=x width={w} height={h} viewBox="0 0 1180 820" preserveAspectRatio="xMidYMid slice"><defs><linearGradient id=sk x2=0 y2=1><stop stop-color="#63BFFF"/><stop offset=.75 stop-color="#D9F2FF"/></linearGradient><radialGradient id=sun><stop offset=.35 stop-color="#FFF3A0"/><stop offset=1 stop-color="#FFF3A0" stop-opacity=0 /></radialGradient></defs><rect width=1180 height=820 fill="url(#sk)"/><circle cx=650 cy=95 r=210 fill="url(#sun)"/><circle cx=650 cy=95 r=72 fill="#FFD43B"/>'
    o+=cloud(230,115,.9)+cloud(930,70,.7)+cloud(560,230,.5)
    o+='<path d="M-40 520 L190 260 L380 470 L600 230 L830 470 L1010 270 L1230 520Z" fill="#A7D8F0"/><path d="M190 260 l-52 59 30-8 25 20 24-22 28 10Z M600 230 l-58 60 34-8 27 22 26-24 30 10Z M1010 270 l-50 58 28-8 24 20 24-22 30 12Z" fill="#fff"/>'
    o+='<path d="M0 510 Q300 410 620 510 T1180 480 V820 H0Z" fill="#A6E28C"/><path d="M0 610 Q350 530 700 620 T1180 600 V820 H0Z" fill="#6CC774"/>'
    o+='<path d="M690 515 C600 580 800 640 660 700 S420 770 470 830 H720 C680 780 900 740 920 680 S690 590 730 515Z" fill="#6EC6F5"/><path d="M640 735 q40 -14 80 0 M720 660 q35 -12 70 0 M560 795 q40 -14 80 0" stroke="#fff" stroke-width=5 fill=none stroke-linecap=round opacity=".8"/>'
    o+=tree(60,640,1.25)+tree(1130,600,1.15)+tree(545,520,.5)+tree(1010,500,.55)
    for _ in range(26):
        x,y=random.randint(10,1170),random.randint(690,805)
        if 450<x<900: continue
        o+=flower(x,y,random.choice(['#FF7AA2','#fff','#C59BFF','#FF9F45']),random.uniform(.6,1.05))
    o+=balloon(105,235,'#FF7A59','7',.75)+balloon(455,120,'#8B5CF6','+',.62)+balloon(1140,190,'#22A06B','×',.68)
    return o+'</svg>'
'''
src=src.replace("T=th[0]; v=", rich+"\nT=th[0]; v=")
src=src.replace('''def grades(w,h,fs): return ''.join(f'<div class="g{" on" if i==3 else ""}" style="width:{w}px;height:{h}px;font-size:{fs}px">P{i}</div>' for i in range(1,7))''',
'''def grades(w,h,fs):
    cs=['#FF7A59','#F5A400','#22A06B','#1D9BD1','#5B6CF0','#C052D0'];o=''
    for i,c in enumerate(cs,1):
        on=i==3
        ex='outline:5px solid #FF8A3D;outline-offset:3px;' if on else ''
        ck='<span style="position:absolute;right:6px;top:4px;font-size:15px">✓</span>' if on else ''
        o+=f'<div style="position:relative;width:{w}px;height:{h}px;border-radius:22px;background:{c};color:#fff;{ex}box-shadow:inset 0 -6px 0 #0000001f;display:flex;flex-direction:column;align-items:center;justify-content:center"><b style="font-size:{fs}px;line-height:1;font-weight:700">P{i}</b><span style="font-size:{fs*.34}px;letter-spacing:2px;color:#FFF7B8">{"★"*i}</span>{ck}</div>'
    return o''')
src=src.replace('left:90px;top:210px;width:450px','left:95px;top:265px;width:450px').replace('left:85px;top:220px;width:400px','left:80px;top:300px;width:410px')
src=src.replace("'1 · Welcome'","'1 · Welcome (v2)'").replace("'2 · Create Profile'","'2 · Create Profile (v2)'")
open('g4run.py','w').write(src)
