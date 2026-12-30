"""Son de la scène d'essai de l'épisode 2 (n10 à n14) : musique (la gigue de Suie), bruitages, voix si elles sont arrivées. Sortie : out/e2.wav + mesures"""
import sys,os; sys.path[:0]=['/home/user/anime/eng','/home/user/anime/shots']
from bruits import *
from essai2 import *
S={}; t_=0.
for n_,d_ in E2: S[n_]=t_; t_+=XE(n_).dur
FIN=t_; T=lambda p,t=0.: S[p]+t; w=lambda l,*a,**k: S[LE[l][0]]+XE(LE[l][0]).w(l,*a,**k)
M=Piste(FIN+2.5); E=Piste(FIN+2.5)
A0=T('n10',2.28); IMP=T('n14',1.58); NB=int(round((IMP-A0)/.40)); q_=(IMP-A0)/NB; cr=q_/3; B=lambda b,c=0: A0+b*q_+c*cr            # q_ : noire pointée ; cr : croche
# ================================================================ bruitages
# n10 : le feu tranquille, un peu de suie tombe, la cheminée explose, le noir, deux flammes s'ouvrent comme des yeux
E.add(0,brasier(.70,1,.02,.04),.34); E.add(0,crepite(.62,34,2),.24); E.add(T('n10',.10),eboulis(.45,3,46),.30); E.add(T('n10',.30),riser(.32,90,900,4),.22); E.add(T('n10',.62),pouf(1.9,5,1.),1.0); E.add(T('n10',.62),impact(1,.9),.72); E.add(T('n10',.70),eboulis(1.3,6,60),.34)
for j,(t,f,p) in enumerate(((.86,2200,.5),(.93,1700,-.4),(1.02,2600,.2),(1.16,1900,-.6))): E.add(T('n10',t),bois(10+j,f*.4),.12,p)
E.add(T('n10',1.40),allume(11,.9),.55,-.35); E.add(T('n10',1.68),allume(12,1.15),.55,.35); E.add(T('n10',1.45),brasier(.86,13,.1,.1),.16); [E.add(T('n10',2.06)+k*.10,bois(20+k,980),.20) for k in (0,1)]
E.add(T('n10',2.24),helice(.98,3.2,1.2,14,2,(-.4,.4)),.42); E.add(T('n10',2.28),embrase(1.,15),.55); E.add(T('n10',2.28),impact(2,.7),.55); E.add(T('n10',2.29),frotte(.5,16,3200,2100,.01,.3),.12); E.add(T('n10',2.30),crepite(.9,60,17),.22); E.add(T('n10',2.50),footstep(1),.40); E.add(T('n10',2.52),bois(24,300),.26,-.5)
# n11 : le doigt vers la porte, le pouce vers la cheminée, la brosse tape le linteau, un clin d'œil
tp,te,tc=w('u01','porte'),w('u01','Et'),w('u01','cheminée'); E.add(T('n11',0),brasier(2.85,30,.05,.1),.10); E.add(tp-.10,fouet(.20,31,(-.1,.7)),.24); E.add(te-.05,fouet(.22,32,(.6,-.1)),.22); [E.add(tc+.22+k*.13,bois(33+k,360-40*k),.44) for k in (0,1)]; E.add(tc+.24,eboulis(.7,35,34),.18); E.add(w('u01',end=True)+.42,ting(36),.20)
# n12 : tous noirs de suie, un petit nuage sort de la bouche, elle dérape, on monte à la bougie
ts,t2,td=w('e07','Suie')-.10,w('e07','Elle',n=1),w('e07','par'); E.add(T('n12',.02),toussote(40),.55); E.add(T('n12',.04),eboulis(.5,41,40),.14); E.add(ts-.10,glisse(.42,42,820),.28,.3); E.add(ts-.12,fouet(.30,43,(.9,-.1)),.42); E.add(ts,helice(.8,4.,1.5,44,2,(.6,0)),.30); E.add(ts+.10,thud(120,.16,.7,45),.40,.1); E.add(t2,helice(td-t2+.05,1.1,2.4,46,2),.20); E.add(td-.02,helice(T('n13')-td+.08,2.4,5.6,47,2),.46); E.add(td+.1,brasier(T('n13')-td,48,.2,.1),.30); E.add(td+.05,riser(max(.3,T('n13')-td-.05),300,2600,49),.10)
# n13 : elle fait le tour de la salle, salto, tête en bas au lustre, une des deux flammes s'éteint
X13=XE('n13'); ta=X13.w('u02'); tj=X13.w('u02','Je',n=1); tf=X13.w('u02',end=True); t0=ta+.30; tA=max(t0+1.0,tj-.16); T3=lambda t: T('n13',t)
E.add(T3(t0-.20),glisse(.22,60,1100),.20); E.add(T3(t0),embrase(.7,61),.45); E.add(T3(t0),helice(tA-t0+.1,5.,8.,62,2,(-.9,.9)),.52); E.add(T3(t0-.02),fouet(.34,63,(-.9,.6)),.62)
for j in range(9):
    t=t0+.06+j*(tA-t0-.34)/9; E.add(T3(t),footstep(70+j),.44,.8*math.sin(j*.75)); E.add(T3(t),bois(80+j,240),.12,.8*math.sin(j*.75))
for j,(u,f) in enumerate(((.28,1500),(.50,1900),(.70,1300))): E.add(T3(t0+(tA-t0)*u),bub(f,.05),.10,(.5,-.5,.2)[j]); E.add(T3(t0+(tA-t0)*u),bois(90+j,f*.5),.13,(.5,-.5,.2)[j])
E.add(T3(tA-.32),fouet(.38,64,(.3,-.3)),.70); E.add(T3(tA),clank(65),.42); E.add(T3(tA),metal(210,1.4,66),.20); E.add(T3(tA+.05),creak(.7,66,140,67),.16); E.add(T3(tA+.75),creak(.6,68,120,69),.10); [E.add(T3(tA+.03+.11*k),clank(50+k),.09,(-.5,.5)[k%2]) for k in range(4)]
E.add(T3(tf),souffle(.24,68,400,2600,.3),.34); E.add(T3(tf+.02),nrm(lp(allume(69,.6)[:,0],1500)),.24,.4); E.add(T3(tf+.44),allume(71,1.2),.50,.4); E.add(T('n13',X13.dur-.30),riser(.32,200,3800,72),.20)
# n14 : le faîte, la souche, l'envol dans le souffle, le bouclier de feu, le coup, le chapeau en accordéon
R=lambda t: T('n14',t); E.add(R(0),wind(3.4,240,900,100),.16); E.add(R(0),fouet(.30,101,(-.8,.2)),.50); E.add(R(0),helice(.66,4.,5.5,102,2,(-.5,.1)),.40)
for j,t in enumerate((.04,.15,.26,.37)): E.add(R(t),tuile(103+j),.30,-.3+.15*j); E.add(R(t),footstep(110+j),.34,-.3+.15*j)
E.add(R(.42),thud(110,.16,.9,120),.45); E.add(R(.43),frotte(.12,121,1500,900),.08); E.add(R(.56),bois(122,200),.40); E.add(R(.58),fouet(.44,123,(-.2,.5)),.66); E.add(R(.30),inspire(.32,124),.34,.5)
E.add(R(.62),tempete(1.0,125),.80); E.add(R(.62),souffle(1.,126,300,2400,.3),.40); E.add(R(.62),helice(.92,9.,13.,127,2,(-.1,.1)),.62); E.add(R(.60),embrase(1.,128),.55); E.add(R(.74),frotte(.66,129,2600,3400,.05,.10),.12); E.add(R(.80),crepite(.7,80,130),.24)
E.add(R(1.30),fouet(.30,131,(-.6,.3)),.95); E.add(IMP,impact(3,1.15),1.0); E.add(IMP,cling(132),.52,.1); E.add(IMP,modal([196,392*1.02,655,1010,1490],[1.1,.8,.5,.3,.2],[1,.8,.6,.4,.3],1.8,133,.2,(400,5000),.002),.40); E.add(IMP+.01,crepite(.9,80,134),.24)
E.add(IMP+.05,accordeon([392,415,523],.16,135,.9),.30,.15); E.add(IMP+.20,accordeon([330,349,440],.13,136,.8),.24,.15); E.add(IMP+.32,accordeon([277,294,370],.34,137,.6),.24,.15)
E.add(IMP+.10,fouet(.42,138,(.5,-.3)),.62); E.add(IMP+.12,helice(.50,5.,3.,139,2,(.3,0)),.34); E.add(R(2.08),thud(84,.3,1.2,140),.70); E.add(R(2.08),tuile(141),.44); E.add(R(2.10),eboulis(.4,142,40,900,4200),.16); E.add(R(2.20),helice(1.1,2.2,1.0,143,2),.20); E.add(R(2.44),sifflet(1500,420,.78,144,.004),.15,.5); E.add(R(3.24),lp(thud(60,.3,1.,145),500),.36,.4); E.add(R(3.26),clank(146),.12,.4)
# ================================================================ musique : la gigue de Suie (mi dorien, 6/8)
ch=lambda s_: F_(s_); M.add(0,accordeon(ch('E3 B3'),.60,1,.35),.10); M.add(0,cordes(ch('E2 B2 E3'),.66,.05,.05,.3,2),.12); M.add(T('n10',.78),bourdon(41.2,1.5,3,.35),.26); M.add(T('n10',1.40),boite(N('E5'),4),.26,-.3); M.add(T('n10',1.68),boite(N('B5'),5),.26,.3); [M.add(T('n10',2.06)+k*.10,pizz(N('B4'),6+k),.24) for k in (0,1)]
AIR=['E5 - B4 E5 F#5 G5','F#5 - D5 A4 - D5','E5 G5 B5 A5 G5 F#5','G5 E5 - B4 D5 D#5','E5 - B4 E5 F#5 G5','A5 - F#5 D5 - F#5','G5 F#5 E5 D5 C#5 B4','E5 - E5 E5 - -']; HARM=['E3 G3 B3','D3 F#3 A3','E3 G3 B3','B2 D#3 F#3','E3 G3 B3','D3 F#3 A3','A2 C#3 E3','E3 G3 B3']; BAS=['E2','D2','E2','B1','E2','D2','A1','E2']
def mesure_(k,epi=0.,air=True,g=1.):
    """une mesure (deux temps) de la gigue ; epi 0 = crêperie, 1 = toits (orchestre)"""
    i=k%8; t=B(2*k); L=AIR[i].split(); H=ch(HARM[i])
    for c,x in enumerate(L):
        if air and x!='-':
            f=N(x); l=1
            while c+l<6 and L[c+l]=='-': l+=1
            M.add(t+c*cr,accordeon([f,f/2],cr*l*.92,k*7+c,.75),(.20-.05*epi)*g,-.1); M.add(t+c*cr,spic([f],k*5+c),(.10+.10*epi)*g); 
            if epi: M.add(t+c*cr,cuivres([f/2,f/4],cr*l*.95,k*3+c,1.05,.012),.20*epi*g)
    for b in (0,1):
        tb=t+b*3*cr; M.add(tb,taiko((58,70)[b],1.,k*2+b),(.30+.22*epi)*g); M.add(tb,cordes([N(BAS[i])*(1 if b==0 or i in (3,) else 1.5)],cr*2.2,.01,.08,.75,k*4+b),(.17+.06*epi)*g); M.add(tb+2*cr,caisse(k*2+b,.8),(.10+.10*epi)*g)
        for c in (1,2): M.add(tb+c*cr,accordeon(H,cr*.55,k*9+b*3+c,.45),.085*g,.25); M.add(tb+c*cr,tic(k*6+b*3+c),.07*g,.4)
    if epi: M.add(t,cordes([2*x for x in H],q_*2*.98,.02,.08,.9,k+60),.18*epi*g); M.add(t,choeur([2*x for x in H],q_*2,'a',k+70,.05,.10,None,3),.17*epi*g); M.add(t,grosse(k),.30*epi*g)
NM=NB//2; EP=NM-2                                                       # deux dernières mesures : tout l'orchestre
M.add(A0,cuivres(ch('E2 E3 B3 E4 G4'),.62,8,1.05,.012),.34); M.add(A0,grosse(4),.60); M.add(A0,cymb(1.8,5),.18)
for k in range(NM): mesure_(k,1. if k>=EP else 0.,True,1. if k>=1 else .85)
M.add(B(2*EP)-.62,gonfle(.62,9),.26); M.add(B(2*EP),cymb(2.,10),.26); M.add(B(2*EP),cuivres(ch('E2 E3 G3 B3 E4'),q_*1.4,11,1.1,.012),.32)
M.coupe(IMP-.045,IMP-.004,.03,0.); M.coupe(IMP+.30,R(2.06),.10,0.); M.add(IMP,cuivres(ch('E2 E3 B3 E4 G#4 B4'),.52,12,1.2,.01),.46); M.add(IMP,grosse(13),.85); M.add(IMP,cymb(1.6,14),.26)
z=R(2.08); M.add(z,cuivres(ch('E2 E3 G#3 B3 E4 G#4'),1.02,15,1.1,.012),.44); M.add(z,choeur(ch('E3 B3 E4 G#4'),1.15,'a',16,.04,.35),.32); M.add(z,cordes(ch('E3 B3 E4 G#4 E5'),1.15,.02,.35,.9,17),.26); M.add(z,grosse(18),.60); [M.add(z+cr*(3+j),accordeon([N(x),N(x)/2],cr*.9,30+j,.8),.20) for j,x in enumerate(('B5','A5','G#5','F#5'))]; [M.add(z+cr*(3+j),taiko(74-4*j,.8,40+j),.26) for j in range(4)]; M.add(z+cr*7,accordeon(ch('E4 G#4 B4 E5'),.24,50,.8),.26); M.add(z+cr*7,cuivres(ch('E2 E3 B3 E4'),.26,51,1.1,.01),.36); M.add(z+cr*7,grosse(52),.6); M.add(z+cr*7,pizz(N('E5'),53),.2)
VOIX='/home/user/anime/audio/voix_e2.wav'; V=None
if os.path.exists(VOIX):
    import soundfile as sf; V,_=sf.read(VOIX)
for l,(p,_,q,_t) in LE.items(): M.duck(w(l)-.05,.42,max(.4,w(l,end=True)-w(l)+.12)) if V is not None else None
if __name__=='__main__':
    print('gigue : %d temps de %.3f s (%.0f/min), coup à %.2f s'%(NB,q_,60/q_,IMP)); M.rev(.18,1.5,6500); E.rev(.10,1.1,7000); y=M.y*.90+E.y; n=int((FIN+.80)*SR); y=y[:n]
    if V is not None: v=V[:n] if V.ndim==2 else np.stack([V[:n]]*2,1); y[:len(v)]+=v*1.0
    f=int(.55*SR); y[-f:]*=np.linspace(1,0,f)[:,None]**1.4; I,pk=maitre(y,'/home/user/anime/out/e2.wav',-14.); z=np.abs(y).max(1)
    print('durée %.2f s ; sonie %.1f LUFS ; crête %.1f dBFS ; voix : %s'%(n/SR,I,pk,'oui' if V is not None else 'NON')); import soundfile as sf; q,_=sf.read('/home/user/anime/out/e2.wav')
    print('niveau par plan : '+' '.join('%s %.0f'%(p,20*math.log10(np.sqrt((q[int(S[p]*SR):int((S[p]+XE(p).dur)*SR)]**2).mean())+1e-9)) for p,d in E2)); k=int(.05*SR); r_=np.sqrt((q[:len(q)//k*k].reshape(-1,k,2)**2).mean((1,2))); print('niveau toutes les 0,25 s : '+' '.join('%d'%(20*math.log10(r_[i:i+5].max()+1e-6)) for i in range(0,len(r_),5)))
