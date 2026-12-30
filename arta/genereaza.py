#!/usr/bin/env python3
"""Regenerează pictogramele, fundalurile, ecranul de pornire și culorile instalatorului.
Folosire: arta/genereaza.py nume.txt   (nume.txt = numele pictogramelor Breeze: dosare, ==, tipuri de fișiere)
Are nevoie de: cairosvg, pillow, fonttools, fontul DejaVu Serif și imaginile temei Plymouth „spinner” în /tmp/spinner."""
import io,json,os,shutil,sys
import cairosvg
from PIL import Image
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from desene import *
RAD=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));SH=RAD+'/system_files/usr/share/'
_f=TTFont('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf');_g=_f.getGlyphSet();_c=_f.getBestCmap()
def litere(x,y,s,t,f):
    k=s/2048;w=sum(_g[_c[ord(c)]].width for c in t)*k;o='';x-=w/2
    for c in t:
        p=SVGPathPen(_g,ntos=lambda v:f'{v:.0f}');_g[_c[ord(c)]].draw(p);o+=f'<path transform="translate({x:.2f} {y}) scale({k:.5f} {-k:.5f})" d="{p.getCommands()}"/>';x+=_g[_c[ord(c)]].width*k
    return f'<g fill="{f}">{o}</g>'
def png(s,w,cale=None):
    im=Image.open(io.BytesIO(cairosvg.svg2png(bytestring=s.encode(),output_width=w)))
    if cale: os.makedirs(os.path.dirname(cale),exist_ok=True);im.save(cale)
    return im
def scrie(c,t):
    os.makedirs(os.path.dirname(c),exist_ok=True);open(c,'w').write(t)
# ===== pictograme =====
CUL=dict(rosu=('#C62F3B','#8E1B27'),albastru=('#2F62B8','#1B3D7D'),verde=('#2E8B63','#1A5C41'),ocru=('#D08A1E','#94590D'),mov=('#6E4AA5','#472C74'),maro=('#8A5A34','#5A3820'),gri=('#7D7F8C','#4F515E'),negru=('#3A3642','#1F1A24'),turcoaz=('#1F8C97','#0F5A63'),portocaliu=('#D9652B','#99400F'),galben=('#E2B32A','#A67C0D'),roz=('#C23F86','#84265A'))
L=lambda d,w=4:f'<path d="{d}" fill="none" stroke="{C}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
SE=dict(gol='',doc='<path d="M-11-16H5L12-9V15H-11z"/><path d="M-6-3H7M-6 3H7M-6 9H3" stroke="#6B1420" stroke-width="2.5"/>',jos='<path d="M-5-16H5V0H14L0 15L-14 0H-5z"/>',img='<path d="M-18 13L-6-8L2 4L7-3L18 13z"/><circle cx="9" cy="-10" r="4.500"/>',
 muz='<path d="M-7-15L12-18V8a6 5 0 1 1-4-5V-10L-3-8V12a6 5 0 1 1-4-5z"/>',vid='<path d="M-16-12H8V12H-16zM10-4L18-10V10L10 4z"/>',casa='<path d="M0-19L20-1H14V15H4V3H-4V15H-14V-1H-20z"/>',
 om='<circle cx="-7" cy="-8" r="6"/><circle cx="9" cy="-6" r="5"/><path d="M-18 14C-18-2 4-2 4 14zM6 14C6 8 5 5 3 3C10-2 19 3 19 14z"/>',ecran='<path d="M-18-15H18V8H-18zM-6 10H6L8 15H-8z"/>',joc='<path d="M-12-9H12C20-9 22 14 15 14C10 14 9 6 5 6H-5C-9 6-10 14-15 14C-22 14-20-9-12-9z"/>',
 cod=L('M-8-10L-18 1L-8 12M8-10L18 1L8 12M3-14L-3 16'),nor='<path d="M-12 12C-22 12-22-2-12-3C-12-16 8-18 11-6C21-7 21 12 11 12z"/>',retea=L('M0-6V2M-13 8V2H13V8',3)+'<path d="M-6-17H6V-6H-6zM-19 7H-7V17H-19zM7 7H19V17H7z"/>',
 stea='<path d="M0-18L5-5L19-5L8 4L12 17L0 9L-12 17L-8 4L-19-5L-5-5z"/>',lacat='<path d="M-12-3H12V15H-12z"/>'+L('M-7-4V-9A7 7 0 0 1 7-9V-4'),lacatd='<path d="M-12-3H12V15H-12z"/>'+L('M-7-4V-9A7 7 0 0 1 7-9'),post='<path d="M-18-12H18L0 4zM-18-7L0 9L18-7V14H-18z"/>',
 ceas='<circle r="17"/><path d="M0-10V1L8 6" stroke="#6B1420" stroke-width="3.5" fill="none"/>',cos='<path d="M-12-6H12L9 16H-9zM-15-13H15V-9H-15z"/>',atentie='<path d="M-3.500-18H3.500L2.500 5H-2.500z"/><circle cy="13" r="4"/>',tabel='<path d="M-17-14H17V15H-17z"/><path d="M-17-5H17M-17 5H17M-5-14V15" stroke="#6B1420" stroke-width="2.500"/>',
 arhiva='<path d="M-15-15H15V-6H-15zM-13-4H13V15H-13z"/><path d="M-4 1H4" stroke="#6B1420" stroke-width="3"/>',sablon=L('M-14-14H14V14H-14z',3.5)+L('M-14-4H14M-2-4V14',3.5),tipar='<path d="M-9-16H9V-8H-9zM-17-6H17V9H10V3H-10V9H-17zM-8 5H8V16H-8z"/>',rad=L('M9-16L-9 16',5))
def bmica(y): return f'<rect x="1" y="{y}" width="20" height="4" fill="{C}"/>'+''.join(f'<path d="M{x} {y+2}L{x+1.5} {y+.4}L{x+3} {y+2}L{x+1.5} {y+3.6}z" fill="{R}"/>' for x in (2,6,10,14,18))
def dosar(se='gol',cu='rosu',mic=False):
    c1,c2=CUL[cu]
    if mic: return svg(22,22,P('M2 4a1 1 0 0 1 1-1h6l2 2h8a1 1 0 0 1 1 1v12H2z',c2)+P('M1 8h20v11a1 1 0 0 1-1 1H2a1 1 0 0 1-1-1z',c1)+bmica(14))
    b=P('M10 28a8 8 0 0 1 8-8h28l11 12h53a8 8 0 0 1 8 8v60H10z',c2)+'<rect x="18" y="32" width="92" height="50" rx="3" fill="#FFF9EC"/>'+P('M6 46a7 7 0 0 1 7-7h102a7 7 0 0 1 7 7v58a8 8 0 0 1-8 8H14a8 8 0 0 1-8-8z','url(#f)')+band(6,82,116,1.350)
    return svg(128,128,b+f'<g transform="translate(64 61)" fill="{C}">{SE[se]}</g>',lg('f',(0,c1),(1,c2)))
def cosg(plin,mic=False):
    if mic: return svg(22,22,P('M4 8H18L16.500 20H5.500z','#C98F4E')+P('M5 11H17.600M5.300 14H17.200M5.600 17H16.800','none',f'stroke="{R}" stroke-width="1.200"')+'<path d="M6 7C6 0 16 0 16 7" stroke="#8A5A2E" stroke-width="1.600" fill="none"/><rect x="3" y="6.500" width="16" height="2.500" rx="1" fill="#8A5A2E"/>')
    b=''
    if plin: b+=P('M32 42L44 14L62 26L74 8L88 24L98 42z','#FFF9EC','stroke="#CDBB9A" stroke-width="2"')
    b+=P('M26 40H102L93 112a7 7 0 0 1-7 6H42a7 7 0 0 1-7-6z','#C98F4E')
    for j in range(7):
        n=8 if j<5 else 7
        for i in range(n):
            if (i+j)%2: b+=f'<rect x="{64-n*3.900+i*7.800:.1f}" y="{52+j*8.600:.1f}" width="7" height="7" rx="1.500" fill="{"#9A6430" if j not in (2,4) else R}"/>'
    return svg(128,128,b+'<path d="M36 40C38 2 90 2 92 40" stroke="#8A5A2E" stroke-width="7" fill="none"/><rect x="20" y="35" width="88" height="12" rx="6" fill="#8A5A2E"/>')
def fisier(t,c,ce='linii',mic=False):
    if mic: return svg(22,22,P('M4 1H14L18 5V21H4z','#FFFBF1','stroke="#B9A681" stroke-width=".8"')+P('M14 1V5H18z','#E5D6B8')+f'<rect x="4.400" y="13" width="13.200" height="5" fill="{c}"/><path d="M6.500 7H15.500M6.500 10H15.500" stroke="#BFAE8E" stroke-width="1.200"/>'+''.join(f'<path d="M{x} 15.500L{x+1.500} 14L{x+3} 15.500L{x+1.500} 17z" fill="{C}"/>' for x in (5.5,9.5,13.5)))
    b=P('M26 10H80L104 34V112a7 7 0 0 1-7 7H31a7 7 0 0 1-7-7V12z','#FFFBF1','stroke="#CDBB9A" stroke-width="2"')+P('M80 10L104 34H80z','#E5D6B8')
    b+={'linii':''.join(f'<rect x="38" y="{y}" width="{w}" height="4.500" rx="2" fill="#BFAE8E"/>' for y,w in ((44,50),(55,42),(66,50)))}.get(ce) or f'<g transform="translate(64 53) scale(1.050)">{SE[ce].replace(C,c).replace("#6B1420","#FFFBF1")}</g>'.replace('<g ',f'<g fill="{c}" ',1)
    b+=band(25,78,78,.95,col={'#':c,'o':K,'+':G})
    return svg(128,128,b+(litere(64,112,14 if len(t)<5 else 11.5,t,c) if t else ''))
def pictograme(nume):
    dn,mn=[x.split() for x in open(nume).read().split('==')[:2]]
    T0=SH+'icons/CarpatOS/';shutil.rmtree(T0,ignore_errors=True);shutil.rmtree(SH+'icons/CarpatOS-dark',ignore_errors=True)
    def pune(tip,fam,nm,mare,mic):
        for d,s in (('64',mare),('22',mic)):
            b=f'{T0}{tip}/{d}/'
            if not os.path.exists(b+fam+'.svg'): scrie(b+fam+'.svg',s())
            if nm!=fam: os.path.lexists(b+nm+'.svg') or os.symlink(fam+'.svg',b+nm+'.svg')
    D={('documents','text','txt','notes','book','log','library'):('doc','rosu'),('download','downloads'):('jos','albastru'),('image','images','picture','pictures','image-people','drawing','paint','design'):('img','verde'),('music','sound','podcast'):('muz','ocru'),('video','videos'):('vid','mov'),
    ('public','publicshare'):('om','turcoaz'),('desktop',):('ecran','albastru'),('games','godot'):('joc','portocaliu'),('development','script','html','git','build','java','docker','extension'):('cod','negru'),('cloud','gdrive','onedrive','dropbox','owncloud'):('nor','albastru'),('network','remote'):('retea','turcoaz'),
    ('favorites','bookmark'):('stea','galben'),('locked','encrypted'):('lacat','gri'),('unlocked','decrypted'):('lacatd','gri'),('mail',):('post','ocru'),('recent',):('ceas','gri'),('temp',):('ceas','maro'),('trash',):('cos','maro'),('important',):('atentie','portocaliu'),('table','calculate','chart','database'):('tabel','verde'),('tar','deb','rpm','appimage','flatpak','snap'):('arhiva','maro'),('templates','presentation'):('sablon','portocaliu'),('print',):('tipar','gri'),('root',):('rad','negru')}
    D={k:v for ks,v in D.items() for k in ks}
    for a,b in dict(black='negru',blue='albastru',brown='maro',cyan='turcoaz',green='verde',grey='gri',magenta='roz',orange='portocaliu',red='rosu',violet='mov',yellow='galben').items(): D[a]=('gol',b)
    for n in dn+['inode-directory']:
        if n in('folder','folder-open','stock_folder','inode-directory'): v=('gol','rosu')
        elif n=='user-home': v=('casa','maro')
        elif n=='user-desktop': v=('ecran','albastru')
        elif n in('user-trash','user-trash-full'):
            pune('places',n,n,lambda:cosg(n.endswith('full')),lambda:cosg(0,True));continue
        elif n=='folder_html': v=D['html']
        elif n.startswith('folder-'): v=D.get(n[7:],('gol','rosu'))
        else: continue
        pune('mimetypes' if n=='inode-directory' else 'places',f'carpatos-dosar-{v[0]}-{v[1]}',n,lambda:dosar(*v),lambda:dosar(*v,mic=True))
    A,VE,RO,OC,MO,NE,GR,TU,PO,MA='#1F3F8F','#1F7A4D','#B3202C','#A8690F','#5B3A92','#2B2733','#5C5E6B','#11707A','#B84E16','#7A4B28'
    def clasa(n):
        z=lambda *k:any(x in n for x in k)
        if n.startswith('inode') : return
        if z('pdf'): return('PDF',RO)
        if n.startswith('image-') or z('drawing','.draw','graphics','illustrator','photoshop','krita','visio'): return('IMG',VE,'img')
        if n.startswith('audio-') or z('ogg','cda'): return('AUDIO',OC,'muz')
        if n.startswith('video-') or z('flash-video','realmedia'): return('VIDEO',MO,'vid')
        if z('spreadsheet','excel','calc','xls','gnumeric','csv','.ods','oleo','kspread'): return('XLS',VE,'tabel')
        if z('presentation','powerpoint','impress','ppt','slideshow','.pot','kpresenter'): return('PPT',PO,'ecran')
        if z('x-office-document','msword','ms-word','wordprocessingml','opendocument.text','writer','wps-office.do','abiword','rtf','wordperfect','kword'): return('DOC',A)
        if z('epub','fictionbook','mobipocket','comic','cbr','cbz'): return('CARTE',MA)
        if z('.iso','x-iso','cd-image','diskimage','raw-disk','compressed-iso'): return('ISO',GR,'arhiva')
        if z('debian','x-deb','x-rpm','flatpak','snap','appimage','android'): return('PACHET',MA,'arhiva')
        if z('zip','tar','compress','7z','rar','archive','x-ace','x-ar','x-lz','x-xz','zstd','cpio','x-lha','stuffit'): return('ARH',MA,'arhiva')
        if z('font'): return('FONT',NE)
        if z('sqlite','database','sql','ms-access'): return('BD',TU,'tabel')
        if z('certificate','pkcs','pkix','pgp'): return('CERT',GR,'lacat')
        if z('text-html','xhtml','web-template'): return('HTML',PO,'cod')
        if n.startswith('text-x-') and z('log','readme','changelog','authors','copying','install','credits'): return('TXT',A)
        if n.startswith('text-x-') or z('script','json','xml','yaml','toml','css','perl','php','python','ruby','awk','application-x-shellscript','text-rust','text-vnd'): return('COD',NE,'cod')
        if z('executable','ms-dos','x-desktop','sharedlib','x-object','ms-shortcut','dosexec'): return('',TU,'ecran')
        if n.startswith('text-calendar'): return('DATE',A,'tabel')
        if n.startswith(('text-','x-office-document')): return('TXT',A)
        if n in('unknown','application-octet-stream','none'): return('',GR)
        if n.startswith('message') or z('rfc822','outlook'): return('MAIL',OC,'post')
    ne=[]
    for n in mn:
        v=clasa(n)
        if not v: ne.append(n);continue
        fam='carpatos-fisier-'+(v[0].lower() or ('exec' if len(v)>2 else 'gol'))
        pune('mimetypes',fam,n,lambda:fisier(*v),lambda:fisier(*v,mic=True))
    for a in('text-plain','x-office-document','x-office-spreadsheet','x-office-presentation','image-x-generic','audio-x-generic','video-x-generic','application-x-executable','unknown'):
        assert os.path.exists(f'{T0}mimetypes/64/{a}.svg'),a
    idx=lambda n,i:f"""[Icon Theme]
Name={n}
Comment[ro]=Pictograme cu motive tradiționale românești
Comment=Icons with Romanian traditional motifs
Inherits={i},hicolor
Example=folder
Directories=places/22,places/64,mimetypes/22,mimetypes/64
"""+''.join(f"\n[{t}/{d}]\nContext={'Places' if t=='places' else 'MimeTypes'}\nSize={d}\nMinSize={a}\nMaxSize={z}\nType=Scalable\n" for t in('places','mimetypes') for d,a,z in((22,8,31),(64,32,512)))
    scrie(T0+'index.theme',idx('CarpatOS','breeze'));scrie(SH+'icons/CarpatOS-dark/index.theme',idx('CarpatOS întunecat','breeze-dark'))
    for t in('places','mimetypes'): os.symlink('../CarpatOS/'+t,SH+'icons/CarpatOS-dark/'+t)
    print('tipuri lasate Breeze:',len(ne),ne[:40])
# ===== fundaluri =====
def fundaluri():
    for d in os.listdir(SH+'wallpapers'):
        if d.startswith('CarpatOS'): shutil.rmtree(SH+'wallpapers/'+d)
    voi=galerie(V,((0,'#1B2B63'),(.3,'#7A3B7C'),(.55,'#E8735A'),(.8,'#FFC872')),((600,70,'#8C4A74',True),(690,50,'#6C3A66',True),(800,36,'#43284F',False),(930,24,'#2B1B38',False)),cetate())
    cul=galerie(CU,((0,'#143A52'),(.35,'#2F7F86'),(.6,'#E9C46A'),(.85,'#F6E0A8')),((610,60,'#5E9A8A',False),(720,44,'#3C7A70',False),(820,34,'#25584F',False),(930,24,'#163B37',False)),'')
    for i,n,s in(('CarpatOS','CarpatOS: peisaje și monumente',peisaj()),('CarpatOS-Voievozi','CarpatOS: voievozi',voi),('CarpatOS-Cultura','CarpatOS: oameni de cultură',cul)):
        b=f'{SH}wallpapers/{i}/';os.makedirs(b+'contents/images')
        im=png(s,2560).convert('RGB');im.save(b+'contents/images/2560x1440.jpg',quality=92)
        im.resize((1920,1080),Image.LANCZOS).save(b+'contents/images/1920x1080.jpg',quality=93);im.resize((500,281),Image.LANCZOS).save(b+'contents/screenshot.jpg')
        json.dump({"KPlugin":{"Id":i,"Name":n,"License":"CC0-1.0","Authors":[{"Name":"CarpatOS"}]}},open(b+'metadata.json','w'),ensure_ascii=False,indent=2)
# ===== ecran de pornire (Plymouth) =====
def pornire():
    T=SH+'plymouth/themes/carpatos/';shutil.rmtree(T,ignore_errors=True);os.makedirs(T)
    for f in os.listdir('/tmp/spinner'):
        if not f.startswith(('throbber','watermark','spinner','animation')): shutil.copy('/tmp/spinner/'+f,T)
    png(svg(420,270,sigla(210,100,1.500)+litere(210,250,44,'CarpatOS',C)),420,T+'watermark.png')
    n=30
    for k in range(n):
        b='<rect width="300" height="8" rx="4" fill="#22356E"/>';u=k/n*400-100
        for i,c in enumerate(('#2F6BE0',Y,'#D8283A')):
            x0=max(0,u+i*34);x1=min(300,u+(i+1)*34)
            if x1>x0: b+=f'<rect x="{x0:.1f}" width="{x1-x0:.1f}" height="8" rx="2" fill="{c}"/>'
        s=svg(300,8,b);png(s,300,f'{T}throbber-{k+1:04d}.png');png(s,300,f'{T}animation-{k+1:04d}.png')
    t=open('/tmp/spinner/spinner.plymouth').read();t='[Plymouth Theme]\nName=CarpatOS\nDescription=Tricolor si sigla CarpatOS\n'+t[t.index('ModuleName='):]
    for a,b in(('themes//spinner','themes/carpatos'),('DialogVerticalAlignment=.382','DialogVerticalAlignment=.66'),('WatermarkVerticalAlignment=.96','WatermarkVerticalAlignment=.28'),('\nVerticalAlignment=.7','\nVerticalAlignment=.72'),('TitleVerticalAlignment=.382','TitleVerticalAlignment=.6'),('BackgroundStartColor=0x000000','BackgroundStartColor=0x12357F'),('BackgroundEndColor=0x000000','BackgroundEndColor=0x0A1534'),('ProgressBarBackgroundColor=0x606060','ProgressBarBackgroundColor=0x22356E'),('ProgressBarForegroundColor=0xffffff','ProgressBarForegroundColor=0xF2C230')):
        assert a in t,a;t=t.replace(a,b)
    for a,b in(('Installing Updates...','Se instalează actualizările...'),('Do not turn off your computer','Nu opriți calculatorul'),('Upgrading System...','Se actualizează sistemul...'),('Upgrading Firmware...','Se actualizează firmware-ul...'),('Resetting System...','Se resetează sistemul...')): t=t.replace(a,b)
    scrie(T+'carpatos.plymouth',t)
# ===== instalator (Anaconda) =====
def instalator():
    X=RAD+'/iso/product/usr/share/anaconda/pixmaps/'
    png(svg(150,150,sigla(75,58,.92)+litere(75,142,23,'CarpatOS','#FFFFFF')),150,X+'sidebar-logo.png')
    c=2.6;w=16*c;png(svg(w,17*c,band(0,0,w,c)),round(w*1),X+'carpatos-cusatura.png')
    scrie(X+'fedora.css',"""/* Culorile CarpatOS pentru instalator: albastru, galben, roșu */
.logo-sidebar {
    background-color: #12357F;
    background-image: url('/usr/share/anaconda/pixmaps/carpatos-cusatura.png');
    background-repeat: repeat-x;
    background-position: 0 88%;
    box-shadow: inset -16px 0 0 0 #F2C230, inset -8px 0 0 0 #C8202F;
}
.logo {
    background-image: url('/usr/share/anaconda/pixmaps/sidebar-logo.png');
    background-position: 50% 24px;
    background-repeat: no-repeat;
    background-color: transparent;
}
.product-logo { background-image: none; background-color: transparent; }
AnacondaSpokeWindow #nav-box {
    background-color: #12357F;
    background-image: none;
    box-shadow: inset 0 -8px 0 0 #F2C230, inset 0 -4px 0 0 #C8202F;
    color: white;
}
button.suggested-action, button.suggested-action:hover { background-image: none; background-color: #C8202F; border-color: #8E1B27; color: white; }
button.suggested-action:disabled { background-color: #E3B9BC; border-color: #D3A3A7; color: white; }
treeview.view:selected, row:selected { background-color: #12357F; color: white; }
progressbar progress { background-image: none; background-color: #F2C230; border-color: #A67C0D; }
""")
scrie(SH+'icons/hicolor/scalable/apps/carpatos.svg',svg(128,128,sigla(64,64,1.02)))
pictograme(sys.argv[1]);fundaluri();pornire();instalator()
