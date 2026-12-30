"""Extra sounds for the episodes D, E and F: flames, wings, engines, small voices of the crowd, water, space"""
import numpy as np, math
from snd import *
import snd as s
FORM=dict(a=((760,90,1.),(1250,110,.55),(2600,160,.28)),o=((480,80,1.),(860,90,.5),(2500,160,.16)),i=((330,70,1.),(2200,140,.5),(3000,180,.3)),e=((560,80,1.),(1800,130,.5),(2600,170,.28)),u=((340,70,1.),(760,90,.42),(2300,160,.10)))
def bpf(x,f,q): return _svf(x.astype(np.float64),np.full(len(x),float(f)),q,1)
from snd import _svf
def voc(f0,d,v='a',seed=0,f1=None,vib=.02,br=.10,att=.03,rel=.12,v2=None):
    """a small cartoon voice: vibrating source + two or three formants (used for distant screams, cheers, sighs)"""
    n=int(d*SR); t=np.arange(n)/SR; r=rng(seed); u=np.linspace(0,1,n); f=f0*((f1 or f0)/f0)**u*(1+vib*np.sin(2*np.pi*r.uniform(5.2,6.8)*t+r.uniform(0,6))*np.clip(t/.12,0,1))*(1+.006*lp(r.standard_normal(n),9)*6)
    x=osc(f,'saw')+br*r.standard_normal(n); x=lp(x,5200); q=FORM[v]; k=r.uniform(.96,1.10); y=sum(a*nrm(bpf(x,F*k,F/B)) for F,B,a in q)
    if v2: y=y*(1-u)+u*sum(a*nrm(bpf(x,F*k,F/B)) for F,B,a in FORM[v2])
    return nrm(y)*ar(n,att,rel)
def crowd(d,n=9,v='a',lo=190,hi=520,seed=0,up=1.05,sp=.18,wet=.18):
    """n little voices together"""
    r=rng(seed); return rev(mixat(d+.3,[(r.uniform(0,sp),voc((f:=lo*(hi/lo)**r.random()),d*r.uniform(.7,1.)-sp*.3,v if isinstance(v,str) and len(v)==1 else v[int(r.integers(0,len(v)))],seed*31+i,f*up*r.uniform(.92,1.08),.02,.12,.03,.18),r.uniform(.35,.8),r.uniform(-.8,.8)) for i in range(n)]),wet,1.0)
def scream(d=.9,seed=0,n=7): return crowd(d,n,'aaeo',300,780,seed,.72,.22)
def cheer(d=1.1,seed=0,n=10): return crowd(d,n,'eao',210,560,seed,1.22,.16)
def ooh(d=.8,seed=0,n=8): return crowd(d,n,'ou',170,420,seed,1.10,.12)
def sigh(d=.7,seed=0,n=1): return crowd(d,n,'o',180,300,seed,.62,.04)
def flame(d=1.2,seed=0,att=.05,rel=.35):
    """roar of a long flame, with crackles"""
    n=int(d*SR); r=rng(seed); x=lp(pn(d,seed),900)+.55*bp(pn(d,seed+1),700,4200); m=1+.45*lp(r.standard_normal(n),14)*9; y=nrm(x*np.clip(m,.35,1.8)); c=np.zeros(n)
    for _ in range(int(d*34)): i=int(r.uniform(0,n-400)); c[i:i+300]+=r.uniform(.2,1)*r.standard_normal(300)*np.exp(-np.arange(300)/r.uniform(15,60))
    return st(nrm(y+.35*hp(c,1500))*ar(n,att,rel),0,.006)
def flap(seed=0,d=.72): return mixat(d+.2,[(0,whoosh(d,70,520,.42,.8,seed,(-.2,.2)),.9),(d*.30,cloth(.30,seed),.35)])
def pant(d=1.,rate=4.2,seed=0):
    """a big puppy out of breath"""
    n=int(d*SR); t=np.arange(n)/SR; r=rng(seed); e=np.abs(np.sin(np.pi*rate*t))**2.2; x=bp(r.standard_normal(n),380,2300); g=np.where((t*rate).astype(int)%2==0,1.,.62); return nrm(x*e*g)*ar(n,.02,.06)
def moto(d=2.,f0=62,f1=96,seed=0,att=.08,rel=.25):
    """two-stroke scooter: pulses + rattle"""
    n=int(d*SR); u=np.linspace(0,1,n); r=rng(seed); f=f0*(f1/f0)**u*(1+.03*lp(r.standard_normal(n),6)*10); p=np.cumsum(f)/SR; q=(p%1.); e=np.exp(-q*7.)+.55*np.exp(-((p*.5)%1.)*9.); x=e*(.7+.5*r.standard_normal(n))+.6*osc(f,'saw'); y=lp(x,2600)-.6*lp(x,70); y=nrm(y+.5*bpf(x,430,2.5)+.35*bpf(x,1150,3.)); return nrm(np.tanh(1.5*y))*ar(n,att,rel)
def winch(d=1.2,f=86,seed=0): 
    n=int(d*SR); t=np.arange(n)/SR; r=rng(seed); x=sum(a*osc(np.full(n,f*k)*(1+.004*np.sin(2*np.pi*7*t))) for k,a in ((1,.8),(2,.7),(3,.5),(5,.35),(8,.2))); c=np.zeros(n)
    for i in range(int(d*11)): j=int(i/11*SR); m=min(n-j,len(tick(1500,i))); c[j:j+m]+=tick(1500+90*(i%3),i)[:m]*.5
    return nrm(x+.35*bp(r.standard_normal(n),300,1800)+c)*ar(n,.05,.12)
def crunch(d=.32,seed=0,k=1.): r=rng(seed); return mixat(d+.25,[(0,thud(74,.35,.9,seed),.7*k)]+[(r.uniform(0,d*.7),rip(r.uniform(.05,.11),seed+i,500,2100),r.uniform(.25,.6)) for i in range(6)])
def skid(d=.8,seed=0,f=900): n=int(d*SR); t=np.arange(n)/SR; r=rng(seed); g=f*(1+.05*np.sin(2*np.pi*23*t)+.10*lp(r.standard_normal(n),12)*8); return nrm(.6*osc(g,'saw')+.35*osc(g*1.51)+.4*bp(r.standard_normal(n),900,3800))*ar(n,.03,.14)
def creak(d=.8,f0=180,f1=320,seed=0):
    n=int(d*SR); u=np.linspace(0,1,n); r=rng(seed); f=f0*(f1/f0)**u*(1+.05*lp(r.standard_normal(n),7)*8); rate=np.cumsum(f*.16)/SR; e=np.exp(-(rate%1.)*5.); x=(osc(f,'saw')+.4*osc(f*2.7,'saw'))*e; return nrm(bp(x,220,3400))*ar(n,.05,.12)
def jingle(d=.5,seed=0,n=5): r=rng(seed); return mixat(d+.4,[(i*d/n+r.uniform(0,.03),metal(r.uniform(2300,3600),.35,seed+i),r.uniform(.25,.6)) for i in range(n)])
def chatter(d=1.,rate=19,seed=0): r=rng(seed); return mixat(d+.15,[(i/rate+r.uniform(0,.008),wood(r.uniform(900,1300),.10,seed+i),r.uniform(.45,.9)) for i in range(int(d*rate))])
def heart(seed=0): return mixat(.5,[(0,thud(58,.28,.8,seed),1.),(.17,thud(52,.26,.7,seed+1),.7)])
def giantstep(seed=0): return mixat(2.2,[(0,boom(1.9,34,seed),1.),(.05,crash(.7,6,seed,.7),.18)])
def far(x,wet=.6,f=2600,d=2.2): return rev(lp(st(x),f),wet,d,3800)
def echo(x,dt=.17,k=(.5,.28,.14),lo=500,hi=3400):
    x=bp(x,lo,hi) if x.ndim==1 else x; return mixat(len(x)/SR+dt*len(k)+.6,[(dt*(i+1),x,g,(-.4,.4)[i%2]) for i,g in enumerate(k)])
def wetonly(x,wet=.9,d=2.2,lo=4200): 
    """only the reverberation of a voice extract"""
    y=rev(x,wet,d,lo); q=st(x); y[:len(q)]-=q; return y
def gullcry(seed=0,n=4):
    r=rng(seed); it=[]; t=0
    for i in range(n): it.append((t,slide(r.uniform(1500,1750),r.uniform(880,1020),.20,18.,seed+i,.5),.6)); t+=r.uniform(.19,.27)
    return rev(mixat(t+.4,it),.25,1.2,5000)
def whale(d=2.2,f0=92,f1=150,seed=0,v='o',v2='u'): return rev(voc(f0,d,v,seed,f1,.03,.05,.25,.5,v2),.6,2.6,2600)
def under(d=3.,seed=0):
    """soft rumble of the deep water"""
    n=int(d*SR); return st(nrm(lp(pn(d,seed),260)+.25*bp(pn(d,seed+3),260,900)*(.5+.5*np.sin(2*np.pi*.35*np.arange(n)/SR)))*ar(n,min(.4,d/4),min(.5,d/4)),0,.007)
def ring(d=1.,f=(1318.5,1661.2),rate=22,seed=0):
    """old telephone"""
    n=int(d*SR); t=np.arange(n)/SR; e=(np.sin(2*np.pi*rate*t)>0)*1.; e=lp(e,140); return nrm(sum(osc(np.full(n,g))+.4*osc(np.full(n,g*2.76)) for g in f)*e)*ar(n,.004,.08)
