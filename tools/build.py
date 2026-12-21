import re,math,random
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
O='./'
def F(n,f): return TTFont(f'node_modules/@fontsource/{n}/files/{n}-latin-{f}.woff')
H=F('cinzel','400-normal'); I=F('cormorant-garamond','400-italic'); S=F('outfit','300-normal')
def text(s,f,size,x,y,fill,anchor='middle',sp=0):
    gs=f.getGlyphSet(); cm=f.getBestCmap(); k=size/f['head'].unitsPerEm
    names=[cm.get(ord(c),'.notdef') for c in s]
    w=sum(gs[n].width*k+sp for n in names)-sp
    cx=x-(w/2 if anchor=='middle' else 0); out=''
    for n in names:
        p=SVGPathPen(gs); gs[n].draw(p)
        out+=f'<path transform="translate({cx:.1f} {y}) scale({k:.4f} {-k:.4f})" d="{p.getCommands()}"/>'
        cx+=gs[n].width*k+sp
    return f'<g fill="{fill}">{out}</g>', w
def T(*a,**k): return text(*a,**k)[0]
CREAM,ROSE,WINE,BURG,BG='#fcefe3','#dea695','#3a0e0f','#63363e','#1a0506'
def star(x,y,r,d=0):
    return f'<path class="s" style="animation-delay:{d}s" fill="{ROSE}" d="M{x} {y-r}Q{x} {y} {x+r*.7} {y}Q{x} {y} {x} {y+r}Q{x} {y} {x-r*.7} {y}Q{x} {y} {x} {y-r}Z"/>'
def line(x1,x2,y): return f'<path d="M{x1} {y}H{x2}" stroke="{ROSE}" stroke-opacity=".6"/>'

CSS='<style>.s{animation:t 4s ease-in-out infinite}@keyframes t{50%{opacity:.25}}@media(prefers-reduced-motion:reduce){.s{animation:none}}</style>'
def svg(n,w,h,body,label):
    open(O+f'assets/{n}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{label}">{CSS}{body}</svg>')
def panel(w,h): return f'<rect width="{w}" height="{h}" rx="18" fill="{BG}"/>'
import re,os,base64,random
random.seed(4)
h=open('c.html').read() if os.path.exists('c.html') else ''
days=sorted((d,int(l)) for d,l in re.findall(r'data-date="([\d-]+)"[^>]*data-level="(\d)"',h))
tm=re.search(r'([\d,]+)\s+contributions?\s+in',h); total=tm.group(1) if tm else None
photo='photo.png'
assert days, 'No contribution data; keeping the old card'
b=''; y=0
def bg(y,hh):
    o=f'<rect y="{y}" width="900" height="{hh}" rx="18" fill="{BG}"/>'
    for i in range(3): o+=f'<circle cx="{random.randint(150,750)}" cy="{y+hh*random.uniform(.3,.7):.0f}" r="{min(hh*.3,150):.0f}" fill="url(#g)" class="fl" style="animation-delay:{-i*3}s"/>'
    for i in range(int(hh/11)): o+=f'<circle class="s" style="animation-delay:{random.random()*4:.1f}s" cx="{random.randint(12,888)}" cy="{y+random.randint(12,hh-12)}" r="{random.choice([1,1,1.5,3])}" fill="{ROSE}" opacity=".7"/>'
    return o
def title(s):
    global b,y
    t,w=text(s,I,34,450,y+48,CREAM); a=420-w/2
    b+=f'<rect y="{y+8}" width="900" height="60" rx="14" fill="{BG}"/>'+t+line(90,a,y+38)+line(900-a,810,y+38)+star(55,y+38,14)+star(845,y+38,14,2); y+=72
def portrait(x,yy,w,hh,cid):
    o=f'<clipPath id="{cid}"><rect x="{x}" y="{yy}" width="{w}" height="{hh}" rx="20"/></clipPath><rect x="{x}" y="{yy}" width="{w}" height="{hh}" rx="20" fill="{BURG}" stroke="{ROSE}"/>'
    if os.path.exists(photo):
        d=base64.b64encode(open(photo,'rb').read()).decode()
        return o+f'<image clip-path="url(#{cid})" x="{x}" y="{yy}" width="{w}" height="{hh}" preserveAspectRatio="xMidYMid slice" href="data:image/png;base64,{d}"/>'
    return o+T('HK',H,w*.34,x+w/2,yy+hh*.62,CREAM)
# hero
b+=bg(0,300)+'<clipPath id="t"><rect class="ty" x="55" y="60" width="520" height="165"/></clipPath><g clip-path="url(#t)">'+T('Hafsa Ather Khan',I,66,60,125,CREAM,'start')+T('BACKEND AI ENGINEERING',H,21,62,170,ROSE,'start',3)+T('Code · Craft · Security',S,19,62,208,CREAM,'start',1)+'</g>'
pts=''
for r,n in [(100,90),(78,60),(56,36)]:
    for i in range(n):
        a=i/n*6.283; pts+=f'<circle class="s" style="animation-delay:{i/n*4:.2f}s" cx="{715+r*math.cos(a):.0f}" cy="{150+r*math.sin(a):.0f}" r="1.8" fill="{ROSE}"/>'
b+='<g class="rot">'+pts+'</g>'+T('HK',H,48,715,168,CREAM)+star(610,60,20); y=312
title('About')
b+=bg(y,370)
b+=f'<g class="sw"><path d="M150 {y}L210 {y+70}L270 {y}" fill="none" stroke="{BURG}" stroke-width="16"/><rect x="115" y="{y+65}" width="190" height="285" rx="18" fill="{WINE}" stroke="{ROSE}"/>'+portrait(150,y+90,120,140,'p')+T('Hafsa Ather Khan',I,23,210,y+266,CREAM)+T('SOFTWARE ENGINEERING',H,11,210,y+292,ROSE,sp=1)+T('SSUET  ·  2024 – 2028',S,12,210,y+314,CREAM)
b+=''.join(f'<rect x="{145+i*5}" y="{y+325}" width="{random.choice([1,2,3])}" height="15" fill="{ROSE}"/>' for i in range(27))+'</g>'
for i,(a,c) in enumerate([('Backend and APIs','Flask, FastAPI, SaaS architecture'),('Generative AI','LLM engineering and agentic systems'),('Cybersecurity','Building my foundations'),('FlyRank AI intern','Back-End AI Engineering, Jul – Nov 2026'),('Community','GDG On Campus lead, IEEE graphics team')]):
    yy=y+70+i*58
    b+=star(365,yy-6,11,i)+T(a,I,27,390,yy,CREAM,'start')+T(c,S,16,390,yy+22,ROSE,'start')
y+=382
title('GitHub Activity')
if days:
    b+=bg(y,250)+T(f'{total} contributions in the last year' if total else 'The last year on GitHub',S,18,40,y+40,CREAM,'start')
    from datetime import date
    first=date.fromisoformat(days[0][0]); off=(first.weekday()+1)%7; P=[]
    for i,(d,l) in enumerate(days):
        c,r=divmod(i+off,7); x=38+c*15.6; yy=y+70+r*19
        b+=f'<rect x="{x:.1f}" y="{yy}" width="11" height="13" rx="3" fill="{ROSE if l else BURG}" opacity="{.35+l*.16 if l else .35}" class="wv" style="animation-delay:{c*.08:.2f}s"/>'
        if l>=2:P.append(f'{x+5:.0f} {yy+6}')
    if len(P)>1: b+=f'<path class="d" d="M{"L".join(P)}" fill="none" stroke="{CREAM}" stroke-opacity=".6" pathLength="100"/>'
    b+=f'<rect class="beam" x="36" y="{y+66}" width="5" height="135" rx="2" fill="{CREAM}" opacity=".45"/>'
    b+=T(f'NEURAL COMMITS  ·  SNAPSHOT {days[-1][0]}',H,12,450,y+228,ROSE,sp=2); y+=262
title('Featured Projects')
for i,(n,d,s) in enumerate([('NeuralMail','AI-powered SaaS email platform','Flask · Gemini · Neon PostgreSQL'),('Bawarchee AI','AI-powered full-stack application','Next.js · Supabase · Gemini'),('OfficeFlow AI','Orchestrator-worker AI workflows','Next.js · Prisma · Neon · Gemini'),('LLM Metering','Usage metering and billing service','FlyRank AI capstone')]):
    x=(i%2)*456; yy=y+(i//2)*142
    b+=f'<rect x="{x}" y="{yy}" width="444" height="130" rx="16" fill="{WINE}" stroke="{BURG}"/>'+T(n,I,30,x+24,yy+44,CREAM,'start')+T(d,S,17,x+24,yy+75,CREAM,'start')+T(s,S,14,x+24,yy+107,ROSE,'start')+star(x+412,yy+30,12,i)
y+=294
title('Tools and Stack')
groups=[('LANGUAGES',['Python','JavaScript','TypeScript','Java','HTML','CSS']),('FRAMEWORKS',['Flask','FastAPI','Next.js','React']),('DATA',['MongoDB','PostgreSQL','MySQL','SQLite','Supabase','Prisma']),('TOOLS',['Git','GitHub','Docker','Postman','VS Code','Linux'])]
b+=bg(y,346); yy=y+38
for g,it in groups:
    b+=T(g,H,13,32,yy,ROSE,'start',3); x=32; yy+=14
    for s in it:
        w=text(s,S,16,0,0,CREAM)[1]+32
        b+=f'<rect x="{x}" y="{yy}" width="{w:.0f}" height="32" rx="16" fill="{WINE}" stroke="{ROSE}" stroke-opacity=".5"/>'+T(s,S,16,x+w/2,yy+22,CREAM); x+=w+10
    yy+=70
y+=358
b+=bg(y,150)+T('Stay curious.',I,48,450,y+78,CREAM)+T('THANKS FOR STOPPING BY',H,13,450,y+115,ROSE,sp=4); y+=150
CSS=CSS.replace('</style>','.sw{transform-origin:210px 384px;animation:w 6s ease-in-out infinite}@keyframes w{25%{transform:rotate(1.2deg)}75%{transform:rotate(-1.2deg)}}.d{stroke-dasharray:100;animation:d 8s linear infinite}@keyframes d{from{stroke-dashoffset:100}60%,to{stroke-dashoffset:0}}@media(prefers-reduced-motion:reduce){.sw,.d{animation:none}}</style>')
CSS=CSS.replace('</style>','.ty{animation:ty 7s steps(28) infinite}@keyframes ty{0%{width:0}35%,92%{width:520px}100%{width:0}}.rot{transform-origin:715px 150px;animation:r 24s linear infinite}@keyframes r{to{transform:rotate(360deg)}}.fl{animation:f 9s ease-in-out infinite}@keyframes f{50%{transform:translate(45px,-18px)}}.wv{animation:v 4s ease-in-out infinite}@keyframes v{50%{opacity:1}}.beam{animation:bm 5s linear infinite}@keyframes bm{to{transform:translateX(825px)}}@media(prefers-reduced-motion:reduce){.ty,.rot,.fl,.wv,.beam,.sw,.d{animation:none}}</style>')
svg('profile',900,y,f'<defs><radialGradient id="g"><stop stop-color="{BURG}" stop-opacity=".55"/><stop offset="1" stop-color="{BURG}" stop-opacity="0"/></radialGradient></defs>'+b,'Hafsa Ather Khan: about, GitHub activity, featured projects and tech stack')
