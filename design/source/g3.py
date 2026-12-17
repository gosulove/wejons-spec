exec(open('g2.py').read().split("for T in th: T['title']")[0])
T=th[0]; v=';'.join(f'--{k}:{x}' for k,x in T['vars'].items())
def out(k,title,pad,ph):
    open(k+'.html','w').write(f'<!doctype html><meta charset=utf-8><style>{base}.s{{{v}}}.c{{position:absolute;background:#ffffffe6;box-shadow:{S};border-radius:36px}}.g{{display:flex;align-items:center;justify-content:center;border-radius:22px;background:#fff;font-weight:700;box-shadow:0 4px 0 #D5E5F0}}.g.on{{background:#FF8A3D;color:#fff;box-shadow:0 4px 0 #D9681F}}.in{{background:#fff;border:3px solid #CFE6F7;border-radius:20px;display:flex;align-items:center;padding:0 20px;font-weight:600}}</style><div class=t>{title}</div><div class="d pad"><div class=s>{pad}</div></div><div class="d ph"><div class=s>{ph}</div></div>')
def chip(t): return f'<span class=pill style="padding:9px 16px">{t}</span>'
pad=scene(1180,820)+f'''<img class=x src="a/jons-hi.svg" style="left:90px;top:210px;width:450px">
<div class=c style="left:600px;top:150px;width:500px;padding:46px 42px;text-align:center">
<div style="font-size:64px;font-weight:700;color:#12395C">WeJons</div>
<div style="font-size:27px;font-weight:600;margin-top:6px">Hi, I'm Jons!</div>
<div style="font-size:21px;color:#6E8396;margin:6px 0 26px">Let's learn Primary Maths together.</div>
<div style="display:flex;gap:10px;justify-content:center;font-size:16px;margin-bottom:32px">{chip("📖 Lessons")}{chip("✏️ Practice")}{chip("⭐ Stars")}</div>
<div class=btn style="height:68px;font-size:25px">Let's go ▶</div>
<div style="font-size:15px;color:#6E8396;margin-top:20px">Privacy Policy · Terms of Use</div></div>'''
ph=scene(370,848)+f'''<img class=x src="a/jons-hi.svg" style="left:45px;top:75px;width:290px">
<div class=c style="left:18px;top:385px;width:334px;padding:28px 22px;text-align:center;border-radius:30px">
<div style="font-size:46px;font-weight:700;color:#12395C">WeJons</div>
<div style="font-size:22px;font-weight:600">Hi, I'm Jons!</div>
<div style="font-size:16px;color:#6E8396;margin:6px 0 24px">Let's learn Primary Maths together.</div>
<div class=btn style="height:56px;font-size:21px">Let's go ▶</div>
<div style="font-size:12px;color:#6E8396;margin-top:16px">Privacy Policy · Terms of Use</div></div>'''
out('W','1 · Welcome',pad,ph)
def grades(w,h,fs): return ''.join(f'<div class="g{" on" if i==3 else ""}" style="width:{w}px;height:{h}px;font-size:{fs}px">P{i}</div>' for i in range(1,7))
pad=scene(1180,820)+f'''<div class="x pill" style="left:32px;top:30px;width:56px;height:56px;font-size:28px">‹</div>
<img class=x src="a/jons-smile.svg" style="left:85px;top:220px;width:400px">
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
out('P','2 · Create Profile',pad,ph)
