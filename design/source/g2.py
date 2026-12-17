F='node_modules/@fontsource/fredoka/files/fredoka-latin-%d-normal.woff2'
base=''.join("@font-face{font-family:F;font-weight:%d;src:url(%s)}"%(w,F%w) for w in (400,500,600,700))
base+='''*{box-sizing:border-box;margin:0}body{width:1720px;height:980px;background:#E9EDF2;font-family:F;position:relative}
.d{position:absolute;background:#1b1f26;overflow:hidden}.pad{left:40px;top:86px;width:1208px;height:848px;border-radius:38px;padding:14px}
.ph{left:1290px;top:66px;width:390px;height:868px;border-radius:56px;padding:10px}
.s{position:relative;width:100%;height:100%;overflow:hidden;color:var(--ink)}.pad .s{border-radius:25px}.ph .s{border-radius:47px}
.t{position:absolute;top:26px;left:48px;font-size:30px;font-weight:600;color:#17324D}.x{position:absolute}
.pill{background:var(--pill);border-radius:999px;font-weight:600;display:flex;align-items:center;justify-content:center;box-shadow:var(--sh);border:var(--bd)}
.hero{position:absolute;background:var(--hero);color:var(--heroink);box-shadow:var(--sh);border:var(--bd);overflow:hidden}
.btn{background:var(--btn);color:var(--btnink);border-radius:999px;display:flex;align-items:center;justify-content:center;font-weight:600;box-shadow:var(--btnsh);border:var(--bd)}
.card{border-radius:var(--r);padding:14px;box-shadow:var(--sh);border:var(--bd);display:flex;flex-direction:column;justify-content:space-between;position:relative}
.card.now{outline:5px solid var(--btn);outline-offset:2px}
.ic{width:50px;height:50px;border-radius:16px;display:flex;align-items:center;justify-content:center;font-size:23px;font-weight:700;color:#fff}
.tab{position:absolute;display:flex;justify-content:space-around;align-items:center;background:var(--pill);border-radius:999px;box-shadow:var(--sh);border:var(--bd);font-weight:500;color:var(--muted);height:64px}
.tab b{font-weight:600;color:var(--btnink);background:var(--btn);border-radius:999px;padding:11px 24px}.ph .tab b{padding:10px 15px}
'''
ch=[('Numbers to 10 000',3,'123'),('Addition &amp; Subtraction',2,'+−'),('Word Problems',0,'?'),('Times Tables 6–9',0,'×'),('Multiply &amp; Divide',0,'÷'),('More Word Problems',0,'!?'),('Bar Graphs',0,'▮')]
acc=['#22A06B','#F27A2E','#3D6FE0','#8B5CF6','#E0A100','#E2557A','#0E9BB5']
def cards(T,n,w,h,fs):
    o=''
    for i,(nm,s,ic) in enumerate(ch[:n]):
        sub='Done ✓' if i==0 else '3 of 8' if i==1 else 'Start'
        o+=f'<div class="card{" now" if i==1 else ""}" style="width:{w}px;height:{h}px;background:{T["cards"][i]}"><div style="display:flex;justify-content:space-between;align-items:start"><div class=ic style="background:{acc[i]}">{ic}</div><span style="font-size:12px;font-weight:500;color:var(--muted)">CH {i+1}</span></div><div style="font-size:{fs}px;font-weight:600;line-height:1.12">{nm}</div><div style="font-size:12px;color:var(--muted);display:flex;justify-content:space-between"><span>{sub}</span><span><span style="color:#F0A800">{"★"*s}</span><span style="opacity:.25">{"★"*(3-s)}</span></span></div></div>'
    return o
def tab(l,t,w,fs): return f'<div class=tab style="left:{l}px;top:{t}px;width:{w}px;font-size:{fs}px"><b>Home</b><span>Progress</span><span>Settings</span></div>'
def build(T):
    v=';'.join(f'--{k}:{x}' for k,x in T['vars'].items())
    img=f'a/jons-{T["jons"]}.svg'
    pad=f'''{T["bgpad"]}
<div class=x style="left:36px;top:28px"><div style="font-size:33px;font-weight:600;color:var(--top)">Hi Emma!</div><div style="font-size:18px;color:var(--top);opacity:.75">Primary 3 · Maths</div></div>
<div class="x pill" style="right:36px;top:32px;height:54px;padding:0 22px;font-size:20px">🔥 3 days&emsp;⭐ 48</div>
<div class=hero style="left:36px;top:122px;width:380px;height:590px;border-radius:36px;padding:28px;text-align:center">{T["heroart"]}<img src="{img}" style="position:relative;width:275px"><div style="position:relative"><div style="font-size:15px;opacity:.8;margin-top:4px">CHAPTER 2 · LESSON 4 OF 8</div><div style="font-size:30px;font-weight:600;line-height:1.15;margin:8px 0 20px">Addition &amp; Subtraction</div><div class=btn style="height:62px;font-size:23px">Continue ▶</div></div></div>
<div class=x style="left:446px;top:118px;font-size:23px;font-weight:600;color:var(--top)">My chapters</div>
<div class=x style="left:446px;top:162px;width:700px;display:flex;flex-wrap:wrap;gap:17px">{cards(T,7,222,172,19)}</div>{tab(340,738,500,18)}'''
    ph=f'''{T["bgph"]}
<div class=x style="left:20px;top:52px"><div style="font-size:27px;font-weight:600;color:var(--top)">Hi Emma!</div><div style="font-size:15px;color:var(--top);opacity:.75">Primary 3 · Maths</div></div>
<div class="x pill" style="right:18px;top:58px;height:44px;padding:0 13px;font-size:15px">🔥 3&ensp;⭐ 48</div>
<div class=hero style="left:18px;top:130px;width:334px;height:228px;border-radius:30px;padding:20px"><img src="{img}" style="position:absolute;right:-12px;top:10px;width:148px"><div style="position:relative"><div style="font-size:11px;opacity:.8">CH 2 · LESSON 4 OF 8</div><div style="font-size:22px;font-weight:600;line-height:1.15;width:180px;margin-top:8px">Addition &amp; Subtraction</div></div><div class=btn style="position:absolute;left:20px;right:20px;bottom:18px;height:50px;font-size:19px">Continue ▶</div></div>
<div class=x style="left:20px;top:378px;font-size:20px;font-weight:600;color:var(--top)">My chapters</div>
<div class=x style="left:18px;top:418px;width:334px;display:flex;flex-wrap:wrap;gap:12px">{cards(T,4,161,156,16)}</div>{tab(14,772,342,14)}'''
    open(T['k']+'.html','w').write(f'<!doctype html><meta charset=utf-8><style>{base}.s{{{v}}}</style><div class=t>{T["title"]}</div><div class="d pad"><div class=s>{pad}</div></div><div class="d ph"><div class=s>{ph}</div></div>')
def scene(w,h):
    return f'''<svg class=x width={w} height={h} viewBox="0 0 1180 820" preserveAspectRatio="xMidYMid slice"><defs><linearGradient id=sk x2=0 y2=1><stop stop-color="#8FD3FF"/><stop offset=1 stop-color="#E4F6FF"/></linearGradient></defs><rect width=1180 height=820 fill="url(#sk)"/><g fill="#fff" opacity=".9"><ellipse cx=520 cy=60 rx=90 ry=28 /><ellipse cx=570 cy=42 rx=55 ry=32 /><ellipse cx=860 cy=120 rx=80 ry=24 /></g><path d="M0 600 Q300 500 620 600 T1180 570 V820 H0Z" fill="#9EDC8A"/><path d="M0 700 Q350 620 700 710 T1180 690 V820 H0Z" fill="#68C172"/></svg>'''
def stars(w,h):
    import random; random.seed(4)
    s=''.join(f'<circle cx={random.randint(0,w)} cy={random.randint(0,h)} r={random.choice([1.5,2,3])} fill="#fff" opacity="{random.uniform(.3,.9):.2f}"/>' for _ in range(w*h//6000))
    return f'<svg class=x width={w} height={h}><defs><linearGradient id=n x2=0 y2=1><stop stop-color="#111B47"/><stop offset=1 stop-color="#2B3A8C"/></linearGradient></defs><rect width="100%" height="100%" fill="url(#n)"/>{s}</svg>'
def grid(): return '<div class=x style="inset:0;background:#FBF6EA;background-image:linear-gradient(#DCE6EE 1px,transparent 1px),linear-gradient(90deg,#DCE6EE 1px,transparent 1px);background-size:32px 32px"></div>'
def blobs(w,h): return f'<div class=x style="inset:0;background:radial-gradient(circle at 10% 10%,#FFD9E6 0,transparent 45%),radial-gradient(circle at 95% 15%,#D8E4FF 0,transparent 50%),radial-gradient(circle at 60% 100%,#D5F5E3 0,transparent 55%),#FFFDF9"></div>'
S='0 10px 26px #1B365018'
th=[
dict(k='C',title='C · Sunny Park',jons='hi',bgpad=scene(1180,820),bgph=scene(370,848),heroart='',cards=['#ffffffee']*7,
 vars=dict(ink='#17324D',top='#12395C',muted='#6E8396',pill='#fff',sh=S,bd='0',r='26px',hero='#ffffffd9',heroink='#17324D',btn='#FF8A3D',btnink='#fff',btnsh='0 6px 0 #D9681F')),
dict(k='D',title='D · Starry Night',jons='read',bgpad=stars(1180,820),bgph=stars(370,848),heroart='<div class=x style="left:45px;top:35px;width:290px;height:290px;border-radius:50%;background:radial-gradient(#FFE9A855,transparent 70%)"></div>',cards=['#ffffff14']*7,
 vars=dict(ink='#fff',top='#fff',muted='#AFC0F0',pill='#ffffff1a',sh='none',bd='1.5px solid #ffffff26',r='26px',hero='linear-gradient(165deg,#4C5FD5,#7B4FD0)',heroink='#fff',btn='#FFC531',btnink='#3D2D00',btnsh='0 0 26px #FFC53166')),
dict(k='E',title='E · Maths Notebook',jons='think',bgpad=grid(),bgph=grid(),heroart='',cards=['#fff']*7,
 vars=dict(ink='#22303C',top='#22303C',muted='#6B7A88',pill='#fff',sh='5px 5px 0 #22303C',bd='2.5px solid #22303C',r='18px',hero='#FFE27A',heroink='#22303C',btn='#2F6BFF',btnink='#fff',btnsh='4px 4px 0 #22303C')),
dict(k='G',title='G · Soft Candy',jons='happy',bgpad=blobs(0,0),bgph=blobs(0,0),heroart='<div class=x style="left:55px;top:55px;width:270px;height:270px;border-radius:50%;background:#ffffff66"></div>',cards=['#E3F6EC','#FFE9DA','#E6EEFF','#EFE7FF','#FFF3C4','#FFE4EC','#DDF3F8'],
 vars=dict(ink='#3A3152',top='#3A3152',muted='#7D7495',pill='#fff',sh='0 12px 28px #6B4F9B1c',bd='0',r='32px',hero='linear-gradient(165deg,#C9B8FF,#FFB8D2)',heroink='#3A3152',btn='#7C5CFC',btnink='#fff',btnsh='0 8px 20px #7C5CFC55')),
]
for T in th: T['title']=T['title'].replace('G ·','F ·'); build(T)
