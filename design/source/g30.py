s0=open('g13.py').read(); exec(s0[:s0.index("page('W11.html'")])
_base=scene
def scene(w,h):
    o=_base(w,h)
    o=_r.sub(r'<g transform="translate\([^)]*\) scale\([^)]*\)"><path d="M0 62 .*?</text></g>','',o)
    return _r.sub(r'scale\([^)]*\)" fill="#fff"><circle cx=-60','scale(0)" fill="#fff"><circle cx=-60',o)
CH=[('Numbers to 10,000','10k','#FF7A59',3),('Addition & Subtraction','+−','#F5A400',3),('Multiplication & Division','×÷','#22A06B',2),('Money','$','#1D9BD1',0),('Length, Mass & Volume','cm','#5B6CF0',0),('Bar Graphs','▮▯','#C152D0',0),('Fractions','½','#FF7A59',0),('Time','3:15','#F5A400',0),('Angles','∠','#22A06B',0),('Perpendicular & Parallel','⊥','#1D9BD1',0),('Area & Perimeter','m²','#5B6CF0',0)]
def stars(n,fs): return ''.join(f'<span style="color:{"#FFC933" if i<n else "#DCE5EC"}">★</span>' for i in range(3))
def tile(i,k):
    name,ic,c,n=CH[i]; fs=(24 if len(ic)<3 else 19 if len(ic)<4 else 16)*k
    cur=f'box-shadow:0 0 0 {3*k}px #FF8A3D,0 6px 16px #12395C14;' if i==2 else 'box-shadow:0 6px 16px #12395C14;'
    return f'''<div style="background:#fff;border-radius:{24*k}px;{cur}display:flex;align-items:center;gap:{13*k}px;padding:0 {14*k}px;height:{96*k}px">
<div style="flex:none;width:{58*k}px;height:{58*k}px;border-radius:{19*k}px;background:{c};color:#fff;display:flex;align-items:center;justify-content:center;font-size:{fs}px;font-weight:600">{ic}</div>
<div style="min-width:0"><div style="font-size:{12.5*k}px;color:#8297A9;font-weight:500">Chapter {i+1}</div><div style="font-size:{17.5*k}px;font-weight:600;color:#12395C;line-height:1.15">{name}</div><div style="font-size:{17*k}px;letter-spacing:2px;line-height:1.1;margin-top:{2*k}px">{stars(n,k)}</div></div></div>'''
def cont(k,iw,h):
    return f'''<div style="position:relative;border-radius:{30*k}px;background:linear-gradient(120deg,#2FB57B,#1E9566);color:#fff;padding:{22*k}px {24*k}px;height:{h}px;box-sizing:border-box;box-shadow:0 10px 24px #12395C22;overflow:hidden">
<div style="font-size:{14*k}px;font-weight:600;opacity:.85;letter-spacing:1px">CONTINUE LEARNING</div>
<div style="font-size:{27*k}px;font-weight:600;line-height:1.15;margin-top:{6*k}px;max-width:calc(100% - {iw-20}px)">Multiplication &amp; Division</div>
<div style="display:flex;align-items:center;gap:{10*k}px;margin-top:{10*k}px"><div style="width:{150*k}px;height:{10*k}px;border-radius:9px;background:#ffffff40"><div style="width:65%;height:100%;border-radius:9px;background:#FFC933"></div></div><span style="font-size:{14*k}px;font-weight:600">65%</span></div>
<div class=btn style="position:absolute;left:{24*k}px;bottom:{22*k}px;width:{160*k}px;height:{50*k}px;font-size:{19*k}px">Continue ▶</div>
<img src="a/jons-read.svg" style="position:absolute;right:{8*k}px;bottom:{-6*k}px;width:{iw}px"></div>'''
def mock(k,iw,h):
    return f'''<div style="position:relative;border-radius:{30*k}px;background:linear-gradient(120deg,#8B5CF6,#6D3FE0);color:#fff;padding:{22*k}px {24*k}px;height:{h}px;box-sizing:border-box;box-shadow:0 10px 24px #12395C22;overflow:hidden">
<div style="font-size:{14*k}px;font-weight:600;opacity:.85;letter-spacing:1px">P3 · ALL CHAPTERS</div>
<div style="font-size:{27*k}px;font-weight:600;margin-top:{6*k}px">Mock Exam</div>
<div style="position:absolute;left:{24*k}px;bottom:{22*k}px;background:#fff;color:#6D3FE0;border-radius:99px;font-weight:600;font-size:{18*k}px;padding:{12*k}px {24*k}px">Try it ▶</div>
<img src="a/jons-cup.svg" style="position:absolute;right:{10*k}px;bottom:{-4*k}px;width:{iw}px"></div>'''
def head(k):
    return f'''<div style="display:flex;align-items:center;gap:{12*k}px">
<div style="width:{64*k}px;height:{64*k}px;border-radius:50%;background:#fff;box-shadow:0 6px 16px #12395C1c;overflow:hidden"><img src="a/jons-happy.svg" style="width:112%;margin:-2% 0 0 -6%"></div>
<div style="flex:1"><div style="font-size:{29*k}px;font-weight:600;color:#12395C;line-height:1.1">Hi, Emma!</div><div style="font-size:{16*k}px;color:#4F6B82">What shall we learn today?</div></div>
<div style="background:#22A06B;color:#fff;border-radius:99px;font-weight:600;font-size:{21*k}px;padding:{10*k}px {19*k}px;box-shadow:0 4px 0 #1A7F55">P3 ▾</div>
<div style="width:{48*k}px;height:{48*k}px;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center;box-shadow:0 6px 16px #12395C1c"><svg viewBox="0 0 24 24" style="width:{26*k}px" fill=none stroke="#12395C" stroke-width=2.2 stroke-linecap=round><rect x=5 y=10.5 width=14 height=10 rx=3 /><path d="M8 10 V7.5 a4 4 0 0 1 8 0 V10"/></svg></div></div>'''
def nav(k,w,bot,pad):
    ic=[('Home','<path d="M4 11 L12 4 L20 11 V20 H14 V14 H10 V20 H4Z"/>'),('Progress','<path d="M5 20 V12 M12 20 V5 M19 20 V9"/>'),('Mistakes','<path d="M19 12 a7 7 0 1 1 -2.2 -5.1 M19 4 V8 H15"/>'),('Settings','<circle cx=12 cy=12 r=3.2 /><path d="M12 2.5V6 M12 18V21.500 M2.5 12H6 M18 12H21.500 M5.300 5.300 7.700 7.700 M16.300 16.300 18.700 18.700 M5.300 18.700 7.700 16.300 M16.300 7.700 18.700 5.300"/>')]
    o=''
    for j,(t,p) in enumerate(ic):
        c='#F06F1C' if j==0 else '#8297A9'; bg='#FFEBDC' if j==0 else 'transparent'
        o+=f'<div style="flex:1;display:flex;flex-direction:column;align-items:center;gap:{3*k}px;color:{c}"><div style="background:{bg};border-radius:99px;padding:{5*k}px {17*k}px"><svg viewBox="0 0 24 24" style="width:{27*k}px;display:block" fill=none stroke="{c}" stroke-width=2.2 stroke-linecap=round stroke-linejoin=round>{p}</svg></div><span style="font-size:{13*k}px;font-weight:600">{t}</span></div>'
    return f'<div style="position:absolute;left:50%;width:{w}px;margin-left:{-w/2}px;bottom:{bot}px;background:#fff;border-radius:{32*k}px;display:flex;padding:{9*k}px {6*k}px {pad}px;box-shadow:0 8px 26px #12395C26">{o}</div>'
wash='<div style="position:absolute;inset:0;background:linear-gradient(#ffffff40,#ffffffa6 45%,#ffffff8c)"></div>'
def sec(k,m): return f'<div style="display:flex;justify-content:space-between;align-items:baseline;margin:{m}"><span style="font-size:{22*k}px;font-weight:600;color:#12395C">P3 Chapters</span><span style="font-size:{15*k}px;font-weight:500;color:#4F6B82">11 chapters</span></div>'
def grid(cols,k,n,g): return f'<div style="display:grid;grid-template-columns:repeat({cols},1fr);gap:{g}px">{"".join(tile(i,k) for i in range(n))}</div>'
L_=wash+f'''<div style="position:absolute;left:40px;right:40px;top:28px">{head(1)}
<div style="display:grid;grid-template-columns:1.75fr 1fr;gap:18px;margin-top:22px">{cont(1,200,208)}{mock(1,150,208)}</div>{sec(1,"22px 4px 12px")}{grid(3,1,9,16)}</div>'''+nav(1,560,16,7)
P_=wash+f'''<div style="position:absolute;left:36px;right:36px;top:42px">{head(1.05)}
<div style="margin-top:26px">{cont(1.08,215,220)}</div><div style="margin-top:18px">{mock(1,135,160)}</div>{sec(1.05,"28px 4px 14px")}{grid(2,1.02,8,16)}</div>'''+nav(1.05,590,22,8)
H_=wash+f'''<div style="position:absolute;left:16px;right:16px;top:58px">{head(.72)}
<div style="margin-top:18px">{cont(.78,128,172)}</div><div style="margin-top:12px">{mock(.72,100,118)}</div>{sec(.8,"20px 3px 10px")}{grid(1,.8,3,10)}</div>'''+nav(.8,350,16,8)
page('H1.html','3 · Home · P3 (v1.1)',L_,P_,H_)
