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
page('W8.html','1 · Welcome (v8)',row('hi',450,card8(500,38,1,.95,74),45),colc('hi',265,card8(560,40,1.05,1.08,86),-10,95),colc('hi',165,card8(340,20,.68,.68,50),-6,78))
scene=wscene
page('N8.html','2 · Name (v1)',back(32,30,56)+row('smile',420,name_card(500,42,1),45),back(32,30,56)+colc('smile',340,name_card(560,44,1.08),-12,150),back(16,50,46)+colc('smile',215,name_card(340,22,.7),-8,90))
