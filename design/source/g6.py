exec(open('g5run.py').read().split("def chip(t)")[0])
_s=open('g5run.py').read(); exec(_s[_s.index('def grades'):_s.index('pad=scene(1180,820)+f\'\'\'<div class="x pill"')])
def chip(t,fs): return f'<span class=pill style="padding:9px 15px;font-size:{fs}px">{t}</span>'
def welcome_card(w,p,k,chips=True):
    c=f'<div style="display:flex;gap:10px;justify-content:center;margin-bottom:{30*k}px">{chip("📖 Lessons",16*k)}{chip("✏️ Practice",16*k)}{chip("⭐ Stars",16*k)}</div>' if chips else ''
    return f'''<div class=c style="position:relative;width:{w}px;padding:{p}px;text-align:center">
<img src="a/logo.png" style="width:{400*k}px;display:block;margin:0 auto {18*k}px">
<div style="font-size:{27*k}px;font-weight:600">Hi, I'm Jons!</div>
<div style="font-size:{21*k}px;color:#6E8396;margin:{6*k}px 0 {26*k}px">Let's learn Primary Maths together.</div>{c}
<div class=btn style="height:{68*k}px;font-size:{25*k}px">Let's go ▶</div>
<div style="font-size:{15*k}px;color:#6E8396;margin-top:{18*k}px">Privacy Policy · Terms of Use</div></div>'''
def profile_card(w,p,k,gw):
    return f'''<div class=c style="position:relative;width:{w}px;padding:{p}px">
<div style="font-size:{36*k}px;font-weight:600;color:#12395C">Nice to meet you!</div>
<div style="font-size:{19*k}px;color:#6E8396;margin:{4*k}px 0 {26*k}px">Tell Jons a little about you.</div>
<div style="font-size:{19*k}px;font-weight:600;margin-bottom:{10*k}px">My name is</div>
<div class=in style="height:{62*k}px;font-size:{24*k}px">Emma</div>
<div style="font-size:{19*k}px;font-weight:600;margin:{24*k}px 0 {12*k}px">I'm in</div>
<div style="display:flex;flex-wrap:wrap;gap:{14*k}px">{grades(gw,86*k,32*k)}</div>
<div class=btn style="height:{64*k}px;font-size:{24*k}px;margin-top:{30*k}px">Start learning ▶</div></div>'''
def sticker(l,t,fs): return f'<div class="x pill" style="left:{l}px;top:{t}px;border-radius:{fs*1.3}px;padding:{fs*.6}px {fs}px;font-size:{fs}px;gap:{fs*.6}px;line-height:1.25;transform:rotate(-4deg)"><span style="background:#22A06B;color:#fff;border-radius:50%;width:{fs*1.7}px;height:{fs*1.7}px;display:flex;align-items:center;justify-content:center">✓</span><span>Follows the latest<br>Singapore MOE syllabus</span></div>'
def back(l,t,s): return f'<div class="x pill" style="left:{l}px;top:{t}px;width:{s}px;height:{s}px;font-size:{s/2}px">‹</div>'
def row(img,iw,card,gap): return f'<div class=x style="inset:0;display:flex;align-items:center;justify-content:center;gap:{gap}px"><img src="a/jons-{img}.svg" style="position:relative;width:{iw}px">{card}</div>'
def col(img,iw,card,gap,pt): return f'<div class=x style="inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:{gap}px;padding-top:{pt}px"><img src="a/jons-{img}.svg" style="position:relative;width:{iw}px">{card}</div>'
def dev(label,x,y,w,h,r,inner,sw,sh):
    return f'<div class=lab style="left:{x}px;top:{y-44}px">{label}</div><div class=d style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:{r}px;padding:14px"><div class=s style="border-radius:{r-13}px">{scene(sw,sh)}{inner}</div></div>'
def out(name,title,L,P,H):
    html=f'<!doctype html><meta charset=utf-8><style>{base}body{{width:2650px;height:1370px}}.s{{{v}}}.c{{background:#ffffffe6;box-shadow:{S};border-radius:36px}}.in{{background:#fff;border:3px solid #CFE6F7;border-radius:20px;display:flex;align-items:center;padding:0 20px;font-weight:600}}.lab{{position:absolute;font-size:25px;font-weight:500;color:#5F7387}}</style><div class=t>{title}</div>'
    html+=dev('iPad · Landscape',40,310,1208,848,38,L,1180,820)+dev('iPad · Portrait',1300,130,848,1208,38,P,820,1180)+dev('iPhone · Portrait',2205,310,404,876,58,H,376,848)+'</html>'
    open(name+'.html','w').write(html)
out('W6','1 · Welcome (v4)',
  sticker(26,28,17)+row('hi',450,welcome_card(500,42,1),45),
  sticker(26,28,17)+col('hi',390,welcome_card(560,42,1.05),10,70),
  sticker(14,54,11)+col('hi',225,welcome_card(340,22,.68,False),4,80))
out('P6','2 · Create Profile (v4)',
  back(32,30,56)+row('smile',410,profile_card(560,38,1,152),45),
  back(32,30,56)+col('smile',320,profile_card(620,38,1.05,170),6,30),
  back(16,50,46)+col('smile',175,profile_card(340,20,.7,90),2,30))
