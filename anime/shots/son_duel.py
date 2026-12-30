"""Son du duel : musique et bruitages synthétisés, calés sur les instants clés de duel.py. Sortie : out/duel.wav + mesures"""
import sys,re; sys.path[:0]=['/home/user/anime/eng']
from son import *
DM=eval(re.search(r"^DM=(\[.*?\])",open('/home/user/anime/shots/duel.py').read(),re.M|re.S).group(1)); S={}; t_=0.
for n,d in DM: S[n]=t_; t_+=round(d*30)/30
FIN=t_; T=lambda p,t: S[p]+t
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
M=Piste(FIN+2.2); E=Piste(FIN+2.2)
def choc(t,k=1.,seed=0,metal_=True,acc=None,duck_=.5):
    """un coup d'armes : choc sourd, métal, éclats ; la musique s'écarte un instant"""
    M.duck(t-.01,duck_,.22); E.add(t,impact(seed,k),.62*k)
    if metal_: E.add(t,cling(seed),.55*k,.1); E.add(t+.004,ting(seed+3),.10*k)
    E.add(t,crepite(.7,70,seed),.22*k); E.add(t+.02,frotte(.16,seed,1900,1300),.16*k)
    if acc: M.add(t,cuivres(F_(acc),.55,seed,1.15,.012),.42*k); M.add(t,cordes(F_(acc),.45,.01,.25,.9,seed),.22*k)
# ================================================================ bruitages
# f1 : une braise, le feu prend, les yeux s'ouvrent, la plume s'envole
E.add(0,crepite(.6,20,1),.30); E.add(T('f1',.02),coeur(1),.80); E.add(T('f1',.20),riser(.24,300,2600,1),.16); E.add(T('f1',.44),embrase(1.2,2),.62); E.add(T('f1',.62),glace(.5,3),.12); E.add(T('f1',.60),taiko(52,1.2,1),.55); E.add(T('f1',.62),brasier(.9,4,.05,.2),.26); E.add(T('f1',1.00),fouet(.42,5,(-.1,.5)),.55); E.add(T('f1',1.02),embrase(.6,6),.30)
# f2 : la lame s'abat, l'eau gicle
E.add(T('f2',.02),fouet(.34,7,(.7,-.4)),.60); E.add(T('f2',.20),fouet(.28,8,(-.7,.5)),.85); E.add(T('f2',.22),embrase(.9,9),.55); E.add(T('f2',.47),impact(2,1.15),.85); E.add(T('f2',.47),splash(.9,2),.42); E.add(T('f2',.48),brasier(1.25,10,.02,.35),.40); E.add(T('f2',.49),crash(.7,8,3,.5),.14)
# f3 : l'éteignoir tourne, frappe le sol ; les yeux s'allument
for j,t in enumerate((.00,.13,.27)): E.add(T('f3',t),fouet(.22,20+j,(-.8+.5*j,.8-.4*j)),.55)
E.add(T('f3',0),souffle(.9,21,240,1500,.35),.34); E.add(T('f3',.50),thud(58,.6,1.3,4),.75); E.add(T('f3',.50),metal(330,1.3,5),.26); E.add(T('f3',.50),splash(.6,6),.24); E.add(T('f3',.52),rev(metal(660,1.,7),.5,2.),.16); E.add(T('f3',.62),gonfle(.26,8),.16); E.add(T('f3',.86),glace(.8,9),.26); E.add(T('f3',.86),zap(.35,3200,900,3),.05); E.add(T('f3',.84),thud(44,.9,1.4,9),.55)
# f4 : il s'élance, la pointe laboure les pavés
E.add(T('f4',.12),frotte(.84,30,900,2300,.05,.05),.30); E.add(T('f4',.30),impact(4,.55),.50); E.add(T('f4',.29),embrase(.8,31),.42); E.add(T('f4',.0),brasier(1.1,32,.02,.05),.34)
for j,t in enumerate((.32,.46,.59,.72,.84,.96)): E.add(T('f4',t),footstep(j),.50+.04*j,(-.2,.2)[j%2]); E.add(T('f4',t),splash(.3,40+j),.16)
E.add(T('f4',.62),riser(.62,260,3800,33),.20)
# f5 : deux coups parés
E.add(T('f5',.02),fouet(.30,50,(-.9,.2)),.80); choc(T('f5',.30),.92,5,acc='D3 A3 D4 F4'); E.add(T('f5',.52),fouet(.28,51,(.8,-.2)),.85); E.add(T('f5',.30),splash(.5,52),.16); choc(T('f5',.78),1.,6,acc='D3 Bb3 D4 G4'); E.add(T('f5',.0),brasier(1.2,53,.02,.1),.30); E.add(T('f5',.98),fouet(.24,54,(-.4,.9)),.45)
# f6 : la hampe balaie le sol, salto, roue de feu
E.add(T('f6',.17),fouet(.40,60,(.9,-.9)),.90); E.add(T('f6',.20),frotte(.30,61,700,1100),.15); E.add(T('f6',.24),fouet(.50,62,(-.6,.6)),.60); E.add(T('f6',.24),embrase(.7,63),.36); E.add(T('f6',.28),brasier(.62,64,.05,.1),.50); E.add(T('f6',.46),fouet(.32,65,(.6,-.6)),.45); E.add(T('f6',.86),thud(70,.4,1.1,10),.62); E.add(T('f6',.86),splash(.6,66),.34)
# f7 : la lame tombe du ciel, le sol craque
E.add(T('f7',.0),fouet(.40,70,(-.6,.1)),.95); E.add(T('f7',.06),riser(.32,400,5200,71),.22); choc(T('f7',.38),1.25,7,acc='D3 A3 D4 F4 A4',duck_=.7); E.add(T('f7',.38),crash(1.1,18,8,1.),.36); E.add(T('f7',.39),boom(1.9,36,9),.55); E.add(T('f7',.50),frotte(.50,72,1500,1900,.03,.02),.28); E.add(T('f7',.40),brasier(.62,73,.02,.05),.36)
# g1 : lame contre hampe ; il gonfle les joues ; il souffle, la lame s'éteint
E.add(T('g1',0),frotte(.88,80,1700,2900,.02,.04),.30); E.add(T('g1',0),brasier(1.02,81,.02,.08),.42); E.add(T('g1',.0),creak(.86,90,150,5),.12); E.add(T('g1',.42),inspire(.44,82),.40); E.add(T('g1',.90),tempete(1.25,83),1.0); E.add(T('g1',.90),thud(48,.8,1.4,84),.60); E.add(T('g1',1.00),st(nrm(hp(wn(.5,85),1800)*np.exp(-np.arange(int(.5*SR))/SR/.12))),.20); E.add(T('g1',1.02),scratch(.34,86),.07); E.add(T('g1',1.30),wind(.9,220,700,87),.20)
# g2 : noir, une braise, les yeux, puis RETOUR DE FLAMME
E.add(T('g2',.06),crepite(.62,16,90),.24); E.add(T('g2',.08),coeur(2),.85); E.add(T('g2',.40),thud(60,.5,1.,91),.42); E.add(T('g2',.40),glace(.4,92),.10); E.add(T('g2',.46),riser(.28,300,6000,93),.30); E.add(T('g2',.46),gonfle(.28,94),.22); E.add(T('g2',.74),impact(10,1.35),1.0); E.add(T('g2',.74),embrase(1.5,95),.95); E.add(T('g2',.76),brasier(1.5,96,.02,.6),.55); E.add(T('g2',.75),splash(1.,97),.24); E.add(T('g2',.74),boom(2.,34,98),.55)
# f8 : ils sautent, tout ralentit, ils se croisent
E.add(T('f8',.0),fouet(.34,100,(-.9,-.1)),.70); E.add(T('f8',.02),fouet(.34,101,(.9,.1)),.60); E.add(T('f8',.28),lp(brasier(.44,102,.08,.1),700),.55); E.add(T('f8',.62),fouet(.14,103,(-.5,.5)),.9); choc(T('f8',.74),1.45,11,acc='D3 A3 D4 F#4 A4',duck_=.8); E.add(T('f8',.74),rev(ting(12),.5,2.6),.22); E.add(T('f8',.80),fouet(.6,104,(.3,-.9)),.45); E.add(T('f8',.84),fouet(.6,105,(-.3,.9)),.45); E.add(T('f8',.78),brasier(.9,106,.02,.5),.36)
# f9 : ils retombent, silence
E.add(T('f9',.02),thud(62,.45,1.2,12),.70); E.add(T('f9',.05),thud(48,.6,1.3,13),.60); E.add(T('f9',.02),splash(.7,110),.34); E.add(T('f9',.20),crepite(3.0,9,111),.13); E.add(T('f9',.30),wind(2.6,180,520,112),.10); E.add(T('f9',.62),goutte_(1),.12,-.4); E.add(T('f9',.98),goutte_(2),.10,.5)
# h1 : « ting », le métal glisse ; h2 : il tombe, la flamme redevient plume
E.add(T('h1',.34),ting(5),.62); E.add(T('h1',.36),frotte(.24,120,3400,2400,.02,.05),.10); E.add(T('h1',.56),fouet(.40,121,(.2,.6)),.22); E.add(T('h2',.10),clank(3),.55,.5); E.add(T('h2',.10),thud(66,.5,1.1,14),.50,.4); E.add(T('h2',.10),splash(.5,122),.16,.5); E.add(T('h2',.28),clank(4),.18,.6); E.add(T('h2',.30),st(nrm(hp(pn(.5,123),900)*np.exp(-((np.arange(int(.5*SR))/SR-.22)/.13)**2))),.13); E.add(T('h2',.60),cloth(.26,124),.16)
# ================================================================ musique
D_='D3 F3 A3 D4'; pas=.10
M.add(0,bourdon(36.7,1.95,1,.35),.30); M.add(T('f1',.60),cordes(F_('D3 A3 D4 F4'),.86,.05,.06,.6,3,((0,.25),(1,1)),13),.26); M.add(T('f1',.62),choeur(F_('D3 A3 D4'),.84,'u',4,.25,.05),.20); M.add(T('f1',.95),gonfle(.92,5),.20)
M.add(T('f2',.47),cuivres(F_('D2 D3 A3 D4 F4'),1.10,6,1.1,.015),.46); M.add(T('f2',.47),choeur(F_('D3 A3 D4 F4'),1.35,'a',7,.05,.4),.30); M.add(T('f2',.47),grosse(1),.55)
for j in range(6): M.add(T('f2',.47)+.40+j*.2*.75,taiko((62,78)[j%2],.9,j),.22+.02*j)
M.add(T('f3',.0),bourdon(38.9,1.45,2,.5),.34); M.add(T('f3',.50),cuivres(F_('D2 Eb2 A2'),.80,8,.8,.02,-.1),.34); M.add(T('f3',.50),grosse(2),.60); M.add(T('f3',.50),choeur(F_('D3 Eb3 A3'),.95,'o',9,.06,.3),.24); M.add(T('f3',.80),cordes(F_('A5 Bb5'),.62,.04,.05,.9,10,((0,.3),(1,1)),15),.10)
# course et coups : cordes en doubles croches, tambours, basses
a0,a1=T('f4',.30),T('g1',.90); k=0; t=a0; motif=['D4','D4','F4','D4','A4','D4','G4','F4']; haut=['D4','D4','Bb4','D4','A4','G4','F4','E4']
while t<a1-.05:
    u=(t-a0)/(a1-a0); m=(motif if (k//8)%2==0 else haut)[k%8]; M.add(t,spic(F_(m)+[N(m)/2],k),.15+.10*u+(.05 if k%4==0 else 0)); 
    if k%4==0: M.add(t,taiko((56,70)[(k//4)%2],1.1,k),.42+.10*u); M.add(t,cordes(F_('D2'),.36,.01,.12,.7,k),.16)
    if k%8==6: M.add(t,taiko(92,.6,k+1),.22)
    k+=1; t=a0+k*pas
for t,ac in ((T('f4',.30),'D3 A3 D4'),(T('f6',.24),'Bb2 F3 Bb3 D4'),(T('f6',.86),'C3 G3 C4 E4')): M.add(t,cuivres(F_(ac),.50,int(t*10),1.05,.012),.32); M.add(t,grosse(int(t*7)),.36)
M.add(T('f6',.24),choeur(F_('Bb3 D4 F4'),.70,'a',12,.06,.1),.20); M.add(T('f7',.0),choeur(F_('C4 E4 G4'),.40,'a',13,.05,.05),.22); M.add(T('f7',.38),choeur(F_('D3 A3 D4 F4'),.62,'a',14,.03,.1),.30); M.add(T('f7',.38),grosse(8),.60)
for j,ac in enumerate(('D3 A3 D4 F4','Eb3 Bb3 Eb4 F#4','E3 B3 E4 G4','F3 C4 F4 G#4')): M.add(T('g1',.0)+j*.225,cordes(F_(ac),.26,.02,.05,.8,20+j,None,14),.24+.03*j); M.add(T('g1',.0)+j*.225,choeur(F_(ac)[1:],.26,'a',24+j,.03,.05),.12+.03*j)
M.coupe(T('g1',.94),T('g2',.72),.05,0.)
# retour de flamme : ré majeur, plein orchestre
r0=T('g2',.74); M.add(r0,cuivres(F_('D2 D3 A3 D4 F#4 A4'),1.45,30,1.2,.012),.62); M.add(r0,choeur(F_('D3 A3 D4 F#4 A4'),1.75,'a',31,.03,.5),.46); M.add(r0,cordes(F_('D3 A3 D4 F#4 D5'),1.5,.02,.3,.95,32),.30); M.add(r0,grosse(9),.85); M.add(r0,cymb(2.2,3),.30)
for j,t in enumerate((.36,.56,.76,.86)): M.add(r0+t,taiko((60,74,60,86)[j],1.,40+j),.42)
M.add(T('f8',.24),choeur(F_('G3 B3 D4 G4'),.60,'o',33,.10,.12,'a'),.34); M.add(T('f8',.24),cordes(F_('G2 D3 B3 G4'),.58,.08,.05,.6,34,((0,.4),(1,1)),12),.20); M.add(T('f8',.30),coeur(3),.55); M.add(T('f8',.40),gonfle(.33,6),.24)
M.coupe(T('f8',.665),T('f8',.735),.012,0.); M.add(T('f8',.74),choeur(F_('D3 A3 D4 F#4 A4 D5'),1.05,'a',35,.02,.75),.42); M.add(T('f8',.74),grosse(10),.8); M.add(T('f8',.74),cymb(2.4,5),.30)
M.add(T('f9',.10),bourdon(36.7,1.6,5,.12),.10)
# la plume blanche : trois notes de boîte à musique, un accord doux
for j,m in enumerate(('A5','D6','F#6')): M.add(T('h2',.62)+j*.13,boite(N(m),50+j),.26-.03*j,(-.2,.1,.3)[j])
M.add(T('h2',.62),cordes(F_('D3 A3 D4 F#4'),1.5,.25,.9,.35,51),.13); M.add(T('h2',.64),harpe(N('D4'),52),.16)
if __name__=='__main__':
    M.rev(.20,1.7,6500); E.rev(.10,1.1,7000); y=(M.y*.92+E.y*1.0); n=int((FIN+1.0)*SR); y=y[:n]; f=int(.55*SR); y[-f:]*=np.linspace(1,0,f)[:,None]**1.4; I,pk=maitre(y,'/home/user/anime/out/duel.wav',-14.); z=np.abs(y).max(1)
    print('durée %.2f s ; sonie %.1f LUFS ; crête %.1f dBFS'%(n/SR,I,pk)); import soundfile as sf; q,_=sf.read('/home/user/anime/out/duel.wav')
    print('niveau par plan : '+' '.join('%s %.0f'%(p,20*math.log10(np.sqrt((q[int(S[p]*SR):int((S[p]+d)*SR)]**2).mean())+1e-9)) for p,d in DM))
