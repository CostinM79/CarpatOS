import cairosvg, math, random
R,K,G,B,Y,C='#B3202C','#1F1A24','#D9A441','#1F3F8F','#F2C230','#F6EBD8'
M=["......#......",".....###.....","....##o##....","...##ooo##...","..##oo+oo##..",".##oo+++oo##.","##oo++#++oo##"];M=M+M[-2::-1]
S=["#...#","##.##",".###.","##.##","#...#"]
def st(x,y,c,m,col):
    d={}
    for j,r in enumerate(m):
        for i,ch in enumerate(r):
            if ch in col: d.setdefault(col[ch],[]).append(f'M{x+i*c:.2f} {y+j*c:.2f}h{c*.9:.2f}v{c*.9:.2f}h{-c*.9:.2f}z')
    return ''.join(f'<path d="{"".join(v)}" fill="{k}"/>' for k,v in d.items())
def band(x,y,w,c,bg=C,col=None):
    col=col or {'#':R,'o':K,'+':G}; n=max(1,int(w//(14*c))); s=w/n; h=17*c
    o=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{bg}"/>'
    for yy in (y+c*.4,y+h-c*1.3):
        for k in range(int(w/(2*c))): o+=f'<rect x="{x+k*2*c+c*.5:.2f}" y="{yy:.2f}" width="{c*.9:.2f}" height="{c*.9:.2f}" fill="{R if k%2 else K}"/>'
    for k in range(n): o+=st(x+k*s+(s-13*c)/2,y+2*c,c,M,col)
    return o
def svg(w,h,b,d=''): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}"><defs>{d}</defs>{b}</svg>'
def lg(i,*s): return f'<linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1">'+''.join(f'<stop offset="{a}" stop-color="{c}"/>' for a,c in s)+'</linearGradient>'
def P(d,f,x=''): return f'<path d="{d}" fill="{f}" {x}/>'
def T(x,y,s,t,f=C,w='bold',ls=1,a='middle'): return f'<text x="{x}" y="{y}" font-family="DejaVu Serif" font-size="{s}" font-weight="{w}" letter-spacing="{ls}" text-anchor="{a}" fill="{f}">{t}</text>'
def ridge(y,a,p,c,W=1920,H=1080,sharp=False,step=40,seed=1):
    r=random.Random(seed);pts=[]
    for x in range(0,W+step,step):
        v=y+a*math.sin(x/310+p)+a*.5*math.sin(x/130+p*2)
        if sharp: v+=r.uniform(-a*.55,a*.55)
        pts.append(f'{x} {v:.0f}')
    return P(f'M0 {H}L'+' '.join(pts)+f'L{W} {H}z',c)
# ---------- portrete stilizate; centrul fetei (0,0)
SK='#E8B98F'
def bust(p):
    h=p['par'];o=''
    if p.get('plete'): 
        l=p['plete'];o+=P(f'M-56 -30C-78 20 -74 {l-20} -52 {l}C-30 {l+10} 30 {l+10} 52 {l}C74 {l-20} 78 20 56 -30C40 -84 -40 -84 -56 -30z',h)
    o+=P('M-128 232C-126 140 -92 112 -34 98L34 98C92 112 126 140 128 232z',p['haina'])
    o+=P('M-20 48L-22 104C-8 118 8 118 22 104L20 48z','#D29F76')
    o+=p.get('guler','')
    o+=P('M-46 -22C-48 26 -30 66 0 68C30 66 48 26 46 -22C44 -72 -44 -72 -46 -22z',p.get('piele',SK))
    o+=P('M0 -70C46 -72 48 -20 46 -2C44 38 28 66 0 68z','#C98F66','opacity=".22"')
    if p.get('fire'): o+=P(p['fire'],h)
    if p.get('barba'):
        b=p['barba'];o+=P(f'M-47 -4C-50 44 -40 {b-14} 0 {b}C40 {b-14} 50 44 47 -4C40 20 28 30 14 29L-14 29C-28 30 -40 20 -47 -4z',p.get('cbarba',h))
        o+=P('M-11 42C-4 38 4 38 11 42C5 48 -5 48 -11 42z','#9E4B3F')
    else: o+=P('M-12 40C-5 36 -2 38 0 39C2 38 5 36 12 40C5 47 -5 47 -12 40z','#A8483F')
    for s in (-1,1):
        o+=P(f'M{s*9} -12C{s*15} -19 {s*25} -19 {s*31} -11C{s*24} -7 {s*14} -7 {s*9} -12z','#FBF3E6')+f'<circle cx="{s*20}" cy="-12.500" r="4.400" fill="#33221A"/>'
        o+=f'<path d="M{s*7} -25C{s*15} -31 {s*27} -31 {s*35} -22" stroke="{p.get("spr",h)}" stroke-width="{p.get("gs",4.5)}" fill="none" stroke-linecap="round"/>'
    o+='<path d="M-2 -14C-3 4 -9 13 -8 18C-4 22 4 22 8 18" stroke="#A8714B" stroke-width="2.800" fill="none" stroke-linecap="round"/>'
    if p.get('must'):
        m=p['must'];o+=P(f'M0 25C-12 20 -24 26 {-m} {p.get("mj",34)}C-26 38 -10 38 0 32C10 38 26 38 {m} {p.get("mj",34)}C24 26 12 20 0 25z',p.get('cbarba',h))
    return o+p.get('cap','')
def coroana(c=G,t='#8E1B27'):
    o=P('M-50 -44C-46 -84 46 -84 50 -44z',t)+P('M-54 -38L-60 -88L-36 -66L-24 -102L-6 -70L0 -112L6 -70L24 -102L36 -66L60 -88L54 -38C30 -48 -30 -48 -54 -38z',c)
    for x,y in ((-60,-90),(-24,-104),(0,-115),(24,-104),(60,-90)): o+=f'<circle cx="{x}" cy="{y}" r="5" fill="{C}"/>'
    for x,k in ((-34,B),(-12,R),(12,R),(34,B)): o+=f'<circle cx="{x}" cy="{-52-(3 if abs(x)<20 else 0)}" r="5.500" fill="{k}"/>'
    return o
def blana(c): return P('M-60 104C-84 118 -108 138 -118 190L-74 232L-30 232L-10 130L-26 98z',c)+P('M60 104C84 118 108 138 118 190L74 232L30 232L10 130L26 98z',c)
def nasturi(c=G): return ''.join(f'<rect x="-22" y="{y}" width="44" height="6" rx="3" fill="{c}"/><circle cx="0" cy="{y+3}" r="6" fill="{c}"/>' for y in (136,160,184,208))
def ie():
    o=P('M-128 232C-126 140 -92 112 -40 98L0 132L40 98C92 112 126 140 128 232z','#FBF4E6')
    for s in (-1,1): o+=f'<g transform="translate({s*88} 176) rotate({s*-14})">'+st(-26,-30,4,M,{'#':R,'o':K,'+':G})+'</g>'
    return o+''.join(st(x,y,4,S,{'#':R}) for x in (-44,24) for y in (140,168,196))
costum=lambda lap,cr: P('M-30 98L0 150L30 98L22 90L-22 90z','#F7F2EA')+P('M-34 98L-66 122L-40 150L-4 220L0 150z',lap)+P('M34 98L66 122L40 150L4 220L0 150z',lap)+cr
papion=P('M0 112L-20 100L-20 126zM0 112L20 100L20 126z',K); lav=P('M-10 104L10 104L15 170L0 184L-15 170z',K)
V=[('MIRCEA CEL BĂTRÂN','1386–1418',dict(par='#6A5344',plete=78,haina='#23508A',barba=104,must=36,cbarba='#80695A',guler=blana('#C9A06A')+nasturi(),cap=coroana(G,'#1D3E75'))),
('VLAD ȚEPEȘ','1456–1462',dict(par='#2A1B18',plete=132,haina='#8E1B27',must=48,mj=30,gs=6,guler=blana('#5A3A26')+nasturi(),cap=P('M-54 -36C-58 -92 58 -92 54 -36C30 -46 -30 -46 -54 -36z',R)+P('M-56 -34C-54 -52 54 -52 56 -34C30 -46 -30 -46 -56 -34z',G)+''.join(f'<circle cx="{x}" cy="{-45-(1-(x/54)**2)*3:.0f}" r="4" fill="{C}"/>' for x in range(-46,47,10))+P('M0 -88L5 -74L20 -74L8 -65L13 -50L0 -59L-13 -50L-8 -65L-20 -74L-5 -74z',Y)+f'<path d="M0 -84V-112" stroke="{C}" stroke-width="5"/>')),
('ȘTEFAN CEL MARE','1457–1504',dict(par='#A8743A',plete=96,haina='#7B1826',must=34,guler=P('M-60 104C-30 150 30 150 60 104L40 98L-40 98z',G)+nasturi(),cap=coroana())),
('MIHAI VITEAZUL','1593–1601',dict(par='#33231C',haina='#B9872F',barba=98,must=42,gs=5.500,guler=blana('#4A3226')+nasturi(C),cap=P('M-54 -34C-66 -64 -62 -112 -34 -122C-4 -130 40 -128 56 -106C68 -86 60 -56 54 -34C30 -46 -30 -46 -54 -34z','#3A2A23')+P('M30 -100C28 -150 50 -172 84 -178C76 -150 66 -122 40 -96z',C)+f'<circle cx="34" cy="-96" r="10" fill="{G}"/><circle cx="34" cy="-96" r="5" fill="{R}"/>')),
('C-TIN BRÂNCOVEANU','1688–1714',dict(par='#5A4336',plete=70,haina='#9A2A2F',barba=122,must=36,guler=blana('#7A5638')+nasturi(),cap=P('M-50 -46C-46 -112 46 -112 50 -46z',R)+P('M-60 -30C-66 -64 -40 -68 0 -68C40 -68 66 -64 60 -30C30 -44 -30 -44 -60 -30z','#5B3E2B')+f'<circle cx="0" cy="-76" r="8" fill="{G}"/>'))]
fata='M-50 -4C-60 -70 -30 -92 4 -88C46 -88 60 -48 50 -4C46 -26 40 -44 24 -52C2 -46 -26 -46 -38 -40C-46 -30 -48 -18 -50 -4z'
pal=lambda c,b:P('M-50 -42C-46 -104 46 -104 50 -42z',c)+f'<ellipse cx="0" cy="-42" rx="82" ry="13" fill="{c}"/>'+P('M-51 -48C-30 -58 30 -58 51 -48L51 -60C30 -70 -30 -70 -51 -60z',b)
CU=[('MIHAI EMINESCU','1850–1889',dict(par='#1D1614',plete=66,fire='M-50 0C-66 -72 -34 -98 8 -92C54 -92 62 -44 50 0C48 -24 46 -46 14 -58C-6 -40 -34 -46 -42 -34C-48 -24 -48 -12 -50 0z',haina='#22232F',guler=costum('#2E3040',lav))),
('ION CREANGĂ','1837–1889',dict(par='#A98A5C',fire=fata,haina='#4A3A2C',must=30,guler=costum('#5C4937',''),cap=pal('#3B2F26','#8E1B27'))),
('CONSTANTIN BRÂNCUȘI','1876–1957',dict(par='#A9A29A',haina='#E9E2D4',barba=122,cbarba='#D9D4CB',must=38,fire=fata,guler=P('M-34 98L0 140L34 98L22 90L-22 90z','#C9BFAE'),cap=P('M-54 -40C-60 -98 60 -98 54 -40C30 -52 -30 -52 -54 -40z',C)+P('M-54 -40C-30 -52 30 -52 54 -40L54 -50C30 -62 -30 -62 -54 -50z','#CFC4B0'))),
('GEORGE ENESCU','1881–1955',dict(par='#2B211D',fire='M-50 -2C-62 -66 -40 -96 0 -94C40 -98 64 -70 50 -2C49 -24 44 -42 30 -48C6 -56 -20 -52 -36 -42C-46 -32 -47 -18 -50 -2z',haina='#17171F',guler=costum('#24242E',papion)+'<g transform="translate(66 176) rotate(38)">'+P('M0 -40C22 -40 24 -18 14 -8C30 2 30 40 0 40C-30 40 -30 2 -14 -8C-24 -18 -22 -40 0 -40z','#A8562A')+'<rect x="-4" y="-104" width="8" height="84" fill="#2A1A14"/><path d="M-3 -100V26M3 -100V26" stroke="#F6EBD8" stroke-width="1"/><rect x="-8" y="-116" width="16" height="14" rx="5" fill="#2A1A14"/></g>')),
('MARIA TĂNASE','1913–1963',dict(par='#1E1513',plete=88,gs=3.500,fire='M-50 4C-64 -66 -34 -94 0 -92C34 -94 64 -66 50 4C46 -30 28 -52 0 -58C-28 -52 -46 -30 -50 4z',haina='#FBF4E6',guler=ie()+''.join(f'<circle cx="{x}" cy="{108+(1-(x/34)**2)*18:.0f}" r="5" fill="{R if i%2 else G}"/>' for i,x in enumerate(range(-32,33,8)))))]
def galerie(L,sky,rd,sus):
    W,H=1920,1080;b=f'<rect width="{W}" height="{H}" fill="url(#s)"/><circle cx="960" cy="430" r="560" fill="url(#g)"/>'
    for i,(y,a,c,sh) in enumerate(rd): b+=ridge(y,a,i*1.7+.5,c,sharp=sh,seed=i+3)
    b+=sus
    for i,(n,an,p) in enumerate(L):
        cx=200+i*380;w=145;t=330;bt=760
        arc=lambda e:f'M{cx-w-e} {bt+e}V{t}A{w+e} {w+e} 0 0 1 {cx+w+e} {t}V{bt+e}z'
        b+=P(arc(24),'#1A1020','opacity=".35"')+P(arc(16),G)+P(arc(9),'#5B1420')+P(arc(4),G)+P(arc(0),'url(#n)')
        for k in range(24):
            an_=math.pi*k/24;b+=f'<path d="M{cx} {t+45}L{cx+w*math.cos(an_):.0f} {t-w*math.sin(an_):.0f}L{cx+w*math.cos(an_+.06):.0f} {t-w*math.sin(an_+.06):.0f}z" fill="{G}" opacity=".16"/>'
        b+=f'<clipPath id="k{i}"><path d="{arc(0)}"/></clipPath><g clip-path="url(#k{i})"><g transform="translate({cx} {t+124}) scale(1.32)">{bust(p)}</g></g>'
        b+=f'<rect x="{cx-172}" y="{bt-8}" width="344" height="82" rx="4" fill="#5B1420"/><rect x="{cx-167}" y="{bt-3}" width="334" height="72" rx="3" fill="none" stroke="{G}" stroke-width="2"/>'+T(cx,bt+28,21 if len(n)<19 else 19,n)+T(cx,bt+56,18,an,G,'normal',2)
    b+=band(0,44,W,3.800)
    return svg(W,H,b,lg('s',*sky)+lg('n',(0,'#2C4A7E'),(1,'#16223F'))+'<radialGradient id="g"><stop offset="0" stop-color="#FFE3A0" stop-opacity=".8"/><stop offset="1" stop-color="#FFB36B" stop-opacity="0"/></radialGradient>')
# ---------- monumente si peisaj
def cruce(x,y,s=1,c=G): return f'<path d="M{x} {y}v{-34*s}M{x-10*s} {y-23*s}h{20*s}" stroke="{c}" stroke-width="{4*s}" fill="none"/>'
def voronet(x,y,s):
    g=P('M-190 0V-120H150V0z','#3E78B8')+P('M150 0V-120C190 -118 200 -60 200 0z','#34689F')
    for i in range(9): g+=P(f'M{-178+i*36} -62V-96A11 11 0 0 1 {-156+i*36} -96V-62z',[ '#D9A441','#F1DDB4','#B3402C'][i%3])
    for i in range(12): g+=P(f'M{-180+i*27} -14V-38A8 8 0 0 1 {-164+i*27} -38V-14z',['#F1DDB4','#B3402C','#D9A441'][i%3])
    g+=P('M-232 -112L-172 -196H128C176 -190 212 -150 232 -108C160 -118 -160 -122 -232 -112z','#4B3A33')+P('M-172 -196H128L140 -188H-184z','#6B544A')
    g+='<rect x="-34" y="-272" width="68" height="84" fill="#EADFC8"/>'+''.join(P(f'M{a} -206V-246A7 7 0 0 1 {a+14} -246V-206z','#3E78B8') for a in (-26,-7,12))+P('M-56 -262C-30 -280 -8 -320 0 -350C8 -320 30 -280 56 -262z','#4B3A33')+cruce(0,-346)
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'
def lemn(x,y,s):
    g='<rect x="-120" y="-90" width="240" height="90" fill="#7A5233"/>'+''.join(f'<path d="M-120 {-90+k*15}h240" stroke="#5A3A22" stroke-width="2.500"/>' for k in range(1,6))
    g+=P('M-150 -84L-96 -170H96L150 -84z','#4A3224')+P('M-160 -50L-120 -92H120L160 -50z','#5C3F2C')+P('M-14 0V-46A14 14 0 0 1 14 -46V0z','#2E1D13')
    g+='<rect x="-92" y="-290" width="56" height="130" fill="#7A5233"/><rect x="-104" y="-306" width="80" height="34" fill="#5C3F2C"/>'+''.join(P(f'M{-100+k*19} -278V-296A6 6 0 0 1 {-88+k*19} -296V-278z','#E3B66B') for k in range(4))
    for a in (-104,-36): g+=P(f'M{a} -304L{a+6} -350L{a+12} -304z','#4A3224')
    return f'<g transform="translate({x} {y}) scale({s})">'+g+P('M-112 -302L-64 -560L-16 -302z','#4A3224')+cruce(-64,-552)+'</g>'
def arges(x,y,s):
    g='<rect x="-170" y="-150" width="340" height="150" fill="#EFE3CB"/><rect x="-170" y="-84" width="340" height="9" fill="#C99A45"/><rect x="-178" y="-158" width="356" height="13" fill="#C99A45"/>'
    for i in range(10): g+=f'<circle cx="{-151+i*33.500}" cy="-117" r="11" fill="none" stroke="#C99A45" stroke-width="4"/><rect x="{-162+i*33.500}" y="-64" width="22" height="52" fill="none" stroke="#C99A45" stroke-width="3"/>'
    g+=P('M-20 0V-52A20 20 0 0 1 20 -52V0z','#4B2B22')
    def turn(cx,w,b,h,rot=False):
        o=f'<rect x="{cx-w/2}" y="{b-h}" width="{w}" height="{h}" fill="#F6EDDA"/>'
        for k in range(3):
            xx=cx-w/2+w*(k+.5)/3;d=w*.09 if rot else 0
            o+=f'<path d="M{xx-d} {b-8}L{xx+d} {b-h+12}" stroke="#6E4A33" stroke-width="{w*.11}"/>'
        o+=f'<rect x="{cx-w/2-5}" y="{b-h-7}" width="{w+10}" height="9" fill="#C99A45"/>'+P(f'M{cx-w/2-2} {b-h-6}C{cx-w/2-4} {b-h-w*.55} {cx-w*.15} {b-h-w*.75} {cx} {b-h-w}C{cx+w*.15} {b-h-w*.75} {cx+w/2+4} {b-h-w*.55} {cx+w/2+2} {b-h-6}z','#8C97A5')
        return o+cruce(cx,b-h-w+4,.8)
    g+=turn(62,86,-156,120)+turn(-52,72,-156,104)+turn(-138,46,-156,84,1)+turn(142,46,-156,84,1)
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'
def brad(x,y,s,c): return ''.join(P(f'M{x-(16+k*9)*s} {y-(74-k*24)*s}L{x} {y-(122-k*24)*s}L{x+(16+k*9)*s} {y-(74-k*24)*s}z',c) for k in range(3))+f'<rect x="{x-3*s}" y="{y-28*s}" width="{6*s}" height="{28*s}" fill="#3B2A20"/>'
def peisaj():
    W,H=1920,1080;b=f'<rect width="{W}" height="{H}" fill="url(#s)"/><circle cx="1210" cy="330" r="430" fill="url(#g)"/><circle cx="1210" cy="330" r="62" fill="#FFF4D6"/>'
    pk=[(0,520),(120,400),(210,450),(360,250),(470,370),(560,310),(700,460),(840,330),(960,430),(1090,360),(1230,480),(1380,280),(1500,390),(1620,300),(1760,430),(1920,350)]
    b+=P('M0 1080L'+' '.join(f'{x} {y}' for x,y in pk)+'L1920 1080z','#6E7FB4')
    for i in range(1,15):
        x,y=pk[i]
        if y<pk[i-1][1] and y<pk[i+1][1]:
            l,r=pk[i-1],pk[i+1];f=.4;a=(x+(l[0]-x)*f,y+(l[1]-y)*f);c=(x+(r[0]-x)*f,y+(r[1]-y)*f);w=c[0]-a[0]
            b+=P(f'M{a[0]:.0f} {a[1]:.0f}L{x} {y}L{c[0]:.0f} {c[1]:.0f}L{a[0]+w*.72:.0f} {max(a[1],c[1])-14:.0f}L{a[0]+w*.52:.0f} {max(a[1],c[1])+18:.0f}L{a[0]+w*.3:.0f} {max(a[1],c[1])-12:.0f}z','#F7F3FA')
    b+=ridge(560,46,1,'#4C6AA0',sharp=True,seed=5)+ridge(640,40,2.4,'#357F86')
    b+='<path d="M1120 790C1240 760 1330 750 1290 722C1250 700 1130 712 1150 684C1170 662 1270 672 1262 648C1254 630 1190 634 1196 614" stroke="#EAD9B0" stroke-width="9" fill="none" stroke-linecap="round"/>'
    r=random.Random(4)
    for _ in range(46):
        x=r.randint(0,1920);b+=brad(x,r.randint(668,730),r.uniform(.45,.75),r.choice(['#1F5F5C','#24706A','#1A5250']))
    b+=ridge(800,20,.6,'#4E9A57')
    b+=voronet(380,850,1.050)+lemn(1010,846,.82)+arges(1545,850,1.080)
    b+=ridge(872,12,2.200,'#357A45')
    for x,s in ((40,1.2),(95,.95),(668,1.1),(730,.9),(1215,1.1),(1270,.9),(1840,1.2),(1890,1)): b+=brad(x,892,s,'#1C5A43')
    for _ in range(320):
        x,y=r.randint(0,1920),r.randint(905,1075);b+=f'<circle cx="{x}" cy="{y}" r="{(y-840)/45:.1f}" fill="{r.choice([R,Y,"#FFF4E0","#3E6FD0"])}"/>'
    return svg(W,H,b+band(0,44,W,3.800),lg('s',(0,'#27448F'),(.35,'#8E7CC3'),(.55,'#F3A683'),(.75,'#FCE0A8'))+'<radialGradient id="g"><stop offset="0" stop-color="#FFF1C4" stop-opacity=".95"/><stop offset="1" stop-color="#FFC77A" stop-opacity="0"/></radialGradient>')

def sigla(x,y,s): return f'<g transform="translate({x} {y}) scale({s})"><circle r="60" fill="#14295F"/><circle r="58" fill="none" stroke="{G}" stroke-width="4"/><circle cx="16" cy="-14" r="14" fill="{Y}"/>'+P('M-52 22L-20 -22L-4 2L12 -10L52 22C40 48 20 55 0 55C-20 55 -42 46 -52 22z','#E9EEF8')+P('M-53 18C-30 6 -10 26 10 18C30 10 44 14 54 14C48 42 26 55 0 55C-26 55 -47 41 -53 18z',R)+st(-26,24,4,["#...#...#...#","##.###.###.##",".###.###.###.","##.###.###.##","#...#...#...#"],{'#':C})+'</g>'
def cetate(): return P('M620 640V560h20v-16h16v16h16v-16h16v16h60v-50h14v-14h12v14h12v-14h12v14h14v50h200v-60h14v-14h12v14h12v-14h12v14h14v60h60v-16h16v16h16v-16h16v16h20v80z','#6C4A63')
