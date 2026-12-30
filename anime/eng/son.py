"""Musique et bruitages de « Retour de flamme » : tout est synthétisé ici (numpy, 48 kHz stéréo)."""
import sys,math,subprocess,re
sys.path.insert(0,'/home/user/anime/kit/scripts')
import numpy as np
from numba import njit
from snd import *
from snd2 import *
F_=lambda s: [N(x) for x in s.split()]
def pan2(x,p=0.): a=(p+1)*math.pi/4; return np.stack([x*math.cos(a),x*math.sin(a)],1)*1.414
# ---------------------------------------------------------------- instruments
@njit(cache=True)
def _ks(x,m,g,b):
    y=np.zeros(len(x))
    for i in range(len(x)):
        v=x[i]
        if i>m: v+=g*((1-b)*y[i-m]+b*y[i-m-1])
        y[i]=v
    return y
def corde(f,d=.6,br=.6,seed=0,tau=.22):
    """corde pincée (pizzicato si tau court, harpe si long)"""
    n=int(d*SR); m=max(2,int(round(SR/f-.5))); x=np.zeros(n); e=rng(seed).uniform(-1,1,m); x[:m]=lp(np.concatenate([e,e]),900+br*6500,1)[m:]; y=_ks(x,m,.001**(m/SR/(tau*6.9)),.5); y=y+.5*bp(y,180,520)+.25*bp(y,900,1600); return nrm(y)*ar(n,.0008,.05)
def pizz(f,seed=0,k=1.): return corde(f,.45,.45*k,seed,.13)
def harpe(f,seed=0): return corde(f,1.8,.75,seed,.75)
def boite(f,seed=0,d=1.5):
    """boîte à musique"""
    return modal([f,f*2.0,f*3.01,f*5.42,f*8.9],[.55,.30,.16,.07,.03],[1,.30,.22,.16,.06],d,seed,.10,(3500,9500),.0025)*ar(int(d*SR),.0005,.2)
def cordes(notes,d,att=.10,rel=.18,br=.55,seed=0,cres=None,trem=0.):
    """ensemble à cordes : 5 voix désaccordées par note, large"""
    n=int(d*SR); t=np.arange(n)/SR; y=np.zeros((n,2)); r=rng(seed+17)
    for f in notes:
        for k in range(5):
            de=r.uniform(-.0042,.0042); v=.0032*np.sin(2*np.pi*r.uniform(4.6,6.1)*t+r.uniform(0,6.3))*np.clip(t/.35,0,1); x=osc(f*(1+de+v),'saw',r.uniform(0,1)); p=(r.uniform(-.75,.75)+1)*math.pi/4; y[:,0]+=x*math.cos(p); y[:,1]+=x*math.sin(p)
    e=ar(n,att,rel);
    if cres is not None: e=e*curve(n,cres)
    if trem: e=e*(1-.55*(.5+.5*np.sin(2*np.pi*trem*t)))
    c=np.clip(500+br*5200*(.35+.65*e/max(1e-6,e.max())),200,9000); y=np.stack([svf(y[:,i],c,.75,0) for i in (0,1)],1); y=hp(y,85)+.30*bp(y,280,720)+.10*bp(y,2300,4200); return y/np.abs(y).max()*e[:,None]
def spic(notes,seed=0,d=.17,br=.9):
    x=cordes(notes,d,.004,.09,br,seed); n=len(x); x+=pan2(bp(rng(seed).standard_normal(n),1800,6500)*np.exp(-np.arange(n)/SR/.008)*.12); return x
def cuivres(notes,d=.6,seed=0,br=1.,att=.03,fall_=0.):
    """section de cuivres : chaque note à sa place dans la largeur"""
    L=[pan2(brass([f],d,seed+i,br,att,fall_),-.5+1.0*i/max(1,len(notes)-1)) for i,f in enumerate(notes)]; y=sum(L); return y/np.abs(y).max()
def choeur(notes,d=2.,v='a',seed=0,att=.12,rel=.4,v2=None,nb=4):
    r=rng(seed+5); y=np.zeros((int(d*SR),2))
    for i,f in enumerate(notes):
        for k in range(nb): x=voc(f*r.uniform(.994,1.006),d,v,seed*13+i*7+k,None,.014,.12,att*r.uniform(.8,1.3),rel,v2); y+=pan2(x,r.uniform(-.8,.8))[:len(y)]
    return y/np.abs(y).max()
def taiko(f=62,k=1.,seed=0,d=1.3):
    n=int(d*SR); t=np.arange(n)/SR; r=rng(seed); x=osc(f*(1+1.5*np.exp(-t/.020)))*np.exp(-t/(.24*k))+.55*osc(f*1.62*(1+.8*np.exp(-t/.015)))*np.exp(-t/(.12*k))+.65*lp(r.standard_normal(n),900)*np.exp(-t/.018)+.30*bp(r.standard_normal(n),180,460)*np.exp(-t/.10)+.12*bp(r.standard_normal(n),1500,5000)*np.exp(-t/.006); return np.tanh(1.5*nrm(x))*np.clip(t/.0006,0,1)
def grosse(seed=0): return taiko(46,1.7,seed,1.8)
def caisse(seed=0,k=1.): return snare(.20,seed)*k
def tic(seed=0): return hp(rng(seed).standard_normal(int(.06*SR)),7000)*np.exp(-np.arange(int(.06*SR))/SR/.012)*.7
def bourdon(f=36.7,d=4.,seed=0,br=.4):
    """nappe grave inquiétante"""
    n=int(d*SR); t=np.arange(n)/SR; y=np.zeros((n,2)); r=rng(seed)
    for k in (1,1.002,2,2.996,.999):
        for c in (0,1): y[:,c]+=osc(np.full(n,f*k*(1+r.uniform(-.0015,.0015))),'saw',r.uniform(0,1))/(1+.4*(k>1.5))
    c=150+br*900*(.5+.5*np.sin(2*np.pi*.23*t+r.uniform(0,6))); y=np.stack([svf(y[:,i],c,1.4,0) for i in (0,1)],1); return y/np.abs(y).max()*ar(n,min(.8,d/3),min(.8,d/3))[:,None]
def cymb(d=1.8,seed=0): x=cymbal(d,seed); return np.stack([x,cymbal(d,seed+1)],1)
def gonfle(d=1.,seed=0): return np.stack([swell(d,seed),swell(d,seed+1)],1)
def impact(seed=0,k=1.):
    """grand choc : sous-basse, peau, éclat"""
    n=int(2.6*SR); t=np.arange(n)/SR; sub=osc(92*np.exp(-t/.09)+34)*np.exp(-t/.55); return mixat(2.8,[(0,np.tanh(1.8*sub),.95*k),(0,taiko(58,1.6,seed),.8*k),(0,boom(1.8,44,seed),.55*k),(0,cymb(2.2,seed),.28*k),(.002,crash(.8,6,seed,.6),.12*k)])
def glace(d=1.,seed=0): return st(sparkle(d,14,seed))
def coeur(seed=0): return heart(seed)
def flute_(f,d=.4,seed=0,vib=.008):
    n=int(d*SR); t=np.arange(n)/SR; fr=f*(1+vib*np.sin(2*np.pi*5.4*t)*np.clip((t-.12)/.2,0,1))*(1-.03*np.exp(-t/.02)); x=osc(fr)+.28*osc(fr*2)+.09*osc(fr*3)+.10*bp(rng(seed).standard_normal(n),f*.8,f*3.2)*(1+2*np.exp(-t/.03)); return nrm(x)*ar(n,.025,.07)
def accordeon(notes,d=.5,seed=0,br=.7):
    n=int(d*SR); y=np.zeros((n,2)); r=rng(seed)
    for f in notes:
        for de,p in ((0,-.2),(.0045,.5),(-.0040,-.6)): x=osc(np.full(n,f*(1+de)),'square',r.uniform(0,1))*.6+osc(np.full(n,f*(1+de)),'saw',r.uniform(0,1))*.5; y+=pan2(x,p)
    y=np.stack([svf(y[:,i],900+3600*br,.7,0) for i in (0,1)],1)+.0; y=hp(y,140); return y/np.abs(y).max()*ar(n,.03,.05)[:,None]
def souffle(d=1.,seed=0,lo=350,hi=2600,pk=.4): return whoosh(d,lo,hi,pk,.8,seed,(-.35,.35))
def fouet(d=.28,seed=0,p=(-.8,.8)): return whoosh(d,500,4600,.55,1.2,seed,p)
def cling(seed=0): return rev(mixat(1.2,[(0,metal(1480,.9,seed),.7),(.004,metal(2350,.7,seed+1),.45),(0,thud(150,.2,.4,seed),.4)]),.18,1.2)
# ---------------------------------------------------------------- pistes
class Piste:
    def __init__(s,d): s.d=d; s.y=np.zeros((int(d*SR),2))
    def add(s,t,x,g=1.,p=0.):
        x=st(x,p)*g; i=int(round(t*SR));
        if i<0: x=x[-i:]; i=0
        n=min(len(x),len(s.y)-i)
        if n>0: s.y[i:i+n]+=x[:n]
        return s
    def coupe(s,t0,t1,rel=.04,k=0.):
        """silence (ou niveau k) entre t0 et t1, bords doux"""
        n=len(s.y); T=np.arange(n)/SR; g=np.ones(n); a=np.clip((T-t0)/rel,0,1); b=np.clip((T-t1)/rel,0,1); g=1-(1-k)*a*(1-b); s.y*=g[:,None]; return s
    def duck(s,t0,prof=.6,rel=.45):
        T=np.arange(len(s.y))/SR; g=np.where(T>=t0,1-prof*np.exp(-(T-t0)/rel),1.); s.y*=g[:,None]; return s
    def rev(s,wet=.18,d=1.6,lo=6000): y=rev(s.y,wet,d,lo); s.y=y[:len(s.y)]; return s
def mesure(p):
    """sonie intégrée et crête vraie d'un fichier, mesurées par ffmpeg"""
    e=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',p,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr; return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',e)[-1]),float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS',e)[-1])
def ecrit(p,y):
    import soundfile as sf; sf.write(p,np.clip(y,-1,1),SR,subtype='PCM_24')
def maitre(y,p,cible=-14.,plafond=.77):
    """compression douce, limiteur, sonie calée sur la cible"""
    y=hp(y,30); y=y/np.abs(y).max()*.8; y=comp(y,-11,1.6,.012,.22); g=1.
    for _ in range(6):
        z=limiter(y*g,plafond); ecrit(p,z); I,pk=mesure(p)
        if abs(I-cible)<.15: break
        g*=10**(np.clip(cible-I,-9,9)/20)
    return I,pk
