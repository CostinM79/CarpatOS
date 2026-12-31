"""Schemele de culori și stilul barelor, câte unul pe regiune."""
import re,sys,os,json
from scene import REG,MOT,st
o=sys.argv[1]; SC='../system_files/usr/share/color-schemes/'
rgb=lambda h:[int(h[i:i+2],16) for i in(1,3,5)]; mix=lambda a,b,t:[round(x*(1-t)+y*t) for x,y in zip(a,b)]; s3=lambda c:','.join(map(str,c))
def schema(baza,reg,nume,inchis):
    t=open(SC+baza+'.colors').read(); n,_,acc,bara=REG[reg]; a=rgb(acc)
    if inchis: a=mix(a,[255]*3,.28)
    t=t.replace('204,45,92',s3(a))
    if not inchis: t=t.replace('234,224,247',s3(mix([255]*3,a,.13))).replace('246,242,251',s3(mix([255]*3,a,.055))).replace('96,56,180',s3(mix(a,[0]*3,.15)))
    t=re.sub(r'(?m)^ColorScheme=.*',f'ColorScheme={nume}',t); return re.sub(r'(?m)^Name(\[[^]]*\])?=.*',lambda m:f'Name{m[1] or ""}=CarpatOS: {n}{" (închis)" if inchis else ""}',t)
def culori_bara(reg):
    t=open(SC+'CarpatOSDark.colors').read(); b=rgb(REG[reg][3]); out=[];sec=''
    for l in t.splitlines():
        if l.startswith('['): sec=l
        k=l.split('=')[0]
        if sec.startswith('[Colors:') and 'Selection' not in sec:
            f={'Window':0,'Complementary':0,'Header':.04,'View':.07,'Button':.14,'Tooltip':.05}.get(re.match(r'\[Colors:(\w+)',sec)[1],0)
            if k=='BackgroundNormal': l=k+'='+s3(mix(b,[255]*3,f))
            if k=='BackgroundAlternate': l=k+'='+s3(mix(b,[255]*3,f+.05))
            if k=='ForegroundNormal': l=k+'=250,246,238'
            if k=='ForegroundInactive': l=k+'=205,208,222'
        if sec.startswith('[Colors:') and k in('DecorationFocus','DecorationHover'): l=k+'='+s3(rgb(REG[reg][1][2]))
        if 'Selection' in sec and k in('BackgroundNormal','BackgroundAlternate'): l=k+'='+s3(mix(rgb(REG[reg][2]),[255]*3,.1))
        out.append(l)
    return '\n'.join(out)+'\n'
ZIG=["#...#...#...",".#.#.#.#.#.#","..#...#...#."]
def cadru(reg,dialog,op):
    """SVG cu 9 bucăți; marginile se repetă, deci cusătura curge pe toată lungimea."""
    _,(c1,c2,c3),_,bara=REG[reg]; r=14; sus=30 if dialog else r; jos=r; t=24
    X0,Y0=10,10; X1,Y1=X0+r,Y0+sus; X2,Y2=X1+t,Y1+t; X3,Y3=X2+r,Y2+jos; F=f'fill="{bara}" fill-opacity="{op}"'
    R_=lambda i,x,y,w,h,e='':f'<g id="{i}"><rect x="{x}" y="{y}" width="{w}" height="{h}" {F}/>{e}</g>'
    crem='#F6EBD8'
    m=MOT[reg] if reg!='romania' else MOT['bucovina']
    vis={'#':crem if sum(rgb(c1))<150 or reg in('bucovina',) else c1,'o':crem,'+':c3}
    if reg=='oltenia': vis={'#':'#E0503A','+':c3,'o':crem}
    if reg=='banat': vis={'#':'#D060A8','+':c3,'o':crem}
    if reg=='maramures': vis={'#':'#E8324A','o':crem,'+':crem}
    if reg=='ardeal': vis={'#':crem,'o':'#D0404A','+':c3}
    if reg=='romania': vis={'#':'#E0404C','o':crem,'+':c3}
    es=st(X1+3,Y0+7,2,m,vis) if dialog else ''
    ej='' if dialog else st(X1,Y2+4,2,ZIG,{'#':'#E8324A' if reg=='maramures' else c3})
    g=f'<path id="topleft" d="M{X1} {Y0}V{Y1}H{X0}V{Y0+r}A{r} {r} 0 0 1 {X1} {Y0}z" {F}/><path id="topright" d="M{X2} {Y0}V{Y1}H{X3}V{Y0+r}A{r} {r} 0 0 0 {X2} {Y0}z" {F}/>'
    g+=f'<path id="bottomleft" d="M{X1} {Y3}V{Y2}H{X0}A{r} {r} 0 0 0 {X1} {Y3}z" {F}/><path id="bottomright" d="M{X2} {Y3}V{Y2}H{X3}A{r} {r} 0 0 1 {X2} {Y3}z" {F}/>'
    g+=R_('top',X1,Y0,t,sus,es)+R_('bottom',X1,Y2,t,jos,ej)+R_('left',X0,Y1,r,t)+R_('right',X2,Y1,r,t)+R_('center',X1,Y1,t,t)
    mt,mb,ml=(sus,8,8) if dialog else (4,9,6)
    H=lambda i,w,h,k:f'<rect id="hint-{i}-margin" x="{90+k*30}" y="10" width="{w}" height="{h}" fill="#f0f"/>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="220" height="110" viewBox="0 0 220 110">{g}{H("top",4,mt,0)}{H("bottom",4,mb,1)}{H("left",ml,4,2)}{H("right",ml,4,3)}</svg>'
for r,(n,_,_,_) in REG.items():
    for b,suf,i in(('CarpatOSLight','Luminos',0),('CarpatOSDark','Inchis',1)): open(f'{o}/color-schemes/CarpatOS-{r}-{suf}.colors','w').write(schema(b,r,f'CarpatOS-{r}-{suf}',i))
    d=f'{o}/plasma/desktoptheme/carpatos-{r}'
    for v,op in(('',.82),('translucent/',.74),('solid/',1),('opaque/',1)):
        for w,dl in(('widgets/panel-background',0),('dialogs/background',1)):
            os.makedirs(os.path.dirname(f'{d}/{v}{w}'),exist_ok=True); open(f'{d}/{v}{w}.svg','w').write(cadru(r,dl,min(1,op+(.12 if dl else 0))))
    open(d+'/colors','w').write(culori_bara(r))
    json.dump({'KPlugin':{'Id':f'carpatos-{r}','Name':f'CarpatOS: {n}','Description':'Bare cu cusături tradiționale','License':'CC-BY-SA-4.0','Version':'1.1','EnabledByDefault':True,'Authors':[{'Name':'CarpatOS'}]},'X-Plasma-API':'5.0'},open(d+'/metadata.json','w'),ensure_ascii=False,indent=1)
