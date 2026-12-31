"""Sunetele: fragmente din înregistrări 1915-1924 (domeniu public) și trei melodii refăcute sintetic."""
import numpy as np, wave, sys, subprocess
F=48000; rng=np.random.default_rng(7)
def nota(f,d,fel):
    t=np.arange(int(F*(d+(.5 if fel in('tambal','zongora') else .03))))/F
    if fel=='nai':
        v=1+.004*np.sin(2*np.pi*5.5*t)*np.clip(t*4,0,1); ph=2*np.pi*np.cumsum(f*v)/F
        s=np.sin(ph)+.18*np.sin(3*ph)+.07*np.sin(2*ph); z=np.convolve(rng.normal(size=len(t)),np.ones(6)/6,'same')
        return (s+.22*z*np.exp(-t*9)+.03*z)*np.clip(t/.018,0,1)*np.clip((d+.03-t)/.04,0,1)
    if fel=='vioara':
        v=1+.005*np.sin(2*np.pi*6*t)*np.clip((t-.08)*6,0,1); ph=2*np.pi*np.cumsum(f*v)/F
        s=sum(np.sin(k*ph)*a for k,a in enumerate((1,.62,.5,.3,.24,.15,.1,.07),1)); return .5*s*np.clip(t/.022,0,1)*np.clip((d+.03-t)/.04,0,1)
    if fel=='clarinet':
        ph=2*np.pi*f*t+.25*np.sin(2*np.pi*5*t); s=sum(np.sin(k*ph)*a for k,a in((1,1),(3,.42),(5,.2),(7,.1),(2,.06))); return .62*s*np.clip(t/.015,0,1)*np.clip((d+.03-t)/.03,0,1)
    if fel=='tambal': return sum(np.sin(2*np.pi*f*k*(1+.0004*k*k)*t+k)*a*np.exp(-t*(3.2+k*1.5)) for k,a in((1,1),(2,.55),(3,.35),(4.02,.2),(5.9,.12)))*np.clip(t/.002,0,1)
    if fel=='zongora': return sum(np.sin(2*np.pi*f*m*k*t)*np.exp(-t*(6+2*k))/k for m in(1,1.5,2) for k in(1,2,3))*.45*np.clip(t/.004,0,1)
def toba(d=.2,f=85,z=.25): t=np.arange(int(F*d))/F; return np.sin(2*np.pi*f*t*(1+.6*np.exp(-t*40)))*np.exp(-t*20)+z*rng.normal(size=len(t))*np.exp(-t*60)
hz=lambda n: 440*2**((n-69)/12)
def cu(l,total):
    o=np.zeros(int(F*total))
    for t,s,g in l:
        i=int(t*F); s=s[:max(0,len(o)-i)]; o[i:i+len(s)]+=g*s
    # cameră mică
    for d,g in((.031,.22),(.053,.16),(.089,.1)): k=int(d*F); e=np.zeros_like(o); e[k:]=o[:-k]; o=o+g*e
    n=int(.45*F); o[-n:]*=np.linspace(1,0,n)**1.5; return o/np.abs(o).max()*.55
def scrie(n,o):
    st=np.stack([o,np.concatenate([np.zeros(300),o[:-300]])*.96],1)
    with wave.open(n,'wb') as w: w.setnchannels(2);w.setsampwidth(2);w.setframerate(F);w.writeframes((st*32767).astype('<i2').tobytes())
def oltenia():   # Alunelul de la Orodel, tradițional: gfaf ge=fd | =fdec dB G2
    u=60/112/4; m=[(79,1),(78,1),(81,1),(78,1),(79,1),(76,1),(77,1),(74,1),(77,1),(74,1),(76,1),(72,1),(74,1),(71,1),(67,4)]
    l=[];t=0
    for n,d in m: l+=[(t,nota(hz(n+5),d*u*.95,'nai'),.8),(t,nota(hz(n-7),d*u,'tambal'),.35)]; t+=d*u
    for k in range(5): l+=[(k*4*u,nota(hz(43+5 if k%2==0 else 38+5),.2,'tambal'),.9),((k*4+2)*u,nota(hz(59+5),.1,'tambal'),.35),((k*4+2)*u,nota(hz(62+5),.1,'tambal'),.35)]
    return cu(l,2.9)
def maramures():  # Alunelul de la Maramureș, tradițional: g>^f g>a | g>e e>d | c2 d2 | e4
    u=60/160/2; m=[(79,1.5),(78,.5),(79,1.5),(81,.5),(79,1.5),(76,.5),(76,1.5),(74,.5),(72,2),(74,2),(76,4)]
    l=[];t=0
    for n,d in m: l.append((t,nota(hz(n),d*u*.97,'vioara'),.75)); t+=d*u
    for k in range(8): l+=[(k*2*u,nota(hz(45 if k<6 else 40),.25,'zongora'),.6),(k*2*u,toba(),.55),((k*2+1)*u,nota(hz(57),.12,'zongora'),.38)]
    return cu(l,3.0)
def dobrogea():   # motiv original în ritm de geampara, 7/16 (2+2+3)
    u=.074; bare=[[(74,2),(75,1),(78,1),(79,3)],[(78,1),(79,1),(78,1),(75,1),(74,3)],[(72,2),(74,1),(75,1),(78,1),(75,1),(74,1)],[(75,1),(74,1),(72,2),(74,3)]]
    l=[];t=0
    for b in bare:
        l+=[(t,toba(),.75),(t+2*u,toba(.09,190,.5),.4),(t+4*u,toba(.09,190,.5),.55),(t+4*u,nota(hz(50),.2,'zongora'),.3),(t,nota(hz(50),.2,'zongora'),.5)]
        for n,d in b: l.append((t,nota(hz(n),d*u*.95,'clarinet'),.7)); t+=d*u
    l.append((t,nota(hz(74),.4,'clarinet'),.7)); l.append((t,toba(),.75)); return cu(l,2.85)
if __name__=='__main__':
    o=sys.argv[1]
    for n,f in(('oltenia',oltenia),('maramures',maramures),('dobrogea',dobrogea)): scrie(f'{o}/{n}.wav',f())
    for n in('bucovina','ardeal','banat'): subprocess.run(['ffmpeg','-y','-v','error','-i',f'/home/claude/sunet-{n}.mp3','-ar',str(F),'-ac','2',f'{o}/{n}.wav'],check=True)
