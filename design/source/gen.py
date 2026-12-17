F='node_modules/@fontsource/fredoka/files/fredoka-latin-%d-normal.woff2'
css=''.join("@font-face{font-family:F;font-weight:%d;src:url(%s)}"%(w,F%w) for w in (400,500,600,700))
css+='''*{box-sizing:border-box;margin:0}body{width:1720px;height:980px;background:#E9EDF2;font-family:F;color:#17324D;position:relative}
.d{position:absolute;background:#1b1f26;overflow:hidden}.pad{left:40px;top:86px;width:1208px;height:848px;border-radius:38px;padding:14px}
.ph{left:1290px;top:66px;width:390px;height:868px;border-radius:56px;padding:10px}
.s{position:relative;width:100%;height:100%;overflow:hidden}.pad .s{border-radius:25px}.ph .s{border-radius:47px}
.t{position:absolute;top:26px;left:48px;font-size:30px;font-weight:600}.x{position:absolute}
.b{background:#fff;border-radius:999px;font-weight:600;display:flex;align-items:center;justify-content:center;box-shadow:0 4px 14px #17324D18}
.tab{position:absolute;display:flex;justify-content:space-around;align-items:center;background:#fff;border-radius:999px;box-shadow:0 8px 24px #17324D22;font-weight:500;color:#7A8B9C}
.tab b{font-weight:600;color:#fff;border-radius:999px;padding:12px 26px}
'''
ch=[('Numbers to 10 000',3),('Addition &amp; Subtraction',2),('Word Problems',0),('Times Tables 6–9',0),('Multiply &amp; Divide',0),('More Word Problems',0),('Bar Graphs',0)]
def page(title,pad,ph,extra):
    return f'<!doctype html><meta charset=utf-8><style>{css}{extra}</style><div class=t>{title}</div><div class="d pad"><div class=s>{pad}</div></div><div class="d ph"><div class=s>{ph}</div></div>'
def tab(c,l,t,w,fs):
    return f'<div class=tab style="left:{l}px;top:{t}px;width:{w}px;height:66px;font-size:{fs}px"><b style="background:{c}">Home</b><span>Progress</span><span>Settings</span></div>'
# ---------- A: river map
def node(i,x,y,r,fs,lab=True):
    st='done' if i==0 else 'now' if i==1 else 'lock'
    col={'done':'#22A06B','now':'#FF8A3D','lock':'#fff'}[st]
    fc='#fff' if st!='lock' else '#8AA0B5'
    h=f'<div class=x style="left:{x-r}px;top:{y-r}px;width:{2*r}px;height:{2*r}px;border-radius:50%;background:{col};border:6px solid #fff;box-shadow:0 8px 0 #2F7FB833;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:{r*.8}px;color:{fc}">{i+1}</div>'
    if lab: h+=f'<div class="x b" style="left:{x-95}px;top:{y+r+10}px;width:190px;height:38px;font-size:{fs}px;border-radius:14px">{ch[i][0]}</div>'
    return h
pts=[(120,585),(280,430),(445,590),(605,400),(765,575),(920,385),(1070,545)]
path='M'+' L'.join(f'{x} {y}' for x,y in pts)
pad='''<div class=x style="inset:0;background:linear-gradient(#CDEEFF 0 30%,#BFE8A8 30%)"></div>
<svg class=x width=1180 height=820><path d="M0 500 C250 330 380 700 600 500 S980 300 1180 470" stroke="#7CC8F2" stroke-width=240 fill=none opacity=.75 /><path d="@@" stroke="#fff" stroke-width=9 stroke-dasharray="2 22" stroke-linecap=round stroke-linejoin=round fill=none /></svg>'''.replace('@@',path)
pad+=''.join(node(i,x,y,46,16) for i,(x,y) in enumerate(pts))
pad+='''<img class=x src="a/jons-hi.svg" style="left:205px;top:205px;width:175px">
<div class="x b" style="left:28px;top:24px;height:58px;padding:0 24px;font-size:23px">Hi Emma!&nbsp;<span style="color:#7A8B9C;font-weight:500">· P3</span></div>
<div class="x b" style="right:28px;top:24px;height:58px;padding:0 22px;font-size:21px">🔥 3 days&emsp;⭐ 48</div>
<div class=x style="left:390px;top:105px;width:520px;background:#fff;border-radius:28px;padding:20px 24px;display:flex;align-items:center;box-shadow:0 10px 26px #17324D1c"><div style="flex:1"><div style="font-size:15px;color:#7A8B9C">Chapter 2 · Lesson 4 of 8</div><div style="font-size:25px;font-weight:600">Addition &amp; Subtraction</div></div><div class=b style="background:#FF8A3D;color:#fff;height:58px;padding:0 28px;font-size:22px">Continue ▶</div></div>'''
pad+=tab('#2F7FB8',340,738,500,18)
ph='''<div class=x style="inset:0;background:#BFE8A8"></div><svg class=x width=370 height=848><path d="M190 120 C20 280 360 420 190 580 S60 780 190 880" stroke="#7CC8F2" stroke-width=190 fill=none opacity=.75 /></svg>'''
pp=[(105,345,0),(255,465,1),(115,585,2),(255,690,3)]
for x,y,i in pp: ph+=node(i,x,y,37,13,False)+f'<div class="x b" style="left:{x-80}px;top:{y+42}px;width:160px;height:28px;font-size:12px;border-radius:10px">{ch[i][0]}</div>'
ph+='''<div class="x b" style="left:18px;top:50px;height:48px;padding:0 16px;font-size:18px">Hi Emma! · P3</div><div class="x b" style="right:18px;top:50px;height:48px;padding:0 14px;font-size:16px">🔥 3&ensp;⭐ 48</div>
<div class=x style="left:18px;top:116px;width:334px;background:#fff;border-radius:24px;padding:16px;box-shadow:0 10px 26px #17324D1c"><div style="font-size:13px;color:#7A8B9C">Chapter 2 · Lesson 4 of 8</div><div style="font-size:21px;font-weight:600;margin-bottom:12px">Addition &amp; Subtraction</div><div class=b style="background:#FF8A3D;color:#fff;height:48px;font-size:19px">Continue ▶</div></div>
<img class=x src="a/jons-hi.svg" style="left:258px;top:315px;width:105px">'''
ph+=tab('#2F7FB8',14,770,342,14).replace('12px 26px','12px')
open('A.html','w').write(page('A · River Adventure',pad,ph,'.ph .tab b{padding:11px 16px}'))
# ---------- B: clean cards
cols=['#DDF3E8','#FFE7D3','#E5EDFF','#F3E6FF','#FFF1BF','#FFE1E8','#DFF4FB']
def card(i,w,h,fs):
    n,s=ch[i]
    sub='Done ✓' if i==0 else '3 of 8 lessons' if i==1 else 'Not started'
    bd='border:4px solid #FF8A3D;' if i==1 else 'border:4px solid transparent;'
    return f'<div style="width:{w}px;height:{h}px;background:{cols[i]};border-radius:24px;{bd}padding:14px 16px;display:flex;flex-direction:column;justify-content:space-between"><div style="font-size:13px;font-weight:500;color:#5F7387">CHAPTER {i+1}</div><div style="font-size:{fs}px;font-weight:600;line-height:1.15">{n}</div><div style="font-size:13px;color:#5F7387">{sub}&ensp;<span style="color:#E8A400">{"★"*s}</span><span style="color:#17324D22">{"★"*(3-s)}</span></div></div>'
pad='''<div class=x style="inset:0;background:#FFF9F0"></div>
<div class=x style="left:36px;top:30px"><div style="font-size:33px;font-weight:600">Hi Emma!</div><div style="font-size:18px;color:#7A8B9C">Primary 3 · Maths</div></div>
<div class="x b" style="right:36px;top:34px;height:56px;padding:0 22px;font-size:20px">🔥 3 days&emsp;⭐ 48</div>
<div class=x style="left:36px;top:122px;width:390px;height:590px;border-radius:36px;background:linear-gradient(160deg,#4FA8E8,#2563C9);color:#fff;padding:30px;text-align:center"><img src="a/jons-read.svg" style="width:270px"><div style="font-size:16px;opacity:.85;margin-top:8px">CHAPTER 2 · LESSON 4 OF 8</div><div style="font-size:31px;font-weight:600;line-height:1.15;margin:8px 0 22px">Addition &amp; Subtraction</div><div class=b style="background:#FFC531;color:#4A3500;height:64px;font-size:24px">Continue ▶</div></div>
<div class=x style="left:454px;top:122px;font-size:23px;font-weight:600">My chapters</div>
<div class=x style="left:454px;top:168px;width:694px;display:flex;flex-wrap:wrap;gap:17px">'''+''.join(card(i,220,169,21) for i in range(7))+'</div>'
pad+=tab('#2563C9',340,736,500,18)
ph='''<div class=x style="inset:0;background:#FFF9F0"></div>
<div class=x style="left:20px;top:54px"><div style="font-size:27px;font-weight:600">Hi Emma!</div><div style="font-size:15px;color:#7A8B9C">Primary 3 · Maths</div></div>
<div class="x b" style="right:18px;top:58px;height:46px;padding:0 14px;font-size:16px">🔥 3&ensp;⭐ 48</div>
<div class=x style="left:18px;top:132px;width:334px;height:230px;border-radius:30px;background:linear-gradient(160deg,#4FA8E8,#2563C9);color:#fff;padding:20px"><img src="a/jons-read.svg" style="position:absolute;right:-8px;top:8px;width:140px"><div style="font-size:12px;opacity:.85">CHAPTER 2 · LESSON 4 OF 8</div><div style="font-size:23px;font-weight:600;line-height:1.15;width:190px;margin-top:8px">Addition &amp; Subtraction</div><div class=b style="position:absolute;left:20px;right:20px;bottom:20px;background:#FFC531;color:#4A3500;height:52px;font-size:20px">Continue ▶</div></div>
<div class=x style="left:20px;top:384px;font-size:20px;font-weight:600">My chapters</div>
<div class=x style="left:18px;top:424px;width:334px;display:flex;flex-wrap:wrap;gap:12px">'''+''.join(card(i,161,150,17) for i in range(4))+'</div>'
ph+=tab('#2563C9',14,768,342,14)
open('B.html','w').write(page('B · Clean Cards',pad,ph,'.ph .tab b{padding:11px 16px}'))
