"""Fundalurile regiunilor: scena(regiune, faza, iarna) -> SVG 1920x1080."""
import sys, os, re, random, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'arta'))
from desene import *
W, H = 1920, 1080
CER = {'rasarit': [(0,'#27448F'),(.35,'#8E7CC3'),(.55,'#F3A683'),(.75,'#FCE0A8')], 'amiaza': [(0,'#2F7FD6'),(.35,'#6FB2EC'),(.6,'#BFE0F7'),(.8,'#EAF6FD')],
       'apus': [(0,'#3A2A66'),(.3,'#A6446B'),(.5,'#F0703F'),(.72,'#FFC46B')], 'noapte': [(0,'#060B24'),(.4,'#101C4A'),(.7,'#24366F'),(.9,'#3A4C86')]}
CER_IARNA = [(0,'#7C97C4'),(.4,'#B3C6E2'),(.7,'#DCE6F2'),(.9,'#EEF3F9')]
PK = [(0,520),(120,400),(210,450),(360,250),(470,370),(560,310),(700,460),(840,330),(960,430),(1090,360),(1230,480),(1380,280),(1500,390),(1620,300),(1760,430),(1920,350)]

def cula(x,y,s):
    g='<rect x="-95" y="-200" width="190" height="200" fill="#F4EBD7"/><rect x="-105" y="-10" width="210" height="10" fill="#B9A98B"/>'
    g+=''.join(P(f'M{-92+i*38} -128V-168A16 16 0 0 1 {-60+i*38} -168V-128z','#6B4A35') for i in range(5))+'<rect x="-95" y="-128" width="190" height="8" fill="#8A5A34"/>'
    g+=''.join(f'<rect x="{a}" y="-90" width="16" height="26" fill="#5A4033"/>' for a in(-66,50))+P('M-20 0V-44A20 20 0 0 1 20 -44V0z','#6B4A35')+P('M-122 -196L-60 -262H60L122 -196z','#8A4B33')+P('M-60 -262H60L54 -270H-54z','#6E3A28')
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'
def histria(x,y,s):
    g=''.join(f'<rect x="{a-13}" y="{-h}" width="26" height="{h}" fill="#F2E7CF"/><path d="M{a-5} {-h+8}V-6M{a+5} {-h+8}V-6" stroke="#D3C19B" stroke-width="3"/><rect x="{a-20}" y="{-h-12}" width="40" height="13" fill="#E3D2A8"/><rect x="{a-20}" y="-8" width="40" height="8" fill="#D3C19B"/>' for a,h in((-130,190),(-70,190),(-10,190),(50,120),(110,150)))
    g+='<rect x="-158" y="-222" width="176" height="22" fill="#EBDCB6"/>'+P('M-158 -222L-70 -268L18 -222z','#F2E7CF')+'<rect x="-180" y="0" width="330" height="12" fill="#CDB98C"/>'
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'
def moara(x,y,s):
    g='<rect x="-110" y="-110" width="170" height="110" fill="#8A5E3B"/>'+''.join(f'<path d="M-110 {-110+k*18}h170" stroke="#5E3D25" stroke-width="3"/>' for k in range(1,6))+P('M-138 -104L-90 -186H40L88 -104z','#5A4132')+'<rect x="-60" y="-62" width="36" height="62" fill="#3B2618"/><rect x="0" y="-76" width="30" height="28" fill="#F3CF7D"/>'
    g+='<circle cx="104" cy="-44" r="60" fill="none" stroke="#6B4428" stroke-width="12"/>'+''.join(f'<path d="M104 -44L{104+66*math.cos(t*math.pi/5):.1f} {-44+66*math.sin(t*math.pi/5):.1f}" stroke="#7D5233" stroke-width="7"/>' for t in range(10))+'<circle cx="104" cy="-44" r="11" fill="#3B2618"/>'
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'
def biertan(x,y,s):
    g='<rect x="-170" y="-60" width="340" height="60" fill="#C9B48F"/>'+''.join(f'<rect x="{-170+i*34}" y="-74" width="20" height="16" fill="#C9B48F"/>' for i in range(10))
    g+='<rect x="-90" y="-150" width="160" height="110" fill="#EFE2C6"/>'+P('M-104 -146L-70 -224H50L84 -146z','#A5452F')+''.join(P(f'M{a} -70V-112L{a+9} -128L{a+18} -112V-70z','#5B4A3E') for a in(-70,-30,10,45))
    g+='<rect x="78" y="-230" width="62" height="230" fill="#E4D3B0"/>'+P('M66 -226L109 -350L152 -226z','#8E3A28')+'<circle cx="109" cy="-190" r="15" fill="#FFF7E2" stroke="#5B4A3E" stroke-width="4"/><path d="M109 -190v-10M109 -190h7" stroke="#5B4A3E" stroke-width="3"/><rect x="-168" y="-170" width="48" height="170" fill="#D9C6A0"/>'+P('M-178 -166L-144 -238L-110 -166z','#A5452F')
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'
MOT={'romania':M,'maramures':["#.#...#.#",".#.#.#.#.","#.#.o.#.#",".#.ooo.#.","#.oo+oo.#",".#.ooo.#.","#.#.o.#.#",".#.#.#.#.","#.#...#.#"],
 'bucovina':["....#....","...#o#...","..#o+o#..",".#o+#+o#.","#o+###+o#",".#o+#+o#.","..#o+o#..","...#o#...","....#...."],
 'ardeal':["##.....##","###...###",".###.###.","..##o##..","...o+o...","..##o##..",".###.###.","###...###","##.....##"],
 'oltenia':["..#...#..",".#+#.#+#.","#+++#+++#",".#++o++#.","..#ooo#..",".#++o++#.","#+++#+++#",".#+#.#+#.","..#...#.."],
 'dobrogea':["#.......#",".#..#..#.","..#o#o#..","...o+o...",".##+#+##.","...o+o...","..#o#o#..",".#..#..#.","#.......#"],
 'banat':["o...#...o",".o.#+#.o.","..#+++#..",".#++o++#.","#++ooo++#",".#++o++#.","..#+++#..",".o.#+#.o.","o...#...o"]}
# nume, cusătura (#,o,+), accentul temei, fundalul barei
REG={'romania':('România',('#B3202C','#1F1A24','#D9A441'),'#B3202C','#101A3C'),'maramures':('Maramureș',('#C8102E','#141414','#2E6B3E'),'#B80F2A','#1B1719'),
 'bucovina':('Bucovina',('#7A1F2B','#1E1E1E','#D8A034'),'#2F6DAE','#3A1220'),'ardeal':('Ardeal',('#12151C','#8C1C24','#C9A24A'),'#8C1C24','#1A1F29'),
 'oltenia':('Oltenia',('#A3122A','#1F3F7A','#F0B52A'),'#C4501A','#1B2C55'),'dobrogea':('Dobrogea',('#C4552D','#1F6F78','#EBC46A'),'#1F6F78','#12363D'),
 'banat':('Banat',('#8E2466','#2B2A5E','#E7B93E'),'#8E2466','#26244F')}
CARD={'romania':'#357A45','maramures':'#2E6B3E','bucovina':'#3B7A55','ardeal':'#4C7A3F','oltenia':'#7E8F2F','dobrogea':'#C9B06A','banat':'#3E8E6A'}

def monumente(r):
    """(desen, ferestre luminate noaptea [(x,y,lățime,înălțime)])"""
    if r=='romania': return voronet(380,850,1.05)+lemn(1010,846,.82)+arges(1545,850,1.08),[(1010,846,22,46),(1545,850,42,76)]+[(380+(-167+k*36)*1.05,785,23,36) for k in range(9)]
    if r=='maramures': return lemn(500,856,.62)+lemn(1060,866,1.2)+lemn(1590,852,.5),[(1060,866,32,68),(500,856,17,35),(1590,852,14,28)]
    if r=='bucovina': return voronet(980,866,1.75),[(980+(-167+k*36)*1.75,866-62*1.75,38,60) for k in range(9)]
    if r=='ardeal': return biertan(980,866,1.7)+biertan(330,842,.5),[(980+(a+9)*1.7,866-70*1.7,30,72) for a in (-70,-30,10,45)]
    if r=='oltenia': return cula(1010,866,1.8)+cula(420,848,.7),[(1010,866,72,115)]+[(1010+(-76+i*38)*1.8,866-128*1.8,56,90) for i in range(5)]
    if r=='dobrogea': return histria(1010,872,1.75),[]
    return moara(960,872,1.9)+moara(400,850,.7),[(960+15*1.9,872-48*1.9,57,53)]

ACOP={'#4A3224':'#EDF2F8','#5C3F2C':'#CBD8E6','#4B3A33':'#EDF2F8','#6B544A':'#FFFFFF','#8A4B33':'#EDF2F8','#6E3A28':'#FFFFFF','#A5452F':'#EDF2F8','#8E3A28':'#F6F9FC','#5A4132':'#EDF2F8','#8C97A5':'#E6EDF5'}
def scena(reg, faza, iarna=False):
    rnd=random.Random(4); r2=random.Random(9)
    cer=CER_IARNA if iarna and faza=='amiaza' else CER[faza]
    b=f'<rect width="{W}" height="{H}" fill="url(#s)"/>'
    if faza=='rasarit': b+='<circle cx="1210" cy="330" r="430" fill="url(#g)"/><circle cx="1210" cy="330" r="62" fill="#FFF4D6"/>'
    if faza=='apus': b+='<circle cx="840" cy="430" r="520" fill="url(#g)"/><circle cx="840" cy="430" r="84" fill="#FFE3A1"/>'
    if faza=='noapte': b+=''.join(f'<circle cx="{r2.randint(0,W)}" cy="{r2.randint(20,560)}" r="{r2.choice([1.3,1.6,2.2,3])}" fill="#FFF8DF" opacity="{r2.uniform(.5,1):.2f}"/>' for _ in range(260))+'<circle cx="1330" cy="225" r="180" fill="url(#g)" opacity=".22"/><path d="M1352 171A56 56 0 1 0 1383 248A50 50 0 1 1 1352 171z" fill="#FBF3D6"/>'
    if faza=='amiaza':
        b+='<circle cx="860" cy="205" r="250" fill="url(#g)" opacity=".7"/><circle cx="860" cy="205" r="54" fill="#FFF7DC"/>'
        if not iarna: b+=''.join(f'<g transform="translate({x} {y}) scale({k})" fill="#fff" opacity=".92"><ellipse rx="120" ry="26"/><circle cx="-40" cy="-20" r="36"/><circle cx="16" cy="-34" r="46"/><circle cx="66" cy="-14" r="30"/></g>' for x,y,k in((330,215,1),(1560,235,1.2),(1080,190,.6)))
    alb=lambda c,a: a if iarna else c
    cer_gata=len(b)
    if reg=='dobrogea':
        b+=P('M0 1080V600C260 540 420 566 640 604C900 560 1200 640 1920 590V1080z',alb('#B9A56C','#D8E2EC'))
        b+=f'<rect y="640" width="{W}" height="240" fill="#2C8EA6"/>'+''.join(f'<path d="M{rnd.randint(0,W)} {650+k*11}h{rnd.randint(60,240)}" stroke="#8FD3DF" stroke-width="3" opacity=".6" stroke-linecap="round"/>' for k in range(18))
        sus='M0 600C260 540 420 566 640 604C900 560 1200 640 1920 590V1080H0z'
    else:
        munte={'ardeal':'#7285B0','oltenia':'#8A86A8','banat':'#8C86BC'}.get(reg,'#6E7FB4')
        sus='M0 1080L'+' '.join(f'{x} {y}' for x,y in PK)+'L1920 1080z'
        b+=P(sus,alb(munte,'#93A8CC'))
        for i in range(1,15):
            x,y=PK[i]
            if y<PK[i-1][1] and y<PK[i+1][1]:
                l,q=PK[i-1],PK[i+1];f=.62 if iarna else .4;a=(x+(l[0]-x)*f,y+(l[1]-y)*f);c=(x+(q[0]-x)*f,y+(q[1]-y)*f);w=c[0]-a[0];m=max(a[1],c[1])
                b+=P(f'M{a[0]:.0f} {a[1]:.0f}L{x} {y}L{c[0]:.0f} {c[1]:.0f}L{a[0]+w*.72:.0f} {m-14:.0f}L{a[0]+w*.52:.0f} {m+18:.0f}L{a[0]+w*.3:.0f} {m-12:.0f}z','#F7F3FA')
        b+=ridge(560,46,1,alb('#4C6AA0','#8FA9CF'),sharp=True,seed=5)+ridge(640,40,2.4,alb('#357F86','#C6D7E8'))
        for _ in range(46):
            x=rnd.randint(0,1920);b+=brad(x,rnd.randint(668,730),rnd.uniform(.45,.75),rnd.choice(['#1F5F5C','#24706A','#1A5250']))
    b+=ridge(800 if reg!='dobrogea' else 838,20 if reg!='dobrogea' else 9,.6,alb({'dobrogea':'#D9C27C','oltenia':'#A9A93E'}.get(reg,'#4E9A57'),'#E3ECF5'))
    mon,fer=monumente(reg)
    if iarna:
        for k,v in ACOP.items(): mon=mon.replace(k,v)
    b+=mon+ridge(872,12,2.2,alb(CARD[reg],'#F7FAFD'))
    if reg=='dobrogea':
        for _ in range(90):
            x=rnd.choice([rnd.randint(0,560),rnd.randint(1440,1920)]);h=rnd.randint(70,170);y=rnd.randint(890,960);d=rnd.randint(-14,14)
            b+=f'<path d="M{x} {y}Q{x+d/2} {y-h/2} {x+d} {y-h}" stroke="{alb("#7E8A3A","#B9AE84")}" stroke-width="4" fill="none"/><ellipse cx="{x+d}" cy="{y-h}" rx="6" ry="17" fill="#8A5A34"/>'
    else:
        for x,s in ((40,1.2),(95,.95),(1840,1.2),(1890,1))+(((668,1.1),(730,.9),(1215,1.1),(1270,.9)) if reg=='romania' else ()):
            b+=brad(x,892,s,'#1C5A43')
            if iarna: b+=''.join(P(f'M{x-(9+q*5)*s:.0f} {892-(92-q*24)*s:.0f}L{x} {892-(122-q*24)*s:.0f}L{x+(9+q*5)*s:.0f} {892-(92-q*24)*s:.0f}Q{x} {892-(84-q*24)*s:.0f} {x-(9+q*5)*s:.0f} {892-(92-q*24)*s:.0f}z','#fff') for q in range(3))
    if not iarna:
        c1,_,c3=REG[reg][1]
        for _ in range(320): x,y=rnd.randint(0,1920),rnd.randint(905,1075);b+=f'<circle cx="{x}" cy="{y}" r="{(y-840)/45:.1f}" fill="{rnd.choice([c1 if c1!="#12151C" else R,c3,"#FFF4E0","#3E6FD0"])}"/>'
    if faza=='noapte':
        # întunecă tot ce e sub cer, culoare cu culoare, ca să rămână și turnurile în umbră
        def noapte(m): return '#'+''.join(f'{round(int(m[1][q:q+2],16)*.36+n*.64):02x}' for q,n in ((0,10),(2,18),(4,54)))
        b=b[:cer_gata]+re.sub('#([0-9A-Fa-f]{6})',noapte,b[cer_gata:].replace('"#fff"','"#ffffff"'))
        for x,y,w,h in fer: b+=f'<ellipse cx="{x:.0f}" cy="{y-h/2:.0f}" rx="{w*1.7:.0f}" ry="{h*1.2:.0f}" fill="url(#lum)"/>'+P(f'M{x-w/2:.1f} {y}V{y-h+w/2:.1f}A{w/2} {w/2} 0 0 1 {x+w/2:.1f} {y-h+w/2:.1f}V{y}z','#FFD680')
        if reg=='dobrogea': b+='<ellipse cx="1010" cy="840" rx="420" ry="170" fill="url(#lum)" opacity=".55"/>'
    if faza=='apus': b+='<rect y="330" width="1920" height="750" fill="url(#ap)"/>'
    if iarna:
        r3=random.Random(3);b+=''.join(f'<circle cx="{r3.randint(0,W)}" cy="{r3.randint(0,H)}" r="{r3.uniform(1.6,5.5):.1f}" fill="#fff" opacity="{r3.uniform(.5,1):.2f}"/>' for _ in range(300))
    d=lg('s',*cer)+'<radialGradient id="g"><stop offset="0" stop-color="#FFF1C4" stop-opacity=".95"/><stop offset="1" stop-color="#FFC77A" stop-opacity="0"/></radialGradient><radialGradient id="lum"><stop offset="0" stop-color="#FFC65C" stop-opacity=".55"/><stop offset="1" stop-color="#FFC65C" stop-opacity="0"/></radialGradient><linearGradient id="ap" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7A2E4E" stop-opacity="0"/><stop offset=".45" stop-color="#7A2E4E" stop-opacity=".26"/></linearGradient>'
    return svg(W,H,b,d)
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    from PIL import Image
    import io
    out=sys.argv[1]
    def una(a):
        r,f,i=a;os.makedirs(f'{out}/{r}',exist_ok=True)
        Image.open(io.BytesIO(cairosvg.svg2png(bytestring=scena(r,f,i).encode()))).convert('RGB').save(f'{out}/{r}/{"iarna-" if i else ""}{f}.jpg',quality=88,optimize=True)
    import multiprocessing as mp
    with mp.get_context('fork').Pool(4) as p: p.map(una,[(r,f,i) for r in REG for f in CER for i in (0,1)])
