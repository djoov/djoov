"""Builds the animated SVGs of the profile README.

Needs: pip install fonttools brotli, and a Mona Sans variable font (.woff2, SIL OFL).
Usage: python scripts/build-assets.py MonaSans.woff2 assets
"""
import sys,os,io,base64,re
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from fontTools.ttLib import TTFont
from fontTools import subset
FONT,OUT=sys.argv[1],sys.argv[2];os.makedirs(OUT,exist_ok=True)
_t=TTFont(FONT);_t.flavor=None;_b=io.BytesIO();_t.save(_b);RAW=_b.getvalue()

def font_css(chars):
    f=TTFont(io.BytesIO(RAW),recalcTimestamp=False);o=subset.Options();o.layout_features=['kern','tnum','ccmp','mark'];o.notdef_outline=False
    s=subset.Subsetter(o);s.populate(text=chars);s.subset(f);f.flavor='woff';b=io.BytesIO();f.save(b)
    return "@font-face{font-family:M;font-display:swap;font-weight:200 900;src:url(data:font/woff;base64,%s)}"%base64.b64encode(b.getvalue()).decode()

LIGHT=dict(base='#f4f5f8',tint='#ffffff',txt='#0b1030',txt2='#4a4e66',line='#dcdee5',chip='#e9ebf1',accent='#2347e6',on='#ffffff',ok='#157347',bad='#b3261e')
DARK=dict(base='#0b0d17',tint='#141826',txt='#ffffff',txt2='#c3c6d0',line='#2b3040',chip='#23283a',accent='#9fb4ff',on='#0b1030',ok='#5fd39a',bad='#ff9b93')
NAVY=dict(base='#0b1030',tint='#1a2048',txt='#ffffff',txt2='#c9cee6',line='#2f3766',chip='#1a2048',accent='#b9c8ff',on='#0b1030',ok='#5fe0a0',bad='#ff9b93')

def svg(name,w,h,body,css,title,p,panel=True):
    chars=''.join(re.findall(r'>([^<]+)<',body))
    for a,b in(('&amp;','&'),('&#39;',"'")): chars=chars.replace(a,b)
    head=font_css(chars)+"text{font-family:M,'Segoe UI',system-ui,sans-serif}"+css+"@media(prefers-reduced-motion:reduce){*{animation:none!important}}"
    bg=f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="8" fill="{p["base"]}" stroke="{p["line"]}"/>' if panel else ''
    s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{title}"><title>{title}</title><style>{head}</style>{bg}{body}</svg>'
    open(os.path.join(OUT,name+'.svg'),'w',encoding='utf-8',newline='\n').write(s);print(name,len(s)//1024,'KB')

def T(x,y,s,size,fill,wt=500,anchor='start',extra=''):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{wt}" fill="{fill}" text-anchor="{anchor}" {extra}>{s}</text>'
pc=lambda t,D:f'{max(0,min(100,100*t/D)):.2f}%'

# ---------- ChaCha20, RFC 8439 section 2.3.2 test vector ----------
M32=0xffffffff
rot=lambda v,n:((v<<n)&M32)|(v>>(32-n))
def chacha():
    key=bytes(range(32));nonce=bytes.fromhex('000000090000004a00000000')
    le=lambda b:[int.from_bytes(b[i:i+4],'little') for i in range(0,len(b),4)]
    init=le(b'expand 32-byte k')+le(key)+[1]+le(nonce)
    st=init[:];log=[]
    QR=[(0,4,8,12),(1,5,9,13),(2,6,10,14),(3,7,11,15),(0,5,10,15),(1,6,11,12),(2,7,8,13),(3,4,9,14)]
    for r in range(10):
        for q,(a,b,c,d) in enumerate(QR):
            for n,(x,y,z,k) in enumerate(((a,b,d,16),(c,d,b,12),(a,b,d,8),(c,d,b,7))):
                st[x]=(st[x]+st[y])&M32;st[z]=rot(st[z]^st[x],k)
                if r==0: log.append((q,n,{x:st[x],z:st[z]}))
    out=[(i+j)&M32 for i,j in zip(init,st)]
    assert out[0]==0xe4e7f110 and out[15]==0x4e3c50a2,'does not match RFC 8439'
    return init,log,QR

def hero(name,mobile):
    p=NAVY;init,log,QR=chacha()
    LEAD,STEP,HOLD=1.2,1.3,2.3;D=LEAD+8*STEP+HOLD
    if mobile: W,H,gx,gy,cw,ch,gap,fs,adv=400,538,24,268,84,46,5.33,13,8.7
    else: W,H,gx,gy,cw,ch,gap,fs,adv=880,344,476,44,87,47,5.33,13.5,9
    css='';b=''
    if mobile:
        b+=T(24,74,'Nur Akhmad',50,p['txt'],800,extra='letter-spacing="-1.6"')+T(24,126,'Van Jouvi',50,p['txt'],800,extra='letter-spacing="-1.6"')
        b+=T(24,168,'Curious about how systems work,',18,p['txt'],500)+T(24,192,'and what makes them secure.',18,p['txt'],500);sx,sy=24,232
    else:
        b+=T(40,104,'Nur Akhmad',64,p['txt'],800,extra='letter-spacing="-2.2"')+T(40,168,'Van Jouvi',64,p['txt'],800,extra='letter-spacing="-2.2"')
        b+=T(40,216,'Curious about how systems work,',20,p['txt'],500)+T(40,243,'and what makes them secure.',20,p['txt'],500);sx,sy=40,300
    css+='@keyframes pulse{0%{transform:scale(1);opacity:.55}70%,100%{transform:scale(2.6);opacity:0}}.pu{animation:pulse 2.4s ease-out infinite;transform-box:fill-box;transform-origin:center}'
    b+=f'<circle class="pu" cx="{sx+5}" cy="{sy-5}" r="5" fill="{p["ok"]}"/><circle cx="{sx+5}" cy="{sy-5}" r="5" fill="{p["ok"]}"/>'+T(sx+20,sy,'Open to IT internships',15,p['txt'],600)
    states={i:[(0,init[i])] for i in range(16)}
    for q,n,ch_ in log:
        t=LEAD+q*STEP+.12+n*.27
        for i,v in ch_.items(): states[i].append((t,v))
    e=.02
    for i in range(16):
        x=gx+(i%4)*(cw+gap);y=gy+(i//4)*(ch+gap)
        b+=f'<rect x="{x:.1f}" y="{y:.1f}" width="{cw}" height="{ch}" rx="4" fill="{p["chip"]}"/>'
        win=[(LEAD+q*STEP,LEAD+(q+1)*STEP) for q in range(8) if i in QR[q]]
        kf='0%{opacity:0}'
        for s,f in win: kf+=f'{pc(s-.12,D)}{{opacity:0}}{pc(s,D)}{{opacity:1}}{pc(f-.08,D)}{{opacity:1}}{pc(f+.04,D)}{{opacity:0}}'
        css+=f'@keyframes a{i}{{{kf}100%{{opacity:0}}}}.a{i}{{opacity:0;animation:a{i} {D:.1f}s linear infinite}}'
        b+=f'<rect class="a{i}" x="{x:.1f}" y="{y:.1f}" width="{cw}" height="{ch}" rx="4" fill="{p["accent"]}"/>'
        xs=' '.join(f'{x+cw/2+(k-3.5)*adv:.1f}' for k in range(8));ty=y+ch/2+fs*.36
        for k,(t,v) in enumerate(states[i]):
            end=states[i][k+1][0] if k+1<len(states[i]) else D-.5
            cls=f't{i}_{k}'
            if k==0: kf=f'0%,{pc(end-e,D)}{{opacity:1}}{pc(end,D)},{pc(D-.45,D)}{{opacity:0}}100%{{opacity:1}}'
            else:
                fade=.45 if k==len(states[i])-1 else e
                kf=f'0%,{pc(t-e,D)}{{opacity:0}}{pc(t,D)},{pc(end-(e if fade==e else 0),D)}{{opacity:1}}{pc(end+(0 if fade==e else fade),D)},100%{{opacity:0}}'
            css+=f'@keyframes {cls}{{{kf}}}.{cls}{{opacity:{1 if k==0 else 0};animation:{cls} {D:.1f}s linear infinite}}'
            b+=f'<text class="{cls}" x="{xs}" y="{ty:.1f}" font-size="{fs}" font-weight="600" text-anchor="middle" fill="{p["txt"]}">{v:08x}</text>'
        # dark copy of the digits while the cell is lit
        kc=f'0%{{fill:{p["txt"]}}}'
        for s,f in win: kc+=f'{pc(s-.07,D)}{{fill:{p["txt"]}}}{pc(s-.06,D)}{{fill:{p["on"]}}}{pc(f-.03,D)}{{fill:{p["on"]}}}{pc(f-.02,D)}{{fill:{p["txt"]}}}'
        css+=f'@keyframes c{i}{{{kc}100%{{fill:{p["txt"]}}}}}'
        for k in range(len(states[i])): css=css.replace(f'animation:t{i}_{k} {D:.1f}s linear infinite',f'animation:t{i}_{k} {D:.1f}s linear infinite,c{i} {D:.1f}s linear infinite')
    cy=gy+4*ch+3*gap+26
    b+=T(gx,f'{cy:.0f}','ChaCha20 scrambling its key',14,p['txt'],600)
    b+=T(gx,f'{cy+20:.0f}','First 2 of 20 rounds, real values from RFC 8439',13,p['txt2'],500)
    svg(name,W,H,b,css,'Nur Akhmad Van Jouvi. Curious about how systems work, and what makes them secure. Open to IT internships.',p)

# ---------- encrypted traffic ----------
def wire(name,p,mobile):
    D=12.0
    if mobile: W,H=400,330;bw,bh,by=100,62,32;xs=[20,150,280];fs=14;r=0
    else: W,H=880,268;bw,bh,by=180,76,36;xs=[40,350,660];fs=17;r=0
    cy=by+bh/2;b='';css=''
    c=[x+bw/2 for x in xs]
    b+=f'<path d="M{xs[0]+bw} {cy}H{xs[1]}M{xs[1]+bw} {cy}H{xs[2]}" stroke="{p["line"]}" stroke-width="2"/>'
    def mv(cls,x0,x1,t0,t1,fill,label,fg):
        w,h=(26,18) if mobile else (62,24)
        nonlocal b,css
        k=f'0%,{pc(t0-.01,D)}{{transform:translateX({x0}px);opacity:0}}{pc(t0+.05,D)}{{transform:translateX({x0}px);opacity:1}}{pc(t1-.05,D)}{{transform:translateX({x1}px);opacity:1}}{pc(t1,D)},100%{{transform:translateX({x1}px);opacity:0}}'
        css+=f'@keyframes {cls}{{{k}}}.{cls}{{opacity:0;animation:{cls} {D}s cubic-bezier(.4,0,.3,1) infinite}}'
        s=f'<rect x="{-w/2}" y="{cy-h/2}" width="{w}" height="{h}" rx="4" fill="{fill}"/>'
        if label: s+=T(0,cy+(4 if mobile else 5),label,11 if mobile else 13,fg,700,'middle')
        b+=f'<g class="{cls}">{s}</g>'
    ok,bad=p['ok'],p['bad'];on=p['on']
    e0,e1=xs[0]+bw/2,xs[1]+bw/2;m=xs[2]+bw/2
    L='···' if mobile else 'cipher'
    mv('p1',e0,e1,.3,1.3,p['accent'],L,on);mv('p2',e1,m,1.5,2.4,p['txt'],'text' if not mobile else 'txt',p['base']);mv('p3',m,e0,2.6,3.8,ok,'200',on)
    mv('p4',e0,e1,4.3,5.3,p['accent'],L,on);mv('p5',e1,e0,5.7,6.8,bad,'403',on)
    mv('p6',e0,e1,8.3,9.3,p['accent'],L,on);mv('p7',e1,e0,9.7,10.8,bad,'400',on)
    for x,a,s in zip(xs,('Client','Gateway','Ollama'),('encrypts','decrypts','local model')):
        b+=f'<rect x="{x}" y="{by}" width="{bw}" height="{bh}" rx="8" fill="{p["tint"]}" stroke="{p["line"]}"/>'
        b+=T(x+bw/2,cy-(3 if mobile else 3),a,fs,p['txt'],700,'middle')+T(x+bw/2,cy+(15 if mobile else 19),s,11.5 if mobile else 14,p['txt2'],500,'middle')
    # gateway verdict outline
    kf='0%{stroke-opacity:0}'
    for i,(t,col) in enumerate(((1.25,ok),(5.25,bad),(9.25,bad))):
        k=f'0%,{pc(t,D)}{{opacity:0}}{pc(t+.1,D)},{pc(t+.6,D)}{{opacity:1}}{pc(t+1.1,D)},100%{{opacity:0}}'
        css+=f'@keyframes g{i}{{{k}}}.g{i}{{opacity:0;animation:g{i} {D}s linear infinite}}'
        b+=f'<rect class="g{i}" x="{xs[1]}" y="{by}" width="{bw}" height="{bh}" rx="8" fill="none" stroke="{col}" stroke-width="2.5"/>'
    rows=[('Right key','decrypted, then forwarded','200',ok),('Gateway has no key','the model is never called','403',bad),('Payload was altered','decryption fails','400',bad)]
    for i,(a,s,code,col) in enumerate(rows):
        if mobile: x,y,w,h=20,122+i*64,360,56
        else: w=256;x,y,h=40+i*(w+16),152,80
        b+=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{p["tint"]}" stroke="{p["line"]}"/>'
        t=i*4
        k=(f'0%,{pc(3.8,D)}{{opacity:1}}{pc(4.1,D)},{pc(D-.2,D)}{{opacity:0}}100%{{opacity:1}}' if i==0 else f'0%,{pc(t,D)}{{opacity:0}}{pc(t+.3,D)},{pc(t+3.7,D)}{{opacity:1}}{pc(t+4,D)},100%{{opacity:0}}')
        css+=f'@keyframes r{i}{{{k}}}.r{i}{{opacity:0;animation:r{i} {D}s linear infinite}}'
        b+=f'<rect class="r{i}" x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="none" stroke="{p["accent"]}" stroke-width="2"/>'
        ty=y+(24 if mobile else 34)
        b+=T(x+16,ty,a,15 if mobile else 16,p['txt'],700)+T(x+16,ty+(19 if mobile else 23),s,13 if mobile else 14,p['txt2'],500)+T(x+w-16,ty,code,15 if mobile else 16,col,800,'end')
    svg(name,W,H,b,css,'A client sends encrypted requests through a gateway to a local model. Right key: 200. Gateway without the key: 403. Altered payload: 400.',p)

# ---------- keys leave the server ----------
KEY='M0 -7a7 7 0 1 0 6.7 9H12v4h4V2h4v-4H6.7A7 7 0 0 0 0 -7Zm0 4.6a2.4 2.4 0 1 1 0 4.8a2.4 2.4 0 0 1 0-4.8Z'
def keys(name,p,mobile):
    D=9.0;b='';css=''
    if mobile:
        W,H=400,344;sx,sy,sw,sh=20,48,360,84
        slots=[(sx+52+i*80,sy+42) for i in range(4)];ww,wh=84,88;wal=[(20+i*92,206) for i in range(4)]
        b+=T(20,34,'Today: one server holds every key',15,p['txt'],700)+T(20,190,'My design: each user holds their own',15,p['txt'],700)
        dst=[(x+ww/2-8,y+34) for x,y in wal];note=(20,322)
    else:
        W,H=880,236;sx,sy,sw,sh=40,64,280,108
        slots=[(sx+44+i*62,sy+54) for i in range(4)];ww,wh=99,108;wal=[(408+i*111,64) for i in range(4)]
        b+=T(40,44,'Today: one server holds every key',17,p['txt'],700)+T(408,44,'My design: each user holds their own',17,p['txt'],700)
        dst=[(x+ww/2-8,y+42) for x,y in wal];note=(40,206)
    b+=f'<rect x="{sx}" y="{sy}" width="{sw}" height="{sh}" rx="8" fill="{p["tint"]}" stroke="{p["line"]}"/>'
    k=f'0%,{pc(1.2,D)}{{opacity:1}}{pc(3.4,D)},{pc(D-1.2,D)}{{opacity:0}}{pc(D-.5,D)},100%{{opacity:1}}'
    css+=f'@keyframes sv{{{k}}}.sv{{animation:sv {D}s linear infinite}}'
    b+=f'<rect class="sv" x="{sx}" y="{sy}" width="{sw}" height="{sh}" rx="8" fill="none" stroke="{p["bad"]}" stroke-width="2.5"/>'
    for i,(x,y) in enumerate(wal):
        b+=f'<rect x="{x}" y="{y}" width="{ww}" height="{wh}" rx="8" fill="{p["tint"]}" stroke="{p["line"]}"/>'+T(x+ww/2,y+wh-18,f'User {i+1}',13 if mobile else 14,p['txt2'],600,'middle')
        t=1.4+i*.35
        k=f'0%,{pc(t+.8,D)}{{opacity:0}}{pc(t+1.05,D)},{pc(D-1.2,D)}{{opacity:1}}{pc(D-.8,D)},100%{{opacity:0}}'
        css+=f'@keyframes w{i}{{{k}}}.w{i}{{opacity:0;animation:w{i} {D}s linear infinite}}'
        b+=f'<rect class="w{i}" x="{x}" y="{y}" width="{ww}" height="{wh}" rx="8" fill="none" stroke="{p["ok"]}" stroke-width="2.5"/>'
    for i,((x0,y0),(x1,y1)) in enumerate(zip(slots,dst)):
        x0-=8;s=1.15
        b+=f'<path d="{KEY}" transform="translate({x0} {y0}) scale({s})" fill="{p["line"]}"/><path d="{KEY}" transform="translate({x1} {y1}) scale({s})" fill="{p["line"]}"/>'
    for i,((x0,y0),(x1,y1)) in enumerate(zip(slots,dst)):
        x0-=8;t=1.4+i*.35
        k=f'0%,{pc(t,D)}{{transform:translate({x0}px,{y0}px) scale(1.15)}}{pc(t+1,D)},{pc(D-1.2,D)}{{transform:translate({x1}px,{y1}px) scale(1.15)}}{pc(D-.4,D)},100%{{transform:translate({x0}px,{y0}px) scale(1.15)}}'
        css+=f'@keyframes k{i}{{{k}}}.k{i}{{transform:translate({x0}px,{y0}px) scale(1.15);animation:k{i} {D}s cubic-bezier(.5,0,.2,1) infinite}}'
        b+=f'<path class="k{i}" d="{KEY}" fill="{p["accent"]}"/>'
    b+=T(note[0],note[1],'Design in progress, not built yet',13 if mobile else 14,p['txt2'],500)
    svg(name,W,H,b,css,'Today one server holds every private key. The thesis designs a version where each user holds their own key. Design in progress.',p)

def button(name,p,label,w,primary):
    f,t=(p['txt'],p['base']) if primary else (p['tint'],p['txt'])
    b=f'<rect x=".5" y=".5" width="{w-1}" height="39" rx="19.5" fill="{f}" stroke="{f if primary else p["line"]}"/>'+T(w/2,25.5,label,16,t,650,'middle')
    svg(name,w,40,b,'',label,p,False)

hero('hero',False);hero('hero-mobile',True)
for th,p in(('light',LIGHT),('dark',DARK)):
    for fn,n in((wire,'traffic'),(keys,'keys')):
        fn(f'{n}-{th}',p,False);fn(f'{n}-mobile-{th}',p,True)
    for n,l,w,pr in(('portfolio','Portfolio',92,True),('cv','View CV',82,False),('linkedin','LinkedIn',84,False),('email','Email',62,False)): button(f'btn-{n}-{th}',p,l,w,pr)
