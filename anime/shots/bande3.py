"""Bande son de la partie 3, « La ville à l'envers » : le siège, Suie, les bâillements, le combat les yeux fermés, le compte à rebours.   PARTIE=p3 python bande3.py [section…]"""
import os; os.environ['PARTIE']='p3'
import bande; from bande import *
import bruits as B
R=lambda p,t=0.: s0(p)+t
def coup_feu(s,t,k=0,g=1.,ton='D',pan=0.):
    """la poêle en feu qui frappe : l'air fendu, le choc, le feu, le métal, l'anneau qui saute"""
    s.e(t-.17,fouet(.23,500+k,(-.8,.5)),.55*g); s.e(t,impact(60+k,1.),.80*g); s.e(t,B.embrase(.9,61+k),.46*g,pan); s.e(t,cling(62+k),.30*g,pan); s.e(t,modal([196,392*1.02,655,1010,1490],[1.1,.8,.5,.3,.2],[1,.8,.6,.4,.3],1.6,63+k,.2,(400,5000),.002),.30*g); s.e(t+.02,B.crepite(.8,56,64+k),.18*g); s.e(t+.13,ting(65+k),.15*g,.4); s.e(t+.36,metal(2900,.2,66+k),.05*g,.5)
def envol(s,t,k=0,d=1.1,g=1.,pan=0.):
    """un Souffleur qui se dégonfle et part dans le ciel"""
    s.e(t+.05,ballon(d,k,1.),.17*g,pan); s.e(t+.03,B.sifflet(620,2500,d*.7,k,.01),.07*g,pan); s.m(t+.05,pizz(N('A5'),k),.16*g)
def soufflee(s,t,k=0,g=1.,cire_=True):
    """un souffle, la flamme meurt, la cire prend"""
    s.e(t-.10,tempete(.5,24+k),.34*g); s.e(t,pouf(21+k,.26),.60*g); s.e(t+.03,cire(.55,7+k),.56*g) if cire_ else None
def pas_tuiles(s,t0,t1,n,k=0,g=.34):
    for j in range(n): t=t0+(t1-t0)*j/max(1,n-1); s.e(t,B.tuile(300+k+j),g,.6*math.sin(j*1.7)); s.e(t,footstep(320+k+j),g*.9,.6*math.sin(j*1.7))
# ================================================================ 1. la bougie, la bêtise, « trop tard »
def bougie_():
    a,b=0.,s0('n05'); s=Sec(a,b,1.2); tn,tj,tc,tb=w('e01','ne'),w('e01','jamais'),w('e01','cette'),w('e01','bougie'); c2,c3,c4=s0('n02'),s0('n03'),s0('n04'); tr=w('e03','remise'); te=w('e03','envers'); f0=max(c3+.10,tr-.10); f1=f0+.17; t1=max(f1+.22,te-.05); t2=min(c4-.42,t1+.56)
    s.e(0,boom(1.6,46,1),.55); s.e(0,B.allume(1,.8),.45); s.e(0,wind(c4,240,800,2),.16); s.m(0,bourdon(36.7,c2+.05,1,.35),.36); s.e(0,B.brasier(c2,3,.05,.05),.10); s.e(0,B.brasier(tn+.05,5,.02,.12),.16); s.e(0,B.crepite(max(.3,tn),34,6),.16); s.e(max(0.,tn-.27),fouet(.28,7,(.5,-.1)),.46); s.m(tn-.02,taiko(56,1.1,8),.26); s.m(.02,boite(N('D5'),1),.30); s.m(.02,boite(N('A5'),2),.18)
    for t,f,k in ((tn,'F5',0),(tj,'A5',1),(tc,'G#5',2),(tb,'D6',3)): s.m(t,boite(N(f),k),.26); s.m(t,boite(N(f)/2,k+9),.12)
    s.m(tj,coup_sourd(3,.7),.46); s.m(0,cordes(F_('D3 A3 D4 D#4'),c2,1.2,.02,.4,4,((0,.12),(.6,.45),(1,1.)),11.),.26); s.e(tb+.10,B.goutte_(4),.10,.3); [s.e(.25+.72*k,coeur(k),.30) for k in range(int((c2-.3)/.72))]; s.m(c2-.62,riser(.60,200,3000,5),.20); s.m(c2-.6,gonfle(.6,6),.18); s.coupe(c2-.03,c2,'m',.006)
    s.e(c2,B.embrase(1.2,7),.95); s.e(c2,tempete(1.,8),.40); s.e(c2,B.brasier(c3-c2+f0-c3,9,.05,.05),.55); s.m(c2,cuivres(F_('D2 A2 D3 F3 A3 D#4'),c3-c2+.10,10,1.2,.02),.48); s.m(c2,choeur(F_('D4 A4 D5 D#5'),c3-c2+.1,'a',11,.03,.10),.30); s.m(c2,cymb(1.8,12),.24)      # dix silhouettes surgissent de la nuit
    for k in range(10): s.m(c2+.03+.075*k,taiko(48+3*k,1.2,k),.30+.03*k); s.e(c2+.03+.075*k,fouet(.16,40+k,((-.6,.2),(.6,-.2))[k%2]),.14)
    s.e(c3+.04,voc(610,.10,'o',44,760,.01,.06),.055); s.e(max(c3+.24,min(w('e03','vite')-.10,f0-.34)),fouet(.16,45,(0,0)),.24); s.e(f0-.04,fouet(.24,13,(-.4,.6)),.60); s.e(f0+.05,pouf(14,.22),.62); s.coupe(f0+.06,f0+.10,'m',.02); s.e(f1,B.bois(15,620),.30); s.e(f1+.02,ting(16),.09); s.e(f1+.10,voc(560,.16,'o',17,430,.02,.2),.05); s.m(f1+.10,cordes(F_('D4 D#4 G#4'),c4-f1,.02,.03,.7,18,((0,.2),(1,.9)),16.),.15)
    for k,t in enumerate((t1,t2)): s.e(t-.16,fouet(.20,19+k,(.7,-.7)),.34); s.m(t,spic(F_('D5 D#5 G#5'),20+k,.20),.40); s.m(t,coup_sourd(22+k,.8+.2*k),.62); [s.e(t+.012*j,B.tuile(24+j+9*k),.16,(-.7,.7)[j%2]) for j in range(5)]                     # un, deux, trois… soleil
    s.coupe(c4-.05,c4-.01,'me',.01)
    for k in range(10): s.e(c4+.03+.022*((k*4)%9),fouet(.15,60+k,((-.8,-.2),(.8,.2))[k%2]),.18)
    s.m(c4+.12,coup_sourd(33,1.2),.74); s.m(c4+.12,cuivres(F_('D2 G#2 D3'),b-c4-.05,34,.9,.02),.26); s.m(c4+.42,boite(N('D5'),35),.18); OUT.append((a,s.rend(.98,.96,.18,.10,1.8,fin=b+.03)))
# ================================================================ 2. la course sur les toits, le premier éteint, tout le monde dedans
def siege_():
    a,b=s0('n05'),s0('n09'); s=Sec(a,b); c6,c7,c8=s0('n06'),s0('n07'),s0('n08'); ta=c6+.34; tg=ta+.34; tb=tg+.10; q,n=pas_de(a,ta,.118)
    for i in range(n):
        x=N('D4 D4 F4 D4 G#4 D4 A4 F4'.split()[i%8]); s.m(a+i*q,spic([x,x/2],i,.13),.22*(1.25 if i%4==0 else 1.),.25*math.sin(i)); (i%4==0) and (s.m(a+i*q,taiko((54,68)[(i//4)%2],1.1,i),.46),s.m(a+i*q,cordes([N('D2'),N('D3')],q*3.4,.01,.08,.8,i),.20)); (i%8==6) and s.m(a+i*q,taiko(92,.6,i),.24)
    s.m(a,cuivres(F_('D3 F3 A3'),.7,41,1.1,.02),.26); s.m(a+(c6-a)*.5,cuivres(F_('D3 G#3 A#3'),.8,42,1.1,.02),.28); s.e(a,wind(c7-a,300,1500,43),.26); pas_tuiles(s,a+.04,c6-.05,8,0,.30)
    for k in range(6): s.e(a+.20+k*(c6-a-.3)/6,fouet(.30,44+k,((-.9,.6),(.9,-.6))[k%2]),.36)
    s.e(ta-.10,fouet(.22,51,(.8,-.1)),.44); s.m(ta,cuivres(F_('D2 G#2 D3 D#3'),.30,52,1.2,.01),.40); s.e(ta+.02,voc(620,.20,'a',53,760,.01,.1),.10); s.e(ta+.02,B.sifflet(900,1900,.30,54),.12,.5); s.e(tg-.06,inspire(.20,55),.20); soufflee(s,tg+.02,5,1.1); s.m(tb+.10,bell(N('C#3'),3.,56,.7),.34); s.m(tb+.10,cordes(F_('D3 G#3 C#4'),c7-tb,.10,.05,.35,57),.20); s.coupe(tg+.02,tb+.08,'m',.02)
    # Yvon tape sur sa poêle : l'alarme
    ty=w('y05'); K=int((c8-c7)/.20)+1
    for k in range(K): t=c7+.02+.20*k; s.e(t,poele(60+k),.46*(1. if k%2==0 else .75),.2); s.e(t,modal([523,1310,2480],[.30,.16,.08],[1,.7,.5],.5,61+k,.3,(800,6000),.002),.34,.2)
    q,n=pas_de(c7,c8,.10); [s.e(c7+i*q,footstep(80+i),.30,.8*math.sin(i*2.3)) for i in range(n)]; [s.e(c7+i*q*2,B.glisse(.16,90+i,760+60*(i%3)),.10,.7*math.sin(i*1.9)) for i in range(n//2)]; s.e(c7,crowd(c8-c7+.2,12,'aoe',190,480,91,1.05,.8),.09); [s.m(c7+i*q,spic([N('A4 A4 A#4 A4 C5 A4 A#4 G#4'.split()[i%8])],i,.11),.22) for i in range(n)]; [s.m(c7+i*q*4,taiko(60,1.1,i),.42) for i in range(n//4+1) if c7+i*q*4<c8]; s.m(c7,cuivres(F_('D3 A3 D4'),.30,92,1.2,.01),.34)
    for k,t in enumerate((c8+.06,c8+.26)): s.e(t-.07,fouet(.14,93+k),.34); s.e(t,clank(94+k),.60); s.e(t,thud(110,.25,1.,95+k),.52); s.e(t+.02,metal(520+160*k,.6,96+k),.16)
    t=c8+.50; s.e(t-.16,fouet(.22,97),.44); s.e(t,boom(1.1,58,98),.90); s.e(t,wood(190,.30,99),.70); s.e(t,crash(.5,6,100,.6),.26); s.m(t,coup_sourd(101,1.1),.70); s.coupe(t+.02,t+.05,'m',.03); OUT.append((a,s.rend(.95,.95,.13,.08,1.5,fin=b+.10)))
# ================================================================ 3. deux cents personnes, douze chaises
def creperie_():
    a,b=s0('n09'),s0('n10'); s=Sec(a,b,1.2); t1=w('e06','cents'); t2=w('e06','Douze'); t3=w('e06','chaises'); s.e(a,crowd(b-a+.1,14,'aoe',165,400,110,1.02,.9),.045); s.e(a,B.brasier(b-a,111,.1,.1),.07); s.m(a,accordeon(F_('A2 E3'),.42,112,.5),.14); s.m(a+.02,pizz(N('A2'),113),.5)
    for k,(t,f) in enumerate(((t1,'C4'),(t1+.18,'A3'),(t1+.36,'E3'))): s.m(t,pizz(N(f),114+k),.44); s.m(t,accordeon([N(f)*2],.14,117+k,.7),.08)
    for k,t in enumerate(np.arange(a+.3,b-.4,.47)): s.e(float(t),creak(.30,180+35*(k%4),240+40*(k%3),120+k),.10,(-.6,.6)[k%2])
    s.e(t2-.10,fouet(.24,130),.26); s.m(t2,pizz(N('E3'),131),.60); s.m(t3,pizz(N('A2'),132),.70); s.m(t3,accordeon(F_('A2 E3 C4'),.20,133,.7),.16); s.e(t3+.30,creak(.62,420,760,134),.26,.3); s.e(t3+.85,wood(300,.12,135),.30,.3) if t3+.9<b else None; s.e(t3+.90,voc(520,.14,'i',136,410,.01,.1),.05,.3) if t3+.95<b else None; OUT.append((a,s.rend(.95,.95,.12,.10,1.,fin=b+.04)))
# ================================================================ 4. Suie : la cheminée, la gigue, la course au plafond
AIR=['E5 - B4 E5 F#5 G5','F#5 - D5 A4 - D5','E5 G5 B5 A5 G5 F#5','G5 E5 - B4 D5 D#5','E5 - B4 E5 F#5 G5','A5 - F#5 D5 - F#5','G5 F#5 E5 D5 C#5 B4','E5 - E5 E5 - -']; HARM=['E3 G3 B3','D3 F#3 A3','E3 G3 B3','B2 D#3 F#3','E3 G3 B3','D3 F#3 A3','A2 C#3 E3','E3 G3 B3']; BAS=['E2','D2','E2','B1','E2','D2','A1','E2']
def gigue(s,t,k,cr,epi=0.,g=1.,air=True):
    """une mesure (deux temps de trois croches) de la gigue de Suie ; epi 0 : la crêperie, 1 : tout l'orchestre"""
    i=k%8; L=AIR[i].split(); H=F_(HARM[i])
    for c,x in enumerate(L):
        if air and x!='-':
            f=N(x); l=1
            while c+l<6 and L[c+l]=='-': l+=1
            s.m(t+c*cr,accordeon([f,f/2],cr*l*.92,k*7+c,.75),(.20-.05*epi)*g,-.1); s.m(t+c*cr,spic([f],k*5+c),(.10+.10*epi)*g); epi and s.m(t+c*cr,cuivres([f/2,f/4],cr*l*.95,k*3+c,1.05,.012),.20*epi*g)
    for b in (0,1):
        tb=t+b*3*cr; s.m(tb,taiko((58,70)[b],1.,k*2+b),(.30+.22*epi)*g); s.m(tb,cordes([N(BAS[i])*(1 if b==0 or i==3 else 1.5)],cr*2.2,.01,.08,.75,k*4+b),(.17+.06*epi)*g); s.m(tb+2*cr,caisse(k*2+b,.8),(.10+.10*epi)*g); [(s.m(tb+c*cr,accordeon(H,cr*.55,k*9+b*3+c,.45),.085*g,.25),s.m(tb+c*cr,tic(k*6+b*3+c),.07*g,.4)) for c in (1,2)]
    if epi: s.m(t,cordes([2*x for x in H],cr*5.8,.02,.08,.9,k+60),.18*epi*g); s.m(t,choeur([2*x for x in H],cr*6,'a',k+70,.05,.10,None,3),.17*epi*g); s.m(t,grosse(k),.30*epi*g)
def suie_():
    a,b=s0('n10'),s0('n15'); s=Sec(a,b,1.); c1,c2,c3=s0('n11'),s0('n12'),s0('n13'); A0=a+min(2.28,c1-a-.30); NB=2*max(1,round((b-A0)/.80)); q=(b-A0)/NB; cr=q/3; T=lambda t: a+t
    s.e(a,B.brasier(.70,1,.02,.04),.34); s.e(a,B.crepite(.62,34,2),.24); s.e(T(.10),B.eboulis(.45,3,46),.30); s.e(T(.30),riser(.32,90,900,4),.22); s.e(T(.62),B.pouf(1.9,5,1.),1.); s.e(T(.62),impact(1,.9),.72); s.e(T(.70),B.eboulis(1.3,6,60),.34)
    for j,(t,f,p) in enumerate(((.86,2200,.5),(.93,1700,-.4),(1.02,2600,.2),(1.16,1900,-.6))): s.e(T(t),B.bois(10+j,f*.4),.12,p)
    s.e(T(1.40),B.allume(11,.9),.55,-.35); s.e(T(1.68),B.allume(12,1.15),.55,.35); [s.e(T(2.06)+k*.10,B.bois(20+k,980),.20) for k in (0,1)]; s.e(A0-.04,B.helice(c1-A0+.04,3.2,1.2,14,2,(-.4,.4)),.42); s.e(A0,B.embrase(1.,15),.55); s.e(A0,impact(2,.7),.55); s.e(A0+.02,B.crepite(.9,60,17),.22); s.e(A0+.20,footstep(1),.40)
    s.m(a,accordeon(F_('E3 B3'),.60,1,.35),.10); s.m(a,cordes(F_('E2 B2 E3'),.66,.05,.05,.3,2),.12); s.m(T(.78),bourdon(41.2,1.5,3,.35),.26); s.m(T(1.40),boite(N('E5'),4),.26,-.3); s.m(T(1.68),boite(N('B5'),5),.26,.3); [s.m(T(2.06)+k*.10,pizz(N('B4'),6+k),.24) for k in (0,1)]
    tp,te,tc=w('u01','porte'),w('u01','Et'),w('u01','cheminée'); s.e(c1,B.brasier(c2-c1,30,.05,.1),.10); s.e(tp-.10,fouet(.20,31,(-.1,.7)),.24); s.e(te-.05,fouet(.22,32,(.6,-.1)),.22); [s.e(tc+.22+k*.13,B.bois(33+k,360-40*k),.44) for k in (0,1)]; s.e(tc+.24,B.eboulis(.7,35,34),.18); s.e(w('u01',end=True)+.42,ting(36),.20) if w('u01',end=True)+.42<c2 else None
    ts,t2,td=w('e07','Suie')-.10,w('e07','Elle',n=1),w('e07','par'); s.e(c2+.02,B.toussote(40),.55); s.e(c2+.04,B.eboulis(.5,41,40),.14); s.e(ts-.10,B.glisse(.42,42,820),.28,.3); s.e(ts-.12,fouet(.30,43,(.9,-.1)),.42); s.e(ts,B.helice(.8,4.,1.5,44,2,(.6,0)),.30); s.e(ts+.10,thud(120,.16,.7,45),.40,.1); s.e(t2,B.helice(max(.2,td-t2+.05),1.1,2.4,46,2),.20); s.e(td-.02,B.helice(c3-td+.08,2.4,5.6,47,2),.46); s.e(td+.1,B.brasier(c3-td,48,.2,.1),.30)
    ta=w('u02'); tj=w('u02','Je',n=1); tf=w('u02',end=True); t0=ta+.30; tA=max(t0+1.0,tj-.16); s.e(t0-.20,B.glisse(.22,60,1100),.20); s.e(t0,B.embrase(.7,61),.45); s.e(t0,B.helice(tA-t0+.1,5.,8.,62,2,(-.9,.9)),.52); s.e(t0-.02,fouet(.34,63,(-.9,.6)),.62)
    for j in range(9): t=t0+.06+j*(tA-t0-.34)/9; s.e(t,footstep(70+j),.44,.8*math.sin(j*.75)); s.e(t,B.bois(80+j,240),.12,.8*math.sin(j*.75))
    s.e(tA-.32,fouet(.38,64,(.3,-.3)),.70); s.e(tA,clank(65),.42); s.e(tA,metal(210,1.4,66),.20); s.e(tA+.05,creak(.7,66,140,67),.16); s.e(tA+.75,creak(.6,68,120,69),.10); s.e(tf,B.souffle(.24,68,400,2600,.3),.34); s.e(tf+.44,B.allume(71,1.2),.50,.4) if tf+.5<b else None
    s.m(A0,cuivres(F_('E2 E3 B3 E4 G4'),.62,8,1.05,.012),.34); s.m(A0,grosse(4),.60); s.m(A0,cymb(1.8,5),.18); [gigue(s,A0+2*k*q,k,cr,1. if c3<=A0+2*k*q+.05 and A0+2*k*q<tA else 0.,1. if k else .85) for k in range(NB//2)]
    s.coupe(b-.05,b,'me',.02); OUT.append((a,s.rend(.90,1.,.16,.10,1.4,fin=b)))
# ================================================================ 5. l'éternueur dehors, le Bâilleur à la fenêtre
def verres(d,seed=0,n=14): r=rng(seed); return mixat(d+.4,[(d*r.random(),glass(r.uniform(2100,5200),.14,seed+i),r.uniform(.10,.4),r.uniform(-.7,.7)) for i in range(n)])
def baillement(d=.9,seed=0,f=210.): n=.45*d; return mixat(d+.3,[(0,voc(f,n+.1,'o',seed,f*1.5,.12,.06),.8),(n,voc(f*1.5,d-n,'a',seed+1,f*.7,.05,.25),1.),(0,st(bp(pn(d,seed),500,1900)*np.sin(np.pi*np.linspace(0,1,int(d*SR)))**1.5*.18),1.)])
def eternueur_():
    a,b=s0('n15'),s0('n17'); s=Sec(a,b,1.4); A=[w('x01','Ah',0.,k) for k in range(3)]; pa=(.10,.62,1.14) if s0('n16')-a>2.2 else (.08,.45,.80); c=s0('n16')
    for k,t in enumerate(pa): s.e(a+t,boom(1.,44,140+k),.80); s.e(a+t,thud(52,.4,1.2,143+k),.62); s.e(a+t+.02,verres(.35,146+k,10),.40); s.e(a+t+.02,creak(.30,90,150,149+k),.12); s.m(a+t,taiko(46,1.6,k),.50)
    for k,t in enumerate(A): s.e(t-.02,B.inspire(.34,152+k),.34+.10*k); s.m(t,cordes([N(x)*2**(k/12*2) for x in ('A2','E3','A#3')],(c-t) if k==2 else .42,.03,.05,.7,155+k,((0,.3),(1,1.)),13.),.24+.05*k); s.e(t+.05,verres(.45,158+k,10+6*k),.34+.12*k); s.m(t,cuivres([N('A2')*2**(k/6),N('E3')*2**(k/6)],.35,161+k,.9,.04),.16+.05*k)
    [(s.e(a+t+.09,B.inspire(.16,181+k),.13+.03*k),[s.e(a+t+.24+.016*j,hp(thud(92+9*j,.12,.5,184+j+7*k),70),.12,-.7+.23*j) for j in range(7)]) for k,t in enumerate(pa)]        # la foule sursaute et retombe
    s.coupe(c-.03,c,'me',.01); te=w('u03','éternue'); tq=w('u03','plus'); L='A2 E3 A2 F3 A2 E3 G#2 E3'.split(); q,n=pas_de(c,b,.235)
    for i in range(n): s.m(c+i*q,pizz(N(L[i%8]),170+i),.46); s.m(c+(i+.5)*q,tic(i),.05)
    s.m(te,spic(F_('A4 C5 E5'),171,.16),.24); s.e(te+.05,verres(.30,172,6),.14); s.m(tq,coup_sourd(173,.9),.56); s.m(tq+.02,cymb(.8,174),.10); s.e(c,wind(b-c,240,700,175),.10); OUT.append((a,s.rend(.96,.96,.15,.10,1.6,fin=b+.05)))
def bailleur_():
    a,b=s0('n17'),s0('n20'); s=Sec(a,b,1.6); tr=w('u04','regardez'); tb=w('x02'); te=w('x02',end=True); c8,c9=s0('n18'),s0('n19'); t1=w('e08','attrape')-.06; t2=w('e08','bâiller'); t3=w('e08','souffler'); ff=t3+.16; q=.42; BER=['A5','F5','C5','G5','E5','C5','F5','D5','A4','E5','C5','A4']                # berceuse désaccordée
    for i in range(int((c9-a)/q)): t=a+.05+i*q; s.m(t,boite(N(BER[i%12])*(1+.006*math.sin(i*2.1)),180+i),.20*(1. if t<tb or t>te else .5),.4*math.sin(i)); (i%3==0) and s.m(t,cordes([N(x) for x in (('F2','C3','A3'),('C2','G2','E3'),('D2','A2','F3'),('A1','E2','C3'))[(i//3)%4]],q*2.9,.25,.25,.25,190+i),.17)
    s.e(a,wind(c8-a,200,620,200),.12); s.m(tr-.05,cordes(F_('A3 A#3'),.5,.05,.2,.5,201,None,10.),.10); d=c8-tb; s.e(tb-.05,wind(d+.1,120,900,202),.42); s.m(tb,choeur(F_('A2 E3 A3'),d,'o',203,.35,.10,'a'),.34); s.e(tb+.1,B.inspire(max(.4,d-.15),204),.30); s.m(tb,cordes(F_('A1 E2 A2 A#2'),d,.3,.04,.5,205,((0,.2),(1,1.)),8.),.24); s.coupe(c8-.03,c8,'me',.02)
    s.e(t1,baillement(max(.6,t3-t1),210,150.),.13); s.e(t2,creak(.4,140,200,211),.08); ga=max(.5,t3-t1-.45); s.m(t3-ga,riser(ga,90,1500,214),.20); s.m(t3-ga,gonfle(ga,215),.17); s.e(t3-ga,wind(ga,90,520,216),.26); s.m(t3-ga,cordes(F_('E2 A2 D#3'),ga,.1,.02,.5,217,((0,.15),(1,1.)),10.),.20); s.coupe(t3-.03,t3,'m',.02);          # la caméra plonge dans la bouche soufflee(s,ff,12,.9); s.m(ff+.02,bell(N('A2'),3.,212,.7),.30); s.e(ff+.45,thud(66,.35,1.,213),.40)
    D=b-c9
    for k in range(8): t=c9+.06+(D-.40)*k/8; s.e(t,baillement(.42,220+k,170+34*k),.10,(-.7,.7)[k%2]*(1-k/9)); s.e(t+.16,pouf(230+k,.18),.36,(-.7,.7)[k%2]*(1-k/9)); s.e(t+.18,cire(.30,240+k),.34,(-.7,.7)[k%2]*(1-k/9)); s.m(t+.16,boite(N('A5 F5 E5 D5 C5 A4 G#4 E4'.split()[k]),250+k),.22); s.m(t+.16,pizz(N('A3 F3 E3 D3 C3 A2 G#2 E2'.split()[k]),260+k),.36)      # la vague de bâillements
    s.m(c9,cordes(F_('A2 E3 G#3'),D,.1,.05,.45,270,((0,.3),(1,1.)),11.),.20); s.m(b-.28,coup_sourd(271,.9),.50); OUT.append((a,s.rend(.96,.96,.20,.12,2.,fin=b+.04)))
# ================================================================ 6. Plume bâille, Suie bâille, « ferme les yeux, et tape »
def baille_():
    a,b=s0('n20'),s0('n23'); s=Sec(a,b,1.); ta=w('e09'); tm=w('e09','Mais'); tp=w('e09','éteint'); ts=ta+(.55 if ta-a>.5 else .90); c=s0('n21'); us=w('u05')-.28; ur=max(w('u05',"J'en")+.20,w('u05','deux')-.14); d=s0('n22'); tc=w('u06','yeux',end=True)-.02; tt_=w('u06','tape')
    s.m(a,cordes(F_('A2 E3 C4'),ts-a,.2,.04,.3,300),.20); [s.m(a+.05+i*.42,boite(N(x),301+i),.18) for i,x in enumerate(('A5','F5','C5')) if a+.05+i*.42<ts]; s.e(ts-1.10,B.inspire(.55,305),.08); s.e(ts-.04,B.souffle(.30,306,400,2400,.3),.46); s.coupe(ts+.02,ts+.05,'m',.03); s.e(ts+.30,voc(420,.12,'e',307,520,.01,.1),.05); s.e(tm-.04,ting(308),.12); q=max(.09,min(.15,(c-tm)/8))
    s.e(tm+.06,fouet(.26,341,(-.3,.2)),.34); s.e(tm+.18,B.brasier(max(.4,tp-tm-.12),342,.10,.10),.20); s.e(tm+.26,B.crepite(max(.3,tp-tm-.25),30,343),.12); s.m(tm+.22,cordes(F_('E3 B3 G#4'),max(.4,tp-tm-.2),.12,.10,.6,344,((0,.4),(1,1.)),12.),.12); s.e(tp-.12,fouet(.20,345,(.2,-.3)),.36)          # le feu caché sous la bougie
    for x,f,_ in MOTIF_INV: s.m(tm+x*q*1.7,boite(N(f),int(x*4)+309),.26); s.m(tm+x*q*1.7,pizz(N(f)/4,int(x*4)+319),.30)
    s.e(tp,B.goutte_(320),.14); s.m(c,cordes(F_('E3 B3'),us-c,.1,.03,.35,321),.16); s.e(c-.44,B.inspire(max(.2,us-c)+.44,322),.12); s.e(us-.02,B.souffle(.28,323,400,2600,.3),.46); s.e(us+.06,pouf(324,.2),.40); s.m(w('u05'),pizz(N('E3'),325),.5); s.m(w('u05',"J'en"),pizz(N('B3'),326),.5); s.e(ur+.20,B.allume(327,1.2),.62); s.m(ur+.20,boite(N('E6'),328),.24)
    s.m(d,cordes(F_('E2 E3 B3 E4'),tc-d,.1,.02,.6,330,((0,.4),(1,1.)),14.),.24); s.e(tc,clank(331),.42); s.e(tc,wood(420,.12,332),.40); s.m(tc,coup_sourd(333,1.),.62); s.coupe(tc+.02,tc+.05,'m',.02); s.m(tt_-.02,grosse(334),.74); s.m(tt_-.02,cuivres(F_('E2 B2 E3 G3 B3'),max(.3,b-tt_),335,1.2,.01),.46); s.e(tt_+.12,fouet(.40,336,(-.3,.3)),.62); s.e(tt_+.16,B.eboulis(.4,337,50),.26); s.m(tt_,riser(max(.2,b-tt_),300,3600,338),.20); s.e(a,B.brasier(b-a,339,.1,.1),.06); OUT.append((a,s.rend(.98,.98,.14,.09,1.4,fin=b+.03)))
# ================================================================ 7. combat 1 : les yeux fermés contre le Bâilleur
def aveugles_():
    a,b=s0('n23'),s0('n30'); s=Sec(a,b,1.4); c4,c5,c6,c7,c8,c9=[s0(x) for x in ('n24','n25','n26','n27','n28','n29')]; tp=c9+.24; NB=2*max(1,round((c7-a)/.72)); q=(c7-a)/NB; cr=q/3; tk=max(c5+.30,w('u07')-.06)
    [gigue(s,a+2*k*q,k,cr,1.,.95) for k in range(NB//2)]; s.e(a,wind(b-a,260,900,350),.14)
    t=a+.40; s.e(t-.16,fouet(.24,351,(-.8,.3)),.70); s.e(t,modal([660,1650,2980,4100],[.9,.5,.3,.2],[1,.7,.5,.3],1.4,352,.3,(900,7000),.002),.50,-.3); s.e(t,B.embrase(.6,353),.30); s.e(t+.05,creak(.62,300,1300,354),.24,-.3); [s.e(t+.10+.11*k,B.tuile(355+k),.10) for k in range(3)]                                                # dans la girouette
    t=c4+.27; s.e(t-.16,fouet(.24,361,(.8,-.3)),.70); s.e(t,wood(230,.35,362),.75); s.e(t,impact(363,.7),.55); s.e(t+.04,creak(.55,160,60,364),.36,.2); s.e(min(c5-.04,t+.56),crash(.6,9,365,.8),.44,.3); s.e(min(c5-.04,t+.56),thud(64,.4,1.,366),.5)     # dans la cheminée, qui tombe
    s.e(tk-.15,fouet(.22,371,(-.5,.5)),.55); s.e(tk,wood(520,.18,372),.72); s.e(tk,cling(373),.34); s.coupe(tk+.01,tk+.10,'m',.02); [s.e(tk+.14+i*.09,boite(N(x),374+i),.10,-.3+.1*i) for i,x in enumerate(('C7','E7','G7','E7','C7'))]                              # dans Suie
    to=c7-.42; s.e(c6,wind(c8-c6,160,1300,380),.40); s.e(c6+.05,B.inspire(max(.5,c7-c6-.05),381),.60); [s.e(c6+.10+.17*k,cloth(.20,382+k),.30,(-.7,.7)[k%2]) for k in range(6)]; s.m(c6,cordes(F_('E2 B2 F3 A#3'),c7-c6,.10,.03,.7,383,((0,.3),(1,1.)),13.),.22); s.e(to,creak(.36,120,80,384),.16)                            # il aspire tout
    th=c8-.17; s.m(c7,bourdon(41.2,c8-c7,385,.5),.40); s.e(c7,tempete(.9,386),.40); s.e(c7,choeur(F_('E2 B2 F3'),c8-c7,'o',387,.05,.05,'a'),.26); s.e(c7+.3,B.goutte_(388),.16,-.4); s.e(th,thud(70,.3,1.2,389),.80); s.e(th,wood(150,.2,390),.40); s.coupe(th+.03,th+.05,'m',.02)
    t=c8+.40; s.e(t-.16,fouet(.24,391,(-.4,.2)),.55); s.e(t,B.bois(392,300),.6); s.e(t,thud(95,.25,1.,393),.6); s.m(t,accordeon(F_('E4 F4 A#4'),.18,394,.9),.30); s.e(t+.10,B.sifflet(240,1250,max(.2,c9+.20-t-.10),395,.02),.22); s.e(t+.10,creak(max(.2,c9+.2-t-.1),260,900,396),.22); s.m(t+.10,cordes(F_('E3 B3 E4 G4'),max(.2,tp-t-.1),.05,.02,.8,397,((0,.3),(1,1.)),15.),.26); [s.m(t+.10+k*.075,taiko(60+3*k,.9,400+k),.18+.03*k) for k in range(int(max(0,tp-t-.1)/.075))]               # bouché, il gonfle
    s.e(tp,boom(1.2,60,410),.95); s.e(tp,B.embrase(1.,411),.6); s.e(tp,ballon(b-tp+.2,412,1.),.42); s.m(tp,cuivres(F_('E2 E3 G#3 B3 E4 G#4'),.55,413,1.2,.01),.50); s.m(tp,grosse(414),.9); s.m(tp,cymb(1.8,415),.28); s.e(b-.32,ting(416),.36,.2); s.m(b-.32,boite(N('E6'),417),.26); OUT.append((a,s.rend(.88,1.,.14,.09,1.5,fin=b+.12)))
# ================================================================ 8. neuf ombres, neuf anneaux
def anneaux_():
    a,b=s0('n30'),s0('n32'); s=Sec(a,b,1.); tr=w('e11','coûte'); tn=w('e11','anneau',end=True); tz=w('e11','zéro'); ts=w('e11','statue'); tm=w('e11','moi',end=True); c=s0('n31'); t2=w('e12','Neuf',0.,1); t3=w('e12','Ça'); tj=w('e12','juste'); tf=max(c+.30,t3-.34); N9='D2 D#2 F2 G2 A2 A#2 C3 D3 D#3'.split()
    s.e(a,wind(b-a,240,900,430),.22); s.m(a,bourdon(36.7,c-a,431,.4),.34)
    for k in range(9): t=a+.10+.17*k; s.m(t,taiko(44+2*k,1.4,432+k),.40+.02*k); s.m(t,cuivres([N(N9[k])],.30,440+k,.9,.02),.14+.015*k); s.e(t-.12,fouet(.18,450+k,((-.9,-.4),(.9,.4))[k%2]),.20); s.e(t,B.tuile(460+k),.26,(-.7,.7)[k%2]); s.e(t,thud(70,.25,.8,470+k),.34)
    s.m(a+1.5,cordes(F_('D2 A2 D3 D#3'),max(.4,tz-a-1.5),.4,.1,.35,480,((0,.3),(1,.8)),9.),.18); s.e(tr,ting(481),.26); s.m(tr,boite(N('A5'),482),.24); s.e(tn-.10,anneau(.05,.20,.85,483),.24); s.m(tz-.02,coup_sourd(484,1.),.66); s.coupe(tz+.4,tz+.5,'m',.1,.4); s.e(ts,cire(.5,485),.34); s.m(ts,bell(N('D3'),2.5,486,.6),.24); s.m(tm,boite(N('D5'),487),.20)
    q,n=pas_de(c,tf,.13); s.m(c,cordes(F_('D3 D4'),tf-c,.05,.02,.7,488,((0,.4),(1,1.)),15.),.22); [s.m(c+i*q,spic([N('D4 D4 F4 D4 G4 D4 A4 G4'.split()[i%8])],490+i,.12),.16+.12*i/n) for i in range(n)]; [s.m(c+i*q*4,taiko(58,1.1,500+i),.40) for i in range(n//4+1) if c+i*q*4<tf]; s.e(t2-.14,fouet(.24,501,(.6,-.6)),.40); s.m(tf-.5,gonfle(.60,502),.24)
    tv=tf+.13; s.e(tf-.03,fouet(.26,503,(-.5,.5)),.70); s.e(tv,B.embrase(1.4,504),1.); s.e(tv,impact(505,.8),.55); s.e(tv,B.brasier(b-tv,506,.03,.1),.30); s.m(tv,cuivres(F_('D2 A2 D3 F3 A3 D4'),b-tv-.10,507,1.2,.01),.46); s.m(tv,choeur(F_('D4 F4 A4 D5'),b-tv-.05,'a',508,.03,.08),.30); s.m(tv,grosse(509),.85); s.m(tv,cymb(1.8,510),.24); s.e(tj+.05,fouet(.24,511),.34); s.e(tj+.10,B.helice(max(.2,b-tj-.1),3.,7.,512,2,(.3,.5)),.36); s.m(b-.50,riser(.48,260,3800,513),.22); s.coupe(b-.035,b,'m',.008); OUT.append((a,s.rend(.95,.95,.15,.09,1.6,fin=b+.02)))
# ================================================================ 9. combat 2 : le compte à rebours
from montage import C2
ACC=[('D2','D4 F4 A4 D5'),('C2','E4 G4 C5 E5'),('F2','F4 A4 C5 F5'),('G2','G4 A#4 D5 G5'),('A1','A4 C#5 E5 A5'),('A#1','A#4 D5 F5 A#5'),('C#2','C#5 E5 G5 A#5'),('A1','A4 C#5 E5 G5')]; MEL=['A4','C5','F5','G5','A5','A#5','C#6','D6']
def compte_():
    e=w('e12',end=True); a,b=s0('n32'),s0('n40'); s=Sec(a,b,1.8); C=[e+x for x in C2]; bord=[a]+C; tc=s0('n39')+.46
    for k in range(8):
        t0,t1=bord[k],bord[k+1]; m=8 if k<7 else 10; q=(t1-t0)/m; ba,ar_=ACC[k]; n=F_(ar_); u=k/7
        for i in range(m):
            t=t0+i*q
            if k==7 and t>tc-.02: break                                                 # le dernier : tout se tait
            s.m(t,spic([n[(0,2,1,3,2,1,3,2,1,0)[i]],n[0]/2],520+k*10+i,.12),(.19+.09*u)*(1.25 if i%4==0 else 1.),.3*math.sin(i)); (i%2==0) and s.m(t,taiko((54,82,66,92)[(i//2)%4],1.1,k*8+i),(.44,.22,.34,.24)[(i//2)%4]*(1+.25*u)); (i%4==0) and s.m(t,cordes([N(ba),N(ba)*2],q*3.6,.01,.05,.85,k*8+i),.22); (i%2==1) and s.m(t,tic(k*9+i),.08)
        if k: s.m(t0+.02,cuivres([x/2 for x in n[:3]]+[N(ba)*2],q*(5 if k<7 else 3),530+k,1.15,.012),.30+.07*u); s.m(t0+.02,choeur(n[:3],q*(6 if k<7 else 3),'a',540+k,.02,.10,None,3),.14+.10*u)
    N_=[('n32',.0),('n33',.2),('n34',-.3),('n35',.2),('n36',0.),('n37',.1),('n38',.2),('n39',.3)]
    for k,t in enumerate(C[:7]): coup_feu(s,t,k*7,.92+.03*k,pan=N_[k][1]); envol(s,t+.06,600+k,.95,1.,N_[k][1]); s.m(t,grosse(610+k),.72); s.m(t,cuivres([N(MEL[k]),N(MEL[k])/2,N(ACC[k][0])*2],.30,620+k,1.25,.01),.36+.02*k); s.m(t,cymb(1.2,630+k),.14+.012*k)
    s.e(a,wind(b-a,300,1400,640),.18); c=s0('n32'); s.e(C[0]-.10,crash(.5,9,641,.8),.34); s.e(C[0]+.04,B.eboulis(.5,642,60,500,3600),.22)                                                    # la cheminée en rondelles
    c=s0('n33'); s.e(c+.06,inspire(.20,643),.34); [s.e(c+.20,B.souffle(.42,644+k,400,2800,.3),.40,(-.7,.7)[k]) for k in (0,1)]; s.e(c+.20,fouet(.36,646,(0,0)),.40); s.e(c+.36,B.sifflet(320,980,.34,647,.02),.12)                             # les jumeaux se soufflent dedans
    c=s0('n34'); s.e(c,creak(max(.3,C[2]-c),500,1500,650),.24,-.3); s.e(c+.05,B.helice(max(.3,C[2]-c-.05),6.,2.5,651,2,(-.6,.2)),.34)                                                      # la girouette folle
    c=s0('n35'); s.e(c+.02,B.frotte(max(.3,C[3]-c-.05),652,1700,2900,.03,.06),.20); [s.e(c+.02+.11*j,B.crepite(.2,60,653+j),.16,-.7+.2*j) for j in range(7)]; s.e(c+.02,rustle(.6,660),.18)                                      # le fil à linge en feu
    c=s0('n36'); s.e(c+.14,B.sifflet(1700,420,max(.2,C[4]-c-.14),661),.14); s.e(c+.14,wind(max(.2,C[4]-c-.14),500,2600,662),.50); s.e(C[4],boom(1.6,40,663),.85); s.e(C[4],crash(.8,14,664,1.),.50); [s.e(C[4]+.10+.09*j,B.tuile(665+j),.22,(-.6,.6)[j%2]) for j in range(6)]                    # elle tombe du ciel sur la place
    s.e(C[5],bell(N('D3'),3.5,670,1.),.95); s.e(C[5],bell(N('A3'),2.6,671,1.),.50); s.e(C[5],modal([146.8,293,440,587,880],[2.,1.5,1.,.7,.4],[1,.8,.7,.5,.4],3.,672,.2,(300,3000),.003),.46)                                              # la cloche
    c=s0('n38'); s.e(c+.02,B.inspire(max(.3,C[6]-c-.12),673),.42); s.e(C[6]-.30,fouet(.26,674,(.6,-.2)),.5); s.e(C[6]+.02,splash(.4,675),.16)                                                                                             # l'éternueur
    t=C[7]; s.coupe(tc-.02,t,'m',.03); s.e(tc-.25,B.inspire(.30,680),.24); s.e(tc,B.embrase(.8,681),.70); s.e(tc,fouet(.42,682,(-.9,.4)),.80); s.e(tc+.04,B.helice(max(.3,t-tc),4.,11.,683,2,(-.5,.4)),.70); s.m(tc,riser(max(.3,t-tc-.05),160,4200,684),.32); s.m(tc,gonfle(max(.3,t-tc-.05),685),.26); s.coupe(t-.055,t-.004,'me',.01)          # le dernier : le silence, puis tout
    coup_feu(s,t,90,1.25); s.e(t,boom(2.2,34,690),1.); s.e(t,B.pouf(1.6,691,.8),.50); s.m(t,grosse(692),1.); s.m(t,cymb(2.6,693),.34); d=b-t; s.m(t,cuivres(F_('D2 A2 D3 F#3 A3 D4 F#4'),min(1.3,d),694,1.25,.01),.62); s.m(t,choeur(F_('D4 F#4 A4 D5 F#5'),min(1.4,d+.1),'a',695,.03,.40),.44); s.m(t,cordes(F_('D3 A3 D4 F#4 A4 D5'),min(1.4,d+.1),.02,.4,.9,696),.34); s.m(t+.02,mixat(2.,[(i*.045,harpe(f,700+i),.2) for i,f in enumerate(F_('D4 F#4 A4 D5 F#5 A5 D6'))]),.9); s.e(t+.45,envoi_(710),.30,.3); OUT.append((a,s.rend(.72,.64,.13,.08,1.6,fin=b+.10)))
def envoi_(k): return ballon(.9,k,1.)
# ================================================================ 10. « J'adore les maths. » — le dixième — « Re-bonsoir. »
def maths_():
    a,b=s0('n40'),s0('n43'); s=Sec(a,b,1.6); t1=w('e14','Un',0.,1); t2=w('e14',"J'adore"); tm=w('e14','maths'); c1,c2=s0('n41'),s0('n42'); s.e(a,wind(b-a,220,800,730),.18); s.m(a,cordes(F_('D3 A3 D4 F#4'),c1-a,.10,.03,.35,731),.22); s.m(w('e14'),harpe(N('D4'),732),.4); s.m(t1,harpe(N('F#4'),733),.4); q=max(.10,min(.16,(c1-t2)/6.5)); s.e(a,B.brasier(c1-a,734,.1,.1),.07)
    for x,f,d in MOTIF_INV: s.m(t2+x*q*1.5,boite(N(f),int(x*4)+735),.30); s.m(t2+x*q*1.5,accordeon([N(f)/2],q*1.3*d,int(x*4)+745,.8),.10)
    s.e(tm+.10,cling(750),.12); s.coupe(c1-.03,c1,'me',.01); s.m(c1,bell(N('D3'),4.,751,.6),.42); s.m(c1,bourdon(36.7,b-c1,752,.4),.40); s.m(c1+.02,cordes(F_('D3 G#3 D4 D#4'),c2-c1,.15,.05,.5,753,((0,.4),(1,1.)),11.),.24); s.e(c1+.20,cloth(.4,754),.24); s.e(c1+.60,fouet(.20,755,(-.3,.6)),.24); s.m(c1+.66,coup_sourd(756,.9),.52) if c1+.7<c2 else None                       # le dixième se contente de montrer du doigt
    tv=w('v06'); s.m(c2,cordes(F_('D2 A2 G#3'),b-c2,.03,.06,.4,757,((0,1.),(1,.5)),9.),.22); s.e(c2+.02,fouet(.22,758,(.7,0)),.42); s.e(c2+.05,creak(.35,120,200,759),.16); s.m(c2+.06,coup_sourd(760,.9),.56); [s.m(tv+i*.17,boite(N(x),761+i),.24) for i,x in enumerate(('D5','C#5','A4'))]; s.e(tv+.30,cloth(.2,764),.20); OUT.append((a,s.rend(.98,.96,.18,.10,1.8,fin=b+.04)))
def regonfle_():
    a,b=s0('n43'),TOT; s=Sec(a,b,.5); c=s0('n44'); te=w('e15',end=True); ti=te+.28; tn=b-.30; T0=(.52,.80,1.04,1.24,1.42,1.58,1.72); s.e(a,wind(b-a,260,1000,780),.20); s.m(a,bourdon(36.7,tn-a,781,.45),.36); s.e(a,B.inspire(.28,782),.44); s.e(a+.28,B.souffle(.40,783,380,2400,.3),.60); s.e(a+.32,B.sifflet(240,900,.30,784,.02),.16)
    for k,t in enumerate(T0): f=2**(k*2/12); s.e(a+t,B.bois(785+k,260*f),.36,-.5+.17*k); s.m(a+t,accordeon([N('D3')*f,N('A3')*f,N('D#4')*f],.16,790+k,.9),.22,-.5+.17*k); s.e(a+t-.10,B.sifflet(300*f,760*f,.16,800+k,.02),.12,-.5+.17*k); s.m(a+t,taiko(50+4*k,1.2,k),.38+.03*k)                                                         # un par un, ils se regonflent
    s.m(c,cordes(F_('D2 D3 G#3 D4 D#4'),tn-c,.2,.02,.6,810,((0,.35),(.6,.6),(1,1.)),12.),.32); s.m(c,choeur(F_('D3 G#3 A3 D#4'),tn-c,'o',811,.3,.02,'a'),.26); [s.e(ti+.02*k,B.inspire(max(.3,tn-ti-.02*k),812+k),.26,(-.8,.8)[k%2]*(k/9)) for k in range(9)]; s.m(ti,riser(max(.3,tn-ti),130,3600,822),.30); s.m(max(ti,tn-.8),gonfle(min(.78,tn-ti),823),.26); s.coupe(tn,b+9,'me',.006); y=s.rend(1.05,1.,.14,.10,1.6,fin=tn-.01)
    fin=Sec(tn,b,.4); fin.e(tn,tempete(.5,824),.50); fin.e(tn,impact(825,1.),.85); fin.m(tn,cuivres(F_('D1 D2 A2'),.34,826,.9,.01),.36); OUT.append((a,y)); OUT.append((tn,fin.rend(1.,1.,.10,.10,1.)))
bande.SECTIONS=[bougie_,siege_,creperie_,suie_,eternueur_,bailleur_,baille_,aveugles_,anneaux_,compte_,maths_,regonfle_]
if __name__=='__main__': bande.principal(sys.argv[1:])
