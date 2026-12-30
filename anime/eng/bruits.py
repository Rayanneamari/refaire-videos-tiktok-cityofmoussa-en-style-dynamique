"""Bruitages partagés (repris du duel) et bruitages de l'épisode 2 : tout est synthétisé."""
from son import *
def crepite(d,dens=26,seed=0,g=1.):
    """petits craquements de braise"""
    r=rng(seed); n=int(d*SR); y=np.zeros((n+SR//4,2))
    for _ in range(int(d*dens)):
        i=int(r.uniform(0,d)*SR); k=int(r.uniform(.002,.012)*SR); x=bp(r.standard_normal(k+400),r.uniform(900,2200),r.uniform(3500,9000))*np.exp(-np.arange(k+400)/(k*.6)); y[i:i+len(x)]+=pan2(x,r.uniform(-.7,.7))[:len(y)-i]*r.uniform(.15,1)**2
    return y/max(1e-6,np.abs(y).max())*g
def brasier(d,seed=0,att=.03,rel=.3):
    """flamme large : souffle grave, ronflement, craquements"""
    n=int(d*SR); L=[]
    for c in (0,1): r=rng(seed+c); m=.65+.35*lp(r.standard_normal(n),9)*12; L.append(lp(pn(d,seed+7+c),420)*1.6*np.clip(m,.2,1.6)+.35*bp(r.standard_normal(n),500,2600)*np.clip(m,.2,1.6)*.5)
    y=np.stack(L,1); y=y/np.abs(y).max()*ar(n,att,rel)[:,None]; c=crepite(d,34,seed+3)[:n]; y[:len(c)]+=.35*c; return y/np.abs(y).max()
def embrase(d=1.1,seed=0):
    """« fwoumf » : le feu prend d'un coup"""
    n=int(d*SR); t=np.arange(n)/SR; b=osc(70*np.exp(-t/.12)+38)*np.exp(-t/.22); w=svf(pn(d,seed),300+3600*np.exp(-t/.10),.8,0)*np.exp(-t/.26); return st(nrm(np.tanh(1.4*b)*.8+w*1.3)*np.clip(t/.012,0,1))+.5*brasier(d,seed+1,.05,.5)
def frotte(d,seed=0,f0=1500,f1=2600,att=.03,rel=.08):
    """métal contre métal, ou lame sur la pierre : gerbe d'étincelles"""
    n=int(d*SR); r=rng(seed); m=np.clip(.5+.5*lp(r.standard_normal(n),60)*7,.1,1.6); x=hp(r.standard_normal(n),3200)*m*.7; f=f0*(f1/f0)**np.linspace(0,1,n)*(1+.012*lp(r.standard_normal(n),35)*8); x=x+.28*svf(osc(f,'saw')+.6*osc(f*1.51,'saw')+.4*osc(f*2.72,'saw'),f*1.6,2.5,1)*m; return pan2(nrm(x)*ar(n,att,rel),.1)
def ting(seed=0): return rev(mixat(2.4,[(0,modal([2637,2637*2.756,2637*5.404,2641],[1.15,.42,.16,.9],[1,.34,.16,.5],2.3,seed,.10,(5000,14000),.0015),1.),(0,modal([1318],[.5],[1],1.2,seed,.05),.25)]),.30,2.2)
def inspire(d=.45,seed=0): n=int(d*SR); u=np.linspace(0,1,n); return st(nrm(svf(pn(d,seed),500+2600*u**1.6,1.3,1)*u**1.8*(1-ss_(.94,1,u))))
def ss_(a,b,x): x=np.clip((x-a)/(b-a),0,1); return x*x*(3-2*x)
def tempete(d=1.,seed=0): n=int(d*SR); u=np.arange(n)/SR; f=700+2600*np.exp(-((u-.10)/.16)**2)+300*np.sin(2*np.pi*3.1*u); L=[svf(pn(d,seed+c),np.clip(f*(1+.15*c),200,9000),.9,0)+.5*svf(pn(d,seed+5+c),np.clip(f*.35,90,2000),1.4,1) for c in (0,1)]; y=np.stack(L,1); return y/np.abs(y).max()*(np.clip(u/.03,0,1)*np.exp(-np.maximum(0,u-.30)/.30))[:,None]
def goutte_(seed=0): r=rng(seed); return rev(st(bub(r.uniform(900,1500),.05)),.35,1.4)

# ---------------------------------------------------------------- combat 1
def survol(d=1.1,seed=0,pk=.45):
    """une masse énorme passe au-dessus : grondement, vent, bois qui craque ; la hauteur baisse au passage"""
    n=int(d*SR); u=np.arange(n)/n; k=u/pk; env=np.where(u<pk,np.clip(k,0,1)**2.2,np.exp(-(u-pk)/.22)); f=np.where(u<pk,1.,1.-.42*np.clip((u-pk)/.18,0,1)); L=[]
    for c in (0,1): r=pn(d,seed+c); L.append(1.5*svf(r,np.clip(170*f+260*env,60,2000),.9,0)+.8*svf(pn(d,seed+5+c),np.clip(900*f+1500*env,200,7000),1.1,1)+.55*np.tanh(2*osc(46*f+2*np.sin(2*np.pi*7*u*d))))
    y=np.stack(L,1); y=y/np.abs(y).max()*env[:,None]; b=mixat(d+.3,[(d*q,creak(.30,90+30*i,170+40*i,seed+i),.30) for i,q in enumerate((.08,.30,.46,.62)) if d*q+.3<d+.3])[:n]; y[:len(b)]+=b*(.35+.65*env[:len(b),None]); return y/np.abs(y).max()
def debris(d=1.3,seed=0,n=34,bois=.6):
    """morceaux de maison qui retombent : bois, tuiles, vitres, chaudrons"""
    r=rng(seed); L=[]
    for i in range(n):
        t=d*r.random()**1.35; k=(1-.65*t/d)*r.uniform(.25,1.); p=r.uniform(-.8,.8); q=r.random()
        L.append((t,wood(r.uniform(180,620),r.uniform(.08,.22),seed+i) if q<bois else (glass(r.uniform(1800,5200),.22,seed+i) if q<bois+.2 else thud(r.uniform(70,150),.22,.8,seed+i)),k*(.75 if q<bois else .40),p))
    return mixat(d+.8,L)
def explosion(seed=0,k=1.):
    """la maison éclate : claquement, sous-basse, boule de feu, gerbe de bois et de verre"""
    n=int(.09*SR); c=hp(rng(seed).standard_normal(n),900)*np.exp(-np.arange(n)/SR/.016); return mixat(2.9,[(0,c,.70*k),(0,impact(seed,1.15),.95*k),(.01,boom(2.4,34,seed),.70*k),(.02,embrase(1.7,seed+1),.75*k),(.03,crash(1.2,26,seed+2,.9),.42*k),(.05,brasier(1.9,seed+3,.03,1.),.34*k)])*.45
def elec(d=1.,seed=0,niv=None):
    """courant qui grésille : ronflement haché, étincelles ; niv(u) enveloppe"""
    n=int(d*SR); u=np.arange(n)/n; r=rng(seed); g=np.ones(n) if niv is None else np.clip(niv(u),0,2); h=np.clip(lp(r.standard_normal(n),70)*16,-1,1)*.5+.5; b=np.sign(osc(100+4*np.sin(2*np.pi*3*u*d)))*.35+osc(np.full(n,201.),'saw')*.3; L=[]
    for c in (0,1): L.append(hp(b*h,140)*.8+bp(rng(seed+c+1).standard_normal(n),1800,7000)*h**3*.55)
    y=np.stack(L,1); y=y/np.abs(y).max()*g[:,None]; e=crepite(d,60,seed+9)[:n]; y[:len(e)]+=.7*e*g[:len(e),None]; return y/max(1e-6,np.abs(y).max())
def eclair_son(seed=0,k=1.,loin=0.):
    """coup de foudre : déchirure sèche, claquement, grondement qui roule"""
    d=.16; n=int(d*SR); t=np.arange(n)/SR; r=rng(seed); dech=hp(r.standard_normal(n),1500)*(np.clip(t/.05,0,1)**2)*(.4+.6*(lp(r.standard_normal(n),260)*14>0)); m=int(.14*SR); cl_=np.tanh(3*hp(r.standard_normal(m),500)*np.exp(-np.arange(m)/SR/.022)); ro=lp(pn(2.2,seed+2),160)*(1+.8*np.clip(lp(rng(seed+3).standard_normal(int(2.2*SR)),4)*40,-1,1)); ro=nrm(ro)*np.exp(-np.arange(int(2.2*SR))/SR/.75)
    return mixat(2.6,[(0,dech,.34*k*(1-loin)),(.10,cl_,.95*k*(1-.6*loin)),(.10,boom(1.6,48,seed),.62*k),(.12,ro,.50*k),(.10,zap(.32,5200,240,seed),.20*k*(1-loin))])
def poele(seed=0):
    """CLANG : cône d'acier contre fond de poêle en fonte, longue résonance qui bat"""
    a=modal([412,1018,1386,2210,3140,4480,415.5],[1.7,1.2,.95,.62,.40,.22,1.6],[1,.62,.5,.36,.24,.14,.8],3.0,seed,.34,(1500,14000),.002); b=modal([655,1720,2890],[.8,.5,.3],[.6,.4,.25],1.6,seed+1,.2,(2500,12000),.0015); return rev(mixat(3.4,[(0,a,1.),(0,b,.45),(0,thud(120,.22,.9,seed),.65),(0,impact(seed,.55),.45)]),.26,2.0)
def pas_eau(seed=0,k=1.): return mixat(.6,[(0,thud(78,.20,.8,seed),.6*k),(.005,splash(.42,seed),.55*k),(.01,wood(300,.08,seed),.15*k)])
def rafale_s(d=.6,seed=0,k=1.):
    """long souffle : inspiration coupée, jet d'air large"""
    return tempete(max(d,.5)+.4,seed)*k
# ---------------------------------------------------------------- épisode 2
def eboulis(d=.6,seed=0,dens=70,lo=300,hi=2600):
    """de la suie qui dégringole : petits paquets mous"""
    r=rng(seed); n=int(d*SR); y=np.zeros((n+SR//3,2))
    for _ in range(int(d*dens)):
        u=r.uniform(0,1)**1.3; i=int(u*d*SR); k=int(r.uniform(.006,.05)*SR); x=bp(r.standard_normal(k+600),lo*r.uniform(.7,1.4),hi*r.uniform(.5,1.2))*np.exp(-np.arange(k+600)/(k*.5)); y[i:i+len(x)]+=pan2(x,r.uniform(-.6,.6))[:len(y)-i]*r.uniform(.1,1)**2
    return y/max(1e-6,np.abs(y).max())
def pouf(d=1.6,seed=0,k=1.):
    """explosion de suie : un coup sourd, puis un énorme nuage mou"""
    n=int(d*SR); t=np.arange(n)/SR; b=osc(64*np.exp(-t/.16)+30)*np.exp(-t/.34); L=[]
    for c in (0,1): L.append(svf(pn(d,seed+c),180+2300*np.exp(-t/.13),.7,0)*np.exp(-t/.42)*np.clip(t/.006,0,1))
    y=st(np.tanh(1.7*b))*.85*k+nrm(np.stack(L,1))*1.05*k; e=eboulis(d-.34,seed+3,60)[:n]; y[:len(e)]+=.30*e; return y
def helice(d,f0,f1,seed=0,pal=2,p=(0,0)):
    """la bougie qui tourne : « vouh vouh vouh » de feu, f en tours par seconde"""
    n=int(d*SR); f=np.linspace(f0,f1,n); ph=np.cumsum(f)/SR*pal; m=(.5+.5*np.cos(2*np.pi*ph))**2.2; w=np.stack([svf(pn(d,seed+c),260+1900*m+f*30,1.1,0) for c in (0,1)],1); y=w*(.12+m)[:,None]; q=np.linspace(p[0],p[1],n); y=y*np.stack([np.sqrt(np.clip(.5-.5*q,0,1)),np.sqrt(np.clip(.5+.5*q,0,1))],1)*1.41; return y/np.abs(y).max()*ar(n,.03,.06)[:,None]
def allume(seed=0,f=1.):
    """une mèche qui prend : petit « fwip »"""
    d=.42; n=int(d*SR); t=np.arange(n)/SR; return st(nrm(svf(pn(d,seed),500*f+4200*f*np.exp(-t/.05),1.2,1)*np.exp(-t/.10)*np.clip(t/.008,0,1)))*.9+.30*brasier(d,seed+2,.05,.3)
def tuile(seed=0): r=rng(seed); return rev(st(modal([r.uniform(760,920),r.uniform(1450,1700),r.uniform(2500,2900)],[.05,.035,.02],[1,.6,.4],.25,seed,.4,(1200,6000),.002)),.12,.8)
def bois(seed=0,f=420.): return st(modal([f,f*2.71,f*5.1],[.06,.035,.02],[1,.5,.25],.3,seed,.35,(700,4500),.002))
def glisse(d=.4,seed=0,f=900.):
    """semelles qui crissent"""
    n=int(d*SR); r=rng(seed); fr=f*(1+.25*np.linspace(0,1,n))*(1+.05*lp(r.standard_normal(n),45)*9); x=bp(osc(fr,'saw')*np.clip(lp(r.standard_normal(n),70)*9+.6,0,1.5),f*.8,f*4.5)+.35*bp(r.standard_normal(n),1500,6000); return st(nrm(x)*ar(n,.02,.12))
def sifflet(f0,f1,d,seed=0,vib=.0):
    """sifflet à coulisse"""
    n=int(d*SR); u=np.linspace(0,1,n); f=f0*(f1/f0)**(u**1.15)*(1+vib*np.sin(2*np.pi*7*u*d)); x=osc(f)+.12*osc(2*f)+.05*rng(seed).standard_normal(n); return st(nrm(x)*ar(n,.03,.10))
def toussote(seed=0,d=.20):
    """« keuf » étouffé : un petit nuage sort de la bouche"""
    n=int(d*SR); t=np.arange(n)/SR; r=rng(seed); x=r.standard_normal(n); y=bp(x,520,900)+.8*bp(x,1250,1750)+.25*bp(x,2600,3600); return st(nrm(y*np.exp(-t/.045)*np.clip(t/.004,0,1)+.10*osc(170*np.exp(-t/.3))*np.exp(-t/.05)))
