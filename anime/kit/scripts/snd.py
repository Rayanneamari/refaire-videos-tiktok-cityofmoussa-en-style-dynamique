"""Sound library: every effect is synthesised here (numpy), 48 kHz stereo."""
import numpy as np, math
from numba import njit
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000
def tt(d): return np.arange(int(d*SR))/SR
def rng(s): return np.random.default_rng(s)
def wn(d,s=0): return rng(s).standard_normal(int(d*SR)).astype(np.float64)
def pn(d,s=0):
    n=int(d*SR); X=np.fft.rfft(rng(s).standard_normal(n)); f=np.arange(len(X)); f[0]=1; x=np.fft.irfft(X/np.sqrt(f),n); return x/x.std()
def flt(x,kind,f,o=2):
    f=np.clip(np.atleast_1d(np.array(f,float)),15,SR/2*.96); return sosfilt(butter(o,f if len(f)>1 else f[0],kind,fs=SR,output='sos'),x,axis=0)
def lp(x,f,o=2): return flt(x,'low',f,o)
def hp(x,f,o=2): return flt(x,'high',f,o)
def bp(x,a,b,o=2): return flt(x,'band',(a,b),o)
@njit(cache=True)
def _svf(x,f,q,mode):
    y=np.empty_like(x); a=0.; b=0.; n=len(x)
    for i in range(n):
        g=math.tan(math.pi*min(f[i],22000.)/48000.); k=1./q; h=1./(1.+g*(g+k)); v3=x[i]-b; v1=h*(a+g*v3); v2=b+g*v1; a=2*v1-a; b=2*v2-b
        y[i]=v2 if mode==0 else (v1*k if mode==1 else x[i]-k*v1-v2)
    return y
def svf(x,f,q=.8,mode=0): f=np.broadcast_to(np.asarray(f,float),x.shape).copy(); return _svf(x.astype(np.float64),f,q,mode)
def curve(n,pts):
    t=np.linspace(0,1,n); a=np.array(pts,float); return np.interp(t,a[:,0],a[:,1])
def osc(f,sh='sin',ph=0.):
    p=np.cumsum(f)/SR+ph
    if sh=='sin': return np.sin(2*np.pi*p)
    q=p%1.; dt=np.asarray(f)/SR; y=2*q-1
    def blep(q): 
        r=np.zeros_like(q); m=q<dt; a=q[m]/dt[m]; r[m]=a+a-a*a-1; m=q>1-dt; a=(q[m]-1)/dt[m]; r[m]=a*a+a+a+1; return r
    y=y-blep(q)
    if sh=='saw': return y
    q2=(p+.5)%1.; return .5*(y-((2*q2-1)-blep(q2)))   # square
def ar(n,a,r): e=np.ones(n); A=max(1,int(a*SR)); R=max(1,int(r*SR)); A=min(A,n); R=min(R,n); e[:A]*=np.linspace(0,1,A)**.7; e[-R:]*=np.linspace(1,0,R)**1.5; return e
def dec(n,tau,a=.0015): t=np.arange(n)/SR; return np.exp(-t/tau)*np.clip(t/a,0,1)
def nrm(x,p=1.): m=np.abs(x).max(); return x*(p/m) if m>1e-9 else x
def st(x,pan=0.,w=0.): 
    """mono -> stereo, pan -1..1 (constant power), w = width by a short decorrelating delay"""
    if x.ndim==2: return x
    a=(pan+1)*math.pi/4; l=x*math.cos(a)*1.414; r=x*math.sin(a)*1.414
    if w: n=int(w*SR); r=np.concatenate([np.zeros(n),r])[:len(r)]
    return np.stack([l,r],1)
def mixat(L,items):
    """items: (time, sound, gain[, pan])"""
    y=np.zeros((int(L*SR),2))
    for it in items:
        t,x,g=it[:3]; x=st(x,it[3] if len(it)>3 else 0.)*g; i=int(t*SR); 
        if i<0: x=x[-i:]; i=0
        n=min(len(x),len(y)-i)
        if n>0: y[i:i+n]+=x[:n]
    return y
_ir={}
def ir(d=1.2,seed=1,lo=6500,pre=.012,dens=1.):
    k=(d,seed,lo,pre)
    if k not in _ir:
        n=int(d*1.3*SR); t=np.arange(n)/SR; h=np.stack([rng(seed+i).standard_normal(n) for i in (0,1)],1)*np.exp(-6.9*t/d)[:,None]; h=lp(h,lo,1); h=hp(h,180,1); h=np.concatenate([np.zeros((int(pre*SR),2)),h]); _ir[k]=h/np.sqrt((h**2).sum(0)).mean()
    return _ir[k]
def rev(x,wet=.25,d=1.2,lo=6500,pre=.012):
    x=st(x); h=ir(d,1,lo,pre); y=np.stack([fftconvolve(x[:,i],h[:,i]) for i in (0,1)],1); y[:len(x)]+=x*(1/max(wet,1e-6))*1.; return y*wet
# ------------------------------------------------------------------ building blocks
def modal(freqs,taus,amps,d,seed=0,strike=.2,sf=(1500,9000),st_=.006):
    n=int(d*SR); t=np.arange(n)/SR; y=np.zeros(n); r=rng(seed)
    for f,ta,a in zip(freqs,taus,amps):
        if f<SR*.45: y+=a*np.sin(2*np.pi*f*t+r.uniform(0,6.28))*np.exp(-t/ta)
    y=nrm(y)*np.clip(t/.0008,0,1); 
    if strike: y+=strike*nrm(bp(r.standard_normal(n),*sf))*np.exp(-t/st_)
    return y
def bell(f=392.,d=4.5,seed=0,bright=1.):
    ra=[.5,1.,1.19,1.5,2.,2.52,2.67,3.0,4.1,5.4,6.8]; am=[.55,1.,.7,.35,.9,.4,.35,.3,.28*bright,.18*bright,.12*bright]; ta=[3.2,2.4,1.9,1.4,1.3,.8,.7,.6,.42,.28,.2]
    x=modal([f*q for q in ra]+[f*1.004,f*2.006],[a*d/4.5 for a in ta]+[2.2,1.2],am+[.5,.4],d,seed,.35,(1800,9000),.012); return rev(x,.22,1.8)
def thud(f=70,d=.5,k=1.,seed=0):
    n=int(d*SR); t=np.arange(n)/SR; fr=f*(1+2.2*np.exp(-t/.022)); x=osc(fr)*np.exp(-t/(.12*k))+.55*lp(rng(seed).standard_normal(n),420)*np.exp(-t/.05)*2+.12*bp(rng(seed+1).standard_normal(n),800,4000)*np.exp(-t/.010); return nrm(x)*np.clip(t/.0008,0,1)
def boom(d=1.6,f=48,seed=0):
    n=int(d*SR); t=np.arange(n)/SR; x=osc(f*(1+2.8*np.exp(-t/.05)))*np.exp(-t/.42)+.8*lp(pn(d,seed),240)*np.exp(-t/.28)+.25*bp(pn(d,seed+1),300,2600)*np.exp(-t/.09); return rev(np.tanh(1.6*nrm(x)),.20,1.4,3500)
def wood(f=420,d=.28,seed=0): r=rng(seed); return modal([f,f*2.41,f*3.9,f*5.6],[.045,.028,.018,.012],[1,.6,.4,.3],d,seed,.55,(900,6500),.004)
def metal(f=900,d=.7,seed=0): r=rng(seed); k=[1,1.51,2.03,2.72,3.48,4.21,5.9]; return modal([f*q*r.uniform(.98,1.02) for q in k],[.26,.2,.17,.12,.1,.08,.05],[1,.8,.7,.6,.5,.4,.3],d,seed,.3,(2500,12000),.004)
def glass(f=2600,d=.6,seed=0): r=rng(seed); k=[1,1.47,2.09,2.7,3.55]; return modal([f*q*r.uniform(.95,1.05) for q in k],[.16,.11,.08,.05,.03],[1,.7,.6,.4,.3],d,seed,.4,(4000,16000),.003)
def cloth(d=.22,seed=0): n=int(d*SR); t=np.arange(n)/SR; return nrm(bp(pn(d,seed),180,2400)*np.exp(-t/.05)+.7*lp(wn(d,seed+1),220)*np.exp(-t/.035)*2)*np.clip(t/.002,0,1)
def clank(seed=0): r=rng(seed); return mixat(.9,[(0,metal(r.uniform(420,900),.8,seed),.8),(.012,metal(r.uniform(1200,2200),.5,seed+1),.4),(0,thud(110,.3,.6,seed),.5)])
def click(f=2400,d=.05,seed=0): n=int(d*SR); t=np.arange(n)/SR; return nrm(bp(rng(seed).standard_normal(n),f*.5,min(f*2.2,20000))*np.exp(-t/.004)+.6*np.sin(2*np.pi*f*.5*t)*np.exp(-t/.007))
def pop(f=520,d=.12,up=2.2): n=int(d*SR); t=np.arange(n)/SR; return nrm(osc(f*(1+(up-1)*(1-np.exp(-t/.02))))*np.exp(-t/.028))*np.clip(t/.001,0,1)
def blip(f=880,d=.16): n=int(d*SR); t=np.arange(n)/SR; return nrm(osc(np.full(n,f))*np.exp(-t/.05)+.3*osc(np.full(n,f*2))*np.exp(-t/.03))*np.clip(t/.002,0,1)
def whoosh(d=.5,f0=300,f1=2600,pk=.55,q=1.1,seed=0,pan=(-.5,.5)):
    n=int(d*SR); u=np.linspace(0,1,n); f=np.where(u<pk,f0*(f1/f0)**(u/pk),f1*(f0*1.4/f1)**((u-pk)/(1-pk))); e=np.where(u<pk,(u/pk)**2,(1-(u-pk)/(1-pk))**1.6); x=nrm(svf(pn(d,seed),f,q,1)*e+.35*svf(pn(d,seed+5),f*.5,.8,0)*e); p=np.linspace(pan[0],pan[1],n); a=(p+1)*np.pi/4; return np.stack([x*np.cos(a),x*np.sin(a)],1)*1.3
def riser(d=1.,f0=200,f1=3200,seed=0): n=int(d*SR); u=np.linspace(0,1,n); return nrm(svf(pn(d,seed),f0*(f1/f0)**u,1.6,1)*u**2)
def slide(f0,f1,d=.5,vib=5.,seed=0,sh=.12):
    n=int(d*SR); u=np.linspace(0,1,n); t=np.arange(n)/SR; f=f0*(f1/f0)**(u**.9)*(1+.012*np.sin(2*np.pi*vib*t)); x=osc(f)+sh*osc(f*2)+.06*osc(f*3)+.05*bp(rng(seed).standard_normal(n),1500,7000); return nrm(x)*ar(n,.02,.06)
def boing(f=190,d=.7,k=1.): n=int(d*SR); t=np.arange(n)/SR; m=np.sin(2*np.pi*(15+16*t)*t); fr=f*(1+.42*m*np.exp(-t/.25)*k)*(1+.5*np.exp(-t/.05)); return nrm((osc(fr)+.4*osc(fr*2.01)+.2*osc(fr*3.02))*np.exp(-t/.22))*np.clip(t/.002,0,1)
def rip(d=.7,seed=0,f0=900,f1=3600):
    n=int(d*SR); r=rng(seed); u=np.linspace(0,1,n); rate=curve(n,((0,90),(.5,150),(1,240))); ph=np.cumsum(rate)/SR; saw=1-(ph%1.); x=svf(r.standard_normal(n)*saw**3,f0*(f1/f0)**u,1.3,1)+.3*hp(r.standard_normal(n)*saw**6,5000); return nrm(x*(.6+.4*pn(d,seed+3)*.3))*ar(n,.02,.03)
def tick(f=1900,seed=0): return modal([f,f*1.62,f*2.9],[.012,.008,.005],[1,.7,.5],.09,seed,.7,(2500,9000),.0022)
def splash(d=.8,seed=0):
    n=int(d*SR); t=np.arange(n)/SR; r=rng(seed); x=bp(pn(d,seed),500,7000)*np.exp(-t/.14)*np.clip(t/.01,0,1); y=mixat(d,[(0,nrm(x),.8)]+[(r.uniform(.03,d*.6),bub(r.uniform(400,1600),r.uniform(.03,.08)),r.uniform(.1,.35),r.uniform(-.7,.7)) for _ in range(16)]); return y
def bub(f=600,d=.06): n=int(d*SR); t=np.arange(n)/SR; return nrm(osc(f*(1+1.3*t/d))*np.sin(np.pi*np.clip(t/d,0,1))**1.4)
def bubbles(d=1.,n=16,seed=0,lo=350,hi=1500): r=rng(seed); return mixat(d+.15,[(r.uniform(0,d),bub(lo*(hi/lo)**r.random(),r.uniform(.03,.09)),r.uniform(.2,.7),r.uniform(-.7,.7)) for _ in range(n)])
def wind(d=3.,lo=250,hi=900,seed=0,g=.8): n=int(d*SR); r=rng(seed); m=np.interp(np.linspace(0,1,n),np.linspace(0,1,int(d*2)+4),r.uniform(0,1,int(d*2)+4)); a=svf(pn(d,seed+1),lo*(hi/lo)**m,2.2,1)*(.4+.6*m); b=svf(pn(d,seed+2),lo*(hi/lo)**(m*.9),2.0,1)*(.4+.6*m); return nrm(np.stack([a,b],1))*ar(n,min(.4,d/4),min(.6,d/3))[:,None]*g
def sparkle(d=.9,n=12,seed=0,lo=2100,hi=6400): r=rng(seed); return rev(mixat(d+.5,[(d*(i/n)**1.1+r.uniform(0,.03),modal([f:=lo*(hi/lo)**r.random(),f*2.76],[.16,.05],[1,.25],.4,seed+i,.0),r.uniform(.25,.6),r.uniform(-.8,.8)) for i in range(n)]),.3,1.2)
def chime(notes,gap=.07,seed=0,tau=.5): return rev(mixat(gap*len(notes)+1.6,[(i*gap,modal([f,f*2.,f*2.76,f*5.4],[tau,tau*.6,tau*.4,tau*.15],[1,.25,.3,.12],1.4,seed+i,.12,(3000,9000),.003),.6,-.3+.6*i/max(1,len(notes)-1)) for i,f in enumerate(notes)]),.25,1.3)
def N(s):
    k={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}; a=k[s[0]]+(1 if '#' in s else (-1 if 'b' in s[1:] else 0)); return 440*2**((a+12*(int(s[-1])+1)-69)/12)
def brass(notes,d=.5,seed=0,br=1.,att=.03,fall_=0.,vib=.006):
    n=int(d*SR); t=np.arange(n)/SR; y=np.zeros(n)
    for j,f in enumerate(notes):
        for de in (-.004,.003,.0):
            fr=f*(1+de)*(1-.035*np.exp(-t/.03))*(1+vib*np.sin(2*np.pi*5.3*t+j)*np.clip(t/.25,0,1))*(1-fall_*np.clip((t-d*.6)/(d*.4),0,1)); y+=osc(fr,'saw',.13*j+de*50)
    e=np.clip(t/att,0,1)*(.82+.18*np.exp(-t/.12)); c=350+br*3400*e*(.65+.35*np.exp(-t/.16)); y=svf(y,c,.9,0); return nrm(np.tanh(.7*nrm(y)*1.5)*e*ar(n,.004,min(.09,d/3)))
def tom(f=90,d=.45,k=1.,seed=0): n=int(d*SR); t=np.arange(n)/SR; x=osc(f*(1+.9*np.exp(-t/.03)))*np.exp(-t/(.13*k))+.35*bp(rng(seed).standard_normal(n),200,2200)*np.exp(-t/.018)+.2*osc(f*1.59*(1+.5*np.exp(-t/.02)))*np.exp(-t/.07); return nrm(np.tanh(1.4*nrm(x)))*np.clip(t/.0008,0,1)
def snare(d=.22,seed=0): n=int(d*SR); t=np.arange(n)/SR; return nrm(.6*hp(rng(seed).standard_normal(n),1400)*np.exp(-t/.055)+.7*osc(190*(1+.6*np.exp(-t/.015)))*np.exp(-t/.05))
def cymbal(d=1.6,seed=0): n=int(d*SR); t=np.arange(n)/SR; r=rng(seed); x=hp(r.standard_normal(n),4200)*np.exp(-t/.38)+sum(.05*np.sin(2*np.pi*r.uniform(3000,9500)*t+r.uniform(0,6))*np.exp(-t/r.uniform(.2,.6)) for _ in range(18)); return nrm(x)*np.clip(t/.001,0,1)
def horn(f=392,d=.6): n=int(d*SR); y=sum(osc(np.full(n,f*k),'square')*a for k,a in ((1,1),(1.26,.8))); return nrm(svf(lp(y,3800),900,1.2,1)+.5*lp(y,1800))*ar(n,.012,.05)
def moo(d=1.1,f=150,seed=0):
    n=int(d*SR); u=np.linspace(0,1,n); f_=f*curve(n,((0,.86),(.18,1.),(.6,1.06),(1,.74)))*(1+.012*np.sin(2*np.pi*6*u*d)); s=osc(f_,'saw')+.04*rng(seed).standard_normal(n); o=curve(n,((0,.0),(.22,.25),(.45,1.),(.8,.9),(1,.3))); y=svf(s,240+330*o,5.,1)+.7*svf(s,620+520*o,6.,1)*(.25+o)+.25*svf(s,2300,6.,1)*o; return nrm(y)*ar(n,.08,.22)
def bark(f=330,seed=0): n=int(.19*SR); u=np.linspace(0,1,n); s=osc(f*curve(n,((0,.8),(.25,1.35),(1,.6))),'saw')+.5*rng(seed).standard_normal(n); y=svf(s,curve(n,((0,500),(.3,1150),(1,600))),3.,1)+.6*svf(s,2300,3.,1); return nrm(y)*ar(n,.008,.09)
def quack(f=430): n=int(.17*SR); u=np.linspace(0,1,n); s=osc(f*curve(n,((0,.95),(.3,1.12),(1,.8))),'saw'); return nrm(svf(s,1250,5.,1)+.5*svf(s,2500,5.,1))*ar(n,.008,.06)
def vacuum(d=3.,up=.35,dn=.4,f=118.,seed=0):
    n=int(d*SR); t=np.arange(n)/SR; g=np.clip(t/max(up,1e-3),0,1)**.6*np.clip((d-t)/max(dn,1e-3),0,1)**.7 if True else 1; fr=f*(.35+.65*g)*(1+.004*np.sin(2*np.pi*3.1*t)); y=sum(osc(fr*k,'sin',k*.37)*a for k,a in ((1,.7),(2,1.),(3,.45),(4,.6),(6,.4),(8,.35),(12,.28),(17,.2),(24,.12))); y=nrm(y*(1+.10*np.sin(2*np.pi*24*t)))+.75*nrm(svf(pn(d,seed),900+3600*g,.7,1)); return st(nrm(y)*g**1.2,0,.0007)
def snore(d=1.1,seed=0): n=int(d*SR); u=np.linspace(0,1,n); r=rng(seed); f=curve(n,((0,52),(.5,64),(1,46)))*(1+.05*lp(r.standard_normal(n),20)*8); b=np.clip(osc(f,'saw'),0,1)**2; x=svf(b*(.6+.6*r.standard_normal(n)),curve(n,((0,350),(.5,700),(1,300))),2.4,1); return nrm(x)*np.sin(np.pi*u)**.7
def scratch(d=.42,seed=0): n=int(d*SR); u=np.linspace(0,1,n); f=curve(n,((0,600),(.25,3200),(.42,700),(.6,2600),(1,250))); return nrm(svf(pn(d,seed),f,2.2,1)*curve(n,((0,0),(.05,1),(.38,.5),(.45,1),(1,0))))
def zap(d=.35,f0=2400,f1=160,seed=0): n=int(d*SR); u=np.linspace(0,1,n); f=f0*(f1/f0)**(u**.6); return nrm(osc(f,'square')*.6+osc(f*1.5,'saw')*.3+.2*hp(rng(seed).standard_normal(n),3000))*ar(n,.002,.12)
def crash(d=1.4,n=16,seed=0,heavy=1.):
    """a pile of things landing"""
    r=rng(seed); it=[(0,boom(1.4,46,seed),.55*heavy)]
    for i in range(n):
        t=abs(r.normal(0,.16)) if i<n*.6 else r.uniform(.1,d*.75); k=r.integers(0,6); x=(wood(r.uniform(220,800),.3,seed+i),clank(seed+i),thud(r.uniform(55,120),.4,1,seed+i),glass(r.uniform(1800,4200),.5,seed+i),wood(r.uniform(500,1300),.2,seed+i),cloth(.25,seed+i))[k]; it.append((t,x,r.uniform(.18,.5)*(1 if t<.35 else .5),r.uniform(-.8,.8)))
    return rev(mixat(d+.6,it),.18,1.1)
def floaty(d=3.,root='A3',seed=0,g=1.):
    """weightless shimmer: slow airy chord with tiny sparkles"""
    n=int(d*SR); t=np.arange(n)/SR; y=np.zeros((n,2)); b=N(root)
    for i,k in enumerate((1,1.4983,2,2.5198,2.9966,3.7755)):
        for s_ in (0,1): y[:,s_]+=osc(b*k*(1+.004*np.sin(2*np.pi*(.7+.13*i)*t+i+s_*1.7)+(.0015 if s_ else -.0015)),'sin',i*.21+s_*.3)*(.8/(1+.45*i))*(.75+.25*np.sin(2*np.pi*(.31+.07*i)*t+i*2+s_))
    e=ar(n,min(.35,d/4),min(.7,d/3))[:,None]; w=wind(d,900,3200,seed)*.10; return (nrm(y)*.8+w)*e*g
def gravoff(d=1.1,seed=0):
    """gravity goes out: sub drop + sucking air + rising whistle"""
    n=int(d*SR); t=np.arange(n)/SR; a=osc(110*np.exp(-t/.28)+32)*np.exp(-t/.34)*np.clip(t/.004,0,1); w=whoosh(d,260,3800,.62,1.3,seed); s=slide(330,1250,d*.85,7.,seed)*ar(int(d*.85*SR),.12,.35); return rev(mixat(d+.3,[(0,a,.75),(0,w,.55),(.04,s,.20),(.1,sparkle(d*.8,9,seed),.22)]),.22,1.4)
def rewind(x,d=1.,k=4.2,seed=0):
    """tape rewind made from a real extract of the voice"""
    x=st(x) if x.ndim==1 else x; r=x[::-1]; m=int(d*SR); n=int(m*k); r=np.concatenate([r]*(n//len(r)+1))[:n]; pos=np.linspace(0,n-2,m); pos=pos+300*np.sin(np.linspace(0,18,m)); pos=np.clip(pos,0,n-2); i=pos.astype(int); f=(pos-i)[:,None]; y=r[i]*(1-f)+r[i+1]*f; y=nrm(hp(y,500))+.25*st(nrm(svf(pn(d,seed),2400+900*np.sin(np.linspace(0,40,m)),1.5,1))); return nrm(y)*ar(m,.02,.05)[:,None]
def swell(d=.8,seed=0): n=int(d*SR); u=np.linspace(0,1,n); return nrm(hp(rng(seed).standard_normal(n),2500)*u**3.5)
def footstep(seed=0): return mixat(.2,[(0,thud(95,.15,.5,seed),.6),(.004,cloth(.09,seed),.5)])
def squeak(f0=700,f1=1300,d=.12): n=int(d*SR); u=np.linspace(0,1,n); f=f0*(f1/f0)**u*(1+.03*np.sin(2*np.pi*60*u*d)); return nrm(osc(f,'saw')*.4+osc(f))*ar(n,.01,.03)
def rustle(d=.4,seed=0): n=int(d*SR); r=rng(seed); m=np.abs(lp(r.standard_normal(n),30)); return nrm(bp(r.standard_normal(n),1800,9000)*m/m.max())*ar(n,.03,.1)
def rope(d=.6,seed=0): return nrm(rip(d,seed,300,900))
def rumble(d=2.,seed=0): n=int(d*SR); return st(nrm(lp(pn(d,seed),120)+.3*bp(pn(d,seed+1),120,600))*ar(n,.2,.4),0,.004)
# ------------------------------------------------------------------ mix
def lvl(x): return 20*np.log10(np.sqrt((x**2).mean())+1e-9)
@njit(cache=True)
def _follow(x,a,r):
    y=np.empty_like(x); e=0.
    for i in range(len(x)): c=a if x[i]>e else r; e=c*e+(1-c)*x[i]; y[i]=e
    return y
def follow(x,a=.02,r=.25): return _follow(x,math.exp(-1/(a*SR)),math.exp(-1/(r*SR)))
def comp(x,th=-20.,ratio=3.,a=.006,r=.12,mk=0.):
    e=follow(np.abs(x if x.ndim==1 else x).reshape(len(x),-1).max(1),a,r); d=20*np.log10(e+1e-7); g=np.where(d>th,(th-d)*(1-1/ratio),0.)+mk; g=10**(g/20); return x*(g if x.ndim==1 else g[:,None])
@njit(cache=True)
def _lim(p,la,rel,c):
    n=len(p); g=np.ones(n); cur=1.
    for i in range(n-1,-1,-1):
        t=1. if p[i]<=c else c/p[i]
        cur=min(t,cur+(1.-cur)*la) if t>=cur else t
        g[i]=cur
    cur=1.
    for i in range(n): cur=min(g[i],cur+(1.-cur)*rel); g[i]=cur
    return g
def limiter(x,ceil=.89): p=np.abs(x).max(1); return x*_lim(p,1/(.004*SR),1/(.09*SR),ceil)[:,None]
def voice_chain(v):
    """leveler + presence + light compression"""
    v=hp(v,75); e=follow(np.abs(v),.4,1.2); a=e>.01; ref=np.median(e[a]); g=np.clip((ref/np.maximum(e,1e-3))**.35,.6,1.7); g=lp(g,3.,1); v=v*g; v=v+.16*hp(v,3200)+.08*bp(v,140,260); return comp(v,-19,2.6,.004,.12,3.)
def duck(m,v,depth=5.,a=.03,r=.35): e=follow(np.abs(v),.01,.15); k=np.clip(e/.06,0,1); k=follow(k,a,r); return m*(10**(-depth*k/20))[:,None]
