exec(open('g2.py').read().split("for T in th: T['title']")[0])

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

T=th[0]; v=';'.join(f'--{k}:{x}' for k,x in T['vars'].items())
def out(k,title,pad,ph):
    open(k+'.html','w').write(f'<!doctype html><meta charset=utf-8><style>{base}.s{{{v}}}.c{{position:absolute;background:#ffffffe6;box-shadow:{S};border-radius:36px}}.g{{display:flex;align-items:center;justify-content:center;border-radius:22px;background:#fff;font-weight:700;box-shadow:0 4px 0 #D5E5F0}}.g.on{{background:#FF8A3D;color:#fff;box-shadow:0 4px 0 #D9681F}}.in{{background:#fff;border:3px solid #CFE6F7;border-radius:20px;display:flex;align-items:center;padding:0 20px;font-weight:600}}</style><div class=t>{title}</div><div class="d pad"><div class=s>{pad}</div></div><div class="d ph"><div class=s>{ph}</div></div>')
def chip(t): return f'<span class=pill style="padding:9px 16px">{t}</span>'
pad=scene(1180,820)+f'''<img class=x src="a/jons-hi.svg" style="left:95px;top:265px;width:450px">
<div class=c style="left:600px;top:150px;width:500px;padding:46px 42px;text-align:center">
<img src="a/logo.png" style="width:400px;display:block;margin:0 auto 18px">
<div style="font-size:27px;font-weight:600;margin-top:6px">Hi, I'm Jons!</div>
<div style="font-size:21px;color:#6E8396;margin:6px 0 26px">Let's learn Primary Maths together.</div>
<div style="display:flex;gap:10px;justify-content:center;font-size:16px;margin-bottom:32px">{chip("📖 Lessons")}{chip("✏️ Practice")}{chip("⭐ Stars")}</div>
<div class=btn style="height:68px;font-size:25px">Let's go ▶</div>
<div style="font-size:15px;color:#6E8396;margin-top:20px">Privacy Policy · Terms of Use</div></div>'''
ph=scene(370,848)+f'''<img class=x src="a/jons-hi.svg" style="left:45px;top:75px;width:290px">
<div class=c style="left:18px;top:385px;width:334px;padding:28px 22px;text-align:center;border-radius:30px">
<img src="a/logo.png" style="width:270px;display:block;margin:0 auto 12px">
<div style="font-size:22px;font-weight:600">Hi, I'm Jons!</div>
<div style="font-size:16px;color:#6E8396;margin:6px 0 24px">Let's learn Primary Maths together.</div>
<div class=btn style="height:56px;font-size:21px">Let's go ▶</div>
<div style="font-size:12px;color:#6E8396;margin-top:16px">Privacy Policy · Terms of Use</div></div>'''
out('W','1 · Welcome (v3)',pad,ph)
def grades(w,h,fs):
    cs=['#FF7A59','#F5A400','#22A06B','#1D9BD1','#5B6CF0','#C052D0'];o=''
    for i,c in enumerate(cs,1):
        on=i==3
        ex='outline:5px solid #FF8A3D;outline-offset:3px;' if on else ''
        ck='<span style="position:absolute;right:6px;top:4px;font-size:15px">✓</span>' if on else ''
        o+=f'<div style="position:relative;width:{w}px;height:{h}px;border-radius:22px;background:{c};color:#fff;{ex}box-shadow:inset 0 -6px 0 #0000001f;display:flex;flex-direction:column;align-items:center;justify-content:center"><b style="font-size:{fs}px;line-height:1;font-weight:700">P{i}</b><span style="font-size:{fs*.34}px;letter-spacing:2px;color:#FFF7B8">{"★"*i}</span>{ck}</div>'
    return o
pad=scene(1180,820)+f'''<div class="x pill" style="left:32px;top:30px;width:56px;height:56px;font-size:28px">‹</div>
<img class=x src="a/jons-smile.svg" style="left:80px;top:300px;width:410px">
<div class=c style="left:540px;top:95px;width:580px;padding:42px">
<div style="font-size:36px;font-weight:600;color:#12395C">Nice to meet you!</div>
<div style="font-size:19px;color:#6E8396;margin:4px 0 30px">Tell Jons a little about you.</div>
<div style="font-size:19px;font-weight:600;margin-bottom:10px">My name is</div>
<div class=in style="height:64px;font-size:24px">Emma</div>
<div style="font-size:19px;font-weight:600;margin:28px 0 12px">I'm in</div>
<div style="display:flex;flex-wrap:wrap;gap:14px">{grades(155,86,32)}</div>
<div class=btn style="height:66px;font-size:24px;margin-top:36px">Start learning ▶</div></div>'''
ph=scene(370,848)+f'''<div class="x pill" style="left:18px;top:52px;width:46px;height:46px;font-size:24px">‹</div>
<img class=x src="a/jons-smile.svg" style="left:95px;top:60px;width:180px">
<div class=c style="left:18px;top:250px;width:334px;padding:24px 20px;border-radius:30px">
<div style="font-size:25px;font-weight:600;color:#12395C">Nice to meet you!</div>
<div style="font-size:14px;color:#6E8396;margin:3px 0 20px">Tell Jons a little about you.</div>
<div style="font-size:16px;font-weight:600;margin-bottom:8px">My name is</div>
<div class=in style="height:52px;font-size:19px">Emma</div>
<div style="font-size:16px;font-weight:600;margin:20px 0 10px">I'm in</div>
<div style="display:flex;flex-wrap:wrap;gap:10px">{grades(91,62,23)}</div>
<div class=btn style="height:54px;font-size:19px;margin-top:26px">Start learning ▶</div></div>'''
out('P','2 · Create Profile (v2)',pad,ph)
