"""Bande son de la partie 4 : le cercle, Suie contre neuf, la voix, la ville à l'envers, la vague, la lune soufflée, Maman.   PARTIE=p4 python bande4.py [section…]"""
import os; os.environ['PARTIE']='p4'
import bande; from bande import *
import random,bruits as B, bande3 as T3
from bande3 import coup_feu,envol,soufflee,pas_tuiles,gigue,verres
import importlib; bande.SECTIONS=[]
if bande.PART!='p4': raise SystemExit('à lancer seul : PARTIE=p4')
R=lambda p,t=0.: s0(p)+t
def coeur_foule(sec,t,g=.9):
    """mille voix : celles de Suie et d'Yvon (prises enregistrées), décalées, un peu plus graves ou plus aiguës, sur une foule synthétique"""
    import soundfile as sf; r=rng(77); D='/home/user/anime/audio/extra/'
    for k,nom in enumerate(('u11','y08')*9):
        f=D+nom+'.wav'
        if not os.path.exists(f): break
        x,sr=sf.read(f); p=r.uniform(.84,1.18); y=np.interp(np.arange(0,len(x),p),np.arange(len(x)),x); sec.e(t+r.uniform(-.03,.09),lp(y,r.uniform(3500,8000)),g*r.uniform(.10,.22),r.uniform(-.9,.9))
    sec.e(t,crowd(1.5,16,'eoa',150,470,78,1.05,.8),.20*g); sec.e(t+.02,crowd(1.4,14,'aoe',230,620,79,1.08,.8),.14*g)
# ================================================================ 1. le cercle
def cercle_():
    a,b=0.,s0('o04'); s=Sec(a,b,1.4); c2,c3=s0('o02'),s0('o03'); s.e(0,wind(b+.1,240,900,1),.24); s.m(0,bourdon(36.7,c3+.14,2,.45),.42); s.m(0,coup_sourd(3,1.1),.64); s.m(0,bell(N('D3'),4.,4,.7),.30); s.m(.05,cordes(F_('D3 G#3 D4 D#4'),c3,.8,.03,.45,5,((0,.2),(.7,.5),(1,1.)),10.),.26)
    for k in range(9): s.m(.12+.11*k,choeur([N('D3 F3 G#3 A3 D4 F4 G#4 A4 D5'.split()[k])],c3-.2-.11*k,'o',10+k,.05,.05),.045,(-.8,.8)[k%2]*(k/9)); s.e(.12+.11*k,cloth(.18,20+k),.12,(-.8,.8)[k%2])
    for i,x in enumerate(('D5','C#5','A4')): s.m(w('v07')+i*.30,boite(N(x),30+i),.20); s.m(w('v07','Nous')+i*.30,boite(N(x)/2,33+i),.20)
    [s.e(.3+.62*k,coeur(k),.32) for k in range(int((c3-.4)/.62))]; s.e(c3-.45,B.inspire(.55,36),.55); s.m(c3-.5,riser(.62,150,2600,37),.24); s.coupe(c3+.12,c3+.14,'m',.01)
    for k in range(5): s.e(c3+.12+.02*k,tempete(1.1,40+k),.36,(-.8,.8)[k%2]*(k/5))
    s.e(c3+.12,B.souffle(1.,46,280,2500,.3),.60); s.m(c3+.14,cuivres(F_('D2 G#2 D3 D#3'),.8,47,1.2,.01),.42); s.m(c3+.14,taiko(48,1.7,48),.60); s.e(c3+.50,fouet(.26,49,(.8,-.4)),.66); s.e(c3+.56,B.embrase(.5,50),.34); s.e(c3+.62,B.helice(.45,6.,3.,51,2,(-.2,.5)),.40); s.e(b-.30,fouet(.34,52,(.3,-.2)),.50); OUT.append((a,s.rend(1.,.98,.18,.10,1.8,fin=b+.05)))
# ================================================================ 2. à l'abri : « c'est fait pour éclairer »
def abri_():
    a,b=s0('o04'),s0('o07'); s=Sec(a,b,1.); c5,c6=s0('o05'),s0('o06'); t2=w('u09',"C'est",0.,1); t3=w('u09','éclairer'); s.e(a,lp(wind(b-a,200,700,60)[:,0] if wind(1,1,2,0).ndim==2 else wind(b-a,200,700,60),900),.30); s.e(a,thud(80,.3,1.,61),.60); s.e(a+.02,B.bois(62,240),.40); s.e(a+.05,B.eboulis(.6,63,40),.16); [s.e(a+.2+.55*k,coeur(70+k),.26) for k in range(int((c6-a-.2)/.55))]
    s.m(a+.05,cordes(F_('E3 B3'),c5-a,.2,.05,.35,64,None,12.),.18); s.m(c5,cordes(F_('E3 C4 E4 A#4'),c6-c5,.03,.05,.6,65,((0,.5),(1,1.)),14.),.24); s.e(a,B.brasier(b-a,66,.1,.1),.07); d=t2-c6
    # la gigue de Suie, toute lente : accordéon seul, puis les cordes ; elle décide
    q=max(.20,(b-c6)/16)
    for i,(x,l) in enumerate((('E5',2),('B4',1),('E5',1),('F#5',1),('G5',1),('F#5',2),('D5',1),('A4',2),('D5',1),('E5',1),('G5',1),('B5',2))):
        k=sum(v for _,v in (('E5',2),('B4',1),('E5',1),('F#5',1),('G5',1),('F#5',2),('D5',1),('A4',2),('D5',1),('E5',1),('G5',1),('B5',2))[:i]); s.m(c6+.10+k*q,accordeon([N(x),N(x)/2],q*l*.95,80+i,.5),.17); s.m(c6+.10+k*q,boite(N(x),90+i),.13,.2)
    for k,(h,l) in enumerate((('E2 B2 G3 B3',6),('D2 A2 F#3 A3',5),('C3 G3 C4 E4',5))): z=c6+.10+(0,6,11)[k]*q; s.m(z,cordes(F_(h),l*q+.1,.25,.2,.3,100+k),.20+.05*k)
    s.m(t2-.05,choeur(F_('E4 G4 B4'),b-t2,'u',103,.4,.05,'a'),.16); s.e(t2+.45,B.embrase(.9,104),.34); s.e(t2+.5,B.helice(max(.3,b-t2-.5),1.2,6.,105,2,(-.3,.4)),.42); s.m(b-.75,riser(.73,220,3800,106),.24); s.m(b-.7,gonfle(.68,107),.22); s.e(t3-.10,fouet(.26,108),.30); s.coupe(b-.03,b,'m',.006); OUT.append((a,s.rend(1.,.95,.18,.09,1.7,fin=b+.03)))
# ================================================================ 3. Suie contre neuf : deux mains, deux flammes, la roue de feu ; puis le silence
def suie_neuf_():
    a,b=s0('o07'),s0('o09'); s=Sec(a,b,1.2); c8=s0('o08'); ha,hop,yah,ra=w('u140'),w('u141'),w('u142'),w('u10'); tb=ha+.33; tv=hop+.05; th=hop+.70; ts=th+.26; tl=ts+.50; tw=yah-.02; tf=yah+.98; tz=w('u10',end=True)+.02; NB=2*max(1,round((c8-a)/.66)); q=(c8-a)/NB; cr=q/3
    s.m(a,cuivres(F_('E2 E3 B3 E4 G4'),.5,110,1.2,.01),.44); s.m(a,cymb(1.8,111),.24); s.m(a,grosse(112),.8); [gigue(s,a+2*k*q,k,cr,1.,1.05 if a+2*k*q<tf else .8) for k in range(NB//2)]; s.e(a,wind(c8-a,280,1100,113),.18); s.e(a,B.helice(c8-a,4.,7.,114,2,(-.5,.5)),.26)
    for k,(t,g) in enumerate(((a+.30,.5),(ha-.05,.7),(tb-.14,.6),(tv-.16,.8),(th-.18,.6),(ts-.05,.5),(tf-.2,.5))): s.e(t,fouet(.28,120+k,((-.8,.6),(.8,-.6))[k%2]),g)
    s.e(tb,impact(130,.8),.75); s.e(tb,B.bois(131,520),.5); s.e(tb+.05,creak(.42,300,900,132),.24); s.m(tb+.02,accordeon(F_('E4 F4 A#4'),.16,133,.9),.26); s.e(tv,impact(134,1.),.85); s.e(tv,B.embrase(.8,135),.5); s.e(tv+.04,wood(200,.3,136),.5); envol(s,tv+.05,137,.9,1.,-.4); s.e(th+.02,cling(138),.34); s.e(th+.02,impact(139,.7),.5); s.e(ts,B.glisse(.45,140,900),.24); s.e(tl,thud(80,.3,1.,141),.6); s.e(tl,B.frotte(.4,142,1500,2500,.02,.2),.14)
    # la roue de feu
    d=tf-tw; s.e(tw,B.embrase(1.2,150),1.); s.e(tw,B.helice(d,7.,15.,151,2,(-.7,.7)),.95); s.e(tw,B.brasier(d+.1,152,.03,.1),.62); s.m(tw,choeur(F_('E4 G4 B4 E5'),d,'a',153,.03,.04),.40); s.m(tw,cuivres(F_('E2 B2 E3 G3 B3 E4'),d,154,1.25,.01),.48); s.m(tw,cymb(2.,155),.28); [s.m(tw+k*d/12,taiko(56+3*(k%4),1.2,160+k),.34) for k in range(12)]; [s.e(tw+.02+.13*k,B.crepite(.3,70,170+k),.20,(-.8,.8)[k%2]) for k in range(7)]; [envol(s,tw+.16+.14*k,180+k,.8,.7,(-.8,.8)[k%2]) for k in range(5)]
    s.e(tf,B.souffle(.24,190,400,2400,.3),.44); s.e(tf+.02,pouf(191,.2),.40); s.m(tf,cordes(F_('E4 F4'),max(.2,ra-tf),.02,.05,.6,192,None,15.),.16); s.coupe(tf+.02,tf+.30,'m',.05,.35); s.e(tz-.05,tempete(.8,193),.70); s.e(tz-.03,B.souffle(.5,194,300,2600,.3),.5); s.e(tz+.12,pouf(195,.22),.6); s.e(tz+.14,cire(.5,196),.7); s.coupe(tz+.14,c8+9,'m',.02)
    s.e(c8+.02,cire(.3,197),.35); s.e(c8+.30,wood(620,.22,198),.62); s.e(c8+.44,wood(560,.16,199),.40); s.e(c8+.54,wood(520,.12,200),.26); s.e(c8,wind(b-c8,220,600,201),.14); s.e(c8+.50,B.bois(202,300),.20); s.m(c8+.62,pizz(N('E2'),203),.5); s.e(c8+.62,cloth(.2,204),.24); OUT.append((a,s.rend(.88,1.,.13,.09,1.5,fin=b+.05)))
# ================================================================ 4. la cachette ; la voix
def cachette_():
    a,b=s0('o09'),s0('o12'); s=Sec(a,b,1.6); c10,c11=s0('o10'),s0('o11'); t2=w('g02','me')-.12; t3=w('g02','tous'); s.e(a,wind(c11-a,220,700,210),.18); s.m(a,cordes(F_('D3 A3 D4 F4'),w('g02','Il',0.,1)-a,.6,.3,.25,211),.22); q=.36
    for i,x in enumerate(('A5','F5','D5','E5','F5','C5','A4')): s.m(a+.20+i*q,boite(N(x),212+i),.18) if a+.20+i*q<t2 else None
    tp=w('g02')-.12; ta_=max(tp+.30,w('g02','regonflent')-.30); s.e(tp-.36,B.inspire(.34,260),.22); s.e(tp-.02,B.souffle(.34,261,380,2300,.3),.46); s.e(tp+.10,pouf(262,.24),.46); s.m(tp+.10,accordeon([N('D2'),N('A2'),N('F3')],.42,263,.9),.20); s.e(tp+.34,cloth(.4,264),.24); s.e(ta_,fouet(.34,265,(.4,-.3)),.36)
    for k in range(4): t=a+.25+.55*k; s.e(t,B.sifflet(300+40*k,640+60*k,.20,220+k,.02),.06,.4); s.m(t+.10,accordeon([N('D3')*2**(k/6),N('A3')*2**(k/6)],.12,224+k,.8),.07,.4)                 # au-dessus, ça se regonfle encore
    s.m(t2,cordes(F_('A#2 F3 A#3 D4'),c10-t2,.2,.1,.4,230),.24); s.m(t3,pizz(N('A#2'),231),.5); [s.e(a+.2+.8*k,coeur(232+k),.24) for k in range(int((c10-a)/.8))]
    z=w('z01'); s.coupe(c10-.02,c10+.02,'m',.04); s.m(c10+.05,choeur(F_('A4 D5 E5'),c11-c10,'u',240,.5,.1),.13); s.m(z-.05,mixat(2.,[(i*.05,harpe(f,241+i),.2) for i,f in enumerate(F_('D5 E5 A5 D6'))]),.7); s.e(z-.1,glace(1.,245),.08); s.m(w('z01','Tous'),boite(N('D6'),246),.22); s.m(w('z01','Tous')+.14,boite(N('A5'),247),.18); s.e(w('z01','Tous')+.30,fouet(.18,248,(-.3,.4)),.24); s.e(c11-.75,cloth(.5,249),.28,.4)
    s.e(c11-.12,B.tuile(250),.4); s.e(c11,fouet(.4,251,(-.3,.3)),.5); s.e(c11,wind(b-c11,500,3000,252),.55); s.e(c11,B.sifflet(1500,380,b-c11,253),.14); s.m(c11,riser(b-c11,3000,200,254),.16); [s.e(c11+.15+.16*k,B.bois(255+k,360-40*k),.34,(-.6,.6)[k%2]) for k in range(4)]; OUT.append((a,s.rend(1.,.95,.22,.12,2.,fin=b+.02)))
# ================================================================ 5. la crêperie ; « on retourne toute la ville »
def creperie2_():
    a,b=s0('o12'),s0('o17'); s=Sec(a,b,1.4); c13,c14,c15,c16=[s0(x) for x in ('o13','o14','o15','o16')]; tl=a+.12; tm=w('y06','marche')-.02; tt_=w('g03','toute'); tv=w('g03','ville'); td=w('g04','durer')
    s.e(tl,thud(62,.5,1.3,260),.9); s.e(tl,B.pouf(1.4,261,.8),.62); s.e(tl,wood(210,.3,262),.4); s.e(tl+.10,B.eboulis(.9,263,56),.34); s.e(tl+.60,B.toussote(264),.40); s.e(a,B.brasier(c14-a,265,.1,.1),.08); s.m(a+.7,cordes(F_('D3 A3'),c13-a-.6,.3,.2,.2,266),.14)
    s.m(c13,cordes(F_('A#2 F3 A#3 D4'),tm-c13+.05,.2,.15,.28,267),.20); s.e(tm-.02,fouet(.30,268,(-.3,.3)),.44); s.e(tm-.03,poele(269),.10); q=max(.16,min(.24,(c14-tm)/5.5))
    for x,f,d in MOTIF: s.m(tm+.05+x*q,boite(N(f),int(x*4)+270),.34,.1); s.m(tm+.05+x*q,harpe(N(f)/2,int(x*4)+275),.16)
    s.m(tm+.05,cordes(F_('D3 A3 F#4 A4'),c14-tm,.12,.08,.4,280),.22); s.e(tm+.88,mixat(.4,[(0,cloth(.18,281),.7),(0,poele(282),.35)]),.40) if tm+.9<c14+.3 else None
    # la phrase du plan : le motif à l'envers, tout l'orchestre
    s.m(c14,cordes(F_('D3 A3 D4 F#4'),tt_-c14,.05,.03,.6,283,((0,.4),(1,1.)),14.),.26); q2=max(.10,(c15-tt_)/5.2)
    for x,f,d in MOTIF_INV: s.m(tt_+x*q2,cuivres([N(f),N(f)/2],q2*d*.95,int(x*4)+284,1.15,.012),.30); s.m(tt_+x*q2,spic([N(f)],int(x*4)+290,.2),.24)
    s.m(tt_,choeur(F_('D4 F#4 A4 D5'),c15-tt_-.05,'a',295,.05,.08),.26); s.m(tt_,taiko(56,1.5,296),.5); s.m(tv,grosse(297),.7); s.m(tv,cymb(1.4,298),.18); s.e(tt_-.05,fouet(.36,299,(-.6,.6)),.44); s.coupe(c15-.04,c15,'m',.02)
    s.m(c15,cordes(F_('B2 F#3 B3 D4'),c16-c15,.10,.15,.28,300),.22); [s.m(c15+.1+i*.42,boite(N(x),301+i),.17) for i,x in enumerate(('F#5','D5','B4','A4')) if c15+.1+i*.42<c16]; s.e(w('y07','anneau')-.05,ting(306),.16); s.e(c15,B.brasier(b-c15,307,.1,.1),.06)
    s.m(c16,cordes(F_('G2 D3 G3 B3'),td-c16,.10,.10,.36,308),.24); s.m(td,cordes(F_('A2 E3 A3 C#4 E4'),b-td,.05,.05,.6,309,((0,.5),(1,1.))),.28); s.m(td,choeur(F_('A3 C#4 E4'),b-td,'a',310,.2,.05),.16); s.m(b-.5,gonfle(.48,311),.18); [s.e(td+.12+.17*k,footstep(312+k),.36) for k in range(4) if td+.12+.17*k<b]; s.e(td+.34,creak(.4,240,420,316),.22) if td+.4<b else None; OUT.append((a,s.rend(1.,.98,.17,.10,1.7,fin=b+.04)))
# ================================================================ 6. le mot passe, les rues s'éteignent
def rumeur_():
    a,b=s0('o17'),s0('o21'); s=Sec(a,b,1.4); c18,c19,c20=s0('o18'),s0('o19'),s0('o20'); te=w('g05','envers'); lien=(te-a-.10-.06)/4.; tk=[a+.06+lien*k for k in range(5)]; tf=[max(tk[k]+.62,te+.10+.20*(4-k)) if k<5 else te+.02 for k in range(6)]; q,n=pas_de(a,c18,.21); L='D3 A3 F3 A3 E3 A3 F3 G#3'.split()
    for i in range(n): s.m(a+i*q,pizz(N(L[i%8]),320+i),.44); (i%2==1) and s.m(a+i*q,tic(i),.07); (i%8==0) and s.m(a+i*q,cordes([N('D2'),N('A2')],q*6,.05,.15,.4,330+i),.12)
    for k,t in enumerate(tk): s.e(t,crowd(max(.3,lien*.9),3,'ie',420,900,340+k,1.02,.2),.05,-.7+.3*k); s.e(t,hp(pn(max(.3,lien*.9),345+k),3800)*(.5+.5*np.sin(np.arange(int(max(.3,lien*.9)*SR))/SR*2*np.pi*9))**2*.12,.40,-.7+.3*k); s.e(t-.03,creak(.12,900,1300,350+k),.06,-.7+.3*k)     # psst, psst…
    for k,t in enumerate(sorted(tf)): s.e(t-.04,fouet(.14,360+k),.20,.7-.25*k); s.e(t+.06,B.bois(366+k,700-50*k),.30,.7-.25*k); s.m(t+.06,boite(N('D6 A5 F5 E5 D5 A4'.split()[k]),372+k),.24,.7-.25*k); s.e(t+.08,pouf(378+k,.14),.24,.7-.25*k)
    tu=sorted(te+.66+.16*abs(4-i) for i in range(1,8)); [(s.e(t+.06,B.bois(470+k,820-40*k),.20,(-.5,.5)[k%2]),s.m(t+.06,boite(N('A5 C6 D6 E6 F6 A6 D7'.split()[k]),476+k),.17,(-.5,.5)[k%2])) for k,t in enumerate(tu) if t<c18-.1]; tr1=min(te+1.55,c18-.42); s.e(tk[4]+lien*.6,fouet(tr1-tk[4]-lien*.6,484,(-.8,.8)),.46); s.e(tk[4]+lien*.6,wind(tr1-tk[4]-lien*.6+.3,260,1500,485),.22); [s.m(tk[4]+lien*.6+.10+.085*i,harpe(N(x),486+i),.20,-.6+.13*i) for i,x in enumerate('A5 F5 D5 A4 F4 D4 A3 F3 D3 D3'.split())]; s.m(tr1-.06,coup_sourd(496,.7),.42)     # la caméra fait un demi-tour : toute la rue est à l'envers
    y=w('y09'); s.m(c18,cordes(F_('D3 A3'),c19-c18,.1,.05,.3,384,None,11.),.13); [s.m(c18+.05+.26*i,pizz(N(x),385+i),.40) for i,x in enumerate(('D3','F3','E3','G#3','A3')) if c18+.05+.26*i<c19]; t=c19+.16; s.e(t-.06,wood(240,.2,390),.4); s.e(t,fouet(.42,391,(-.5,.5)),.60); s.e(c19+.40,clank(392),.20); tp_=c19+.86; s.e(tp_,wood(180,.3,393),.62); s.e(tp_,crash(.5,8,394,.5),.42); s.e(tp_+.02,verres(.3,395,8),.30); s.m(tp_+.04,pizz(N('D2'),396),.6); s.e(tp_+.22,cling(397),.16)            # il retourne la table avec lui
    # la grande bougie bascule ; la ville s'éteint, rue par rue
    t0,t1=c20+.10,c20+.86; s.m(c20,bourdon(36.7,b-c20,400,.45),.42); s.e(t0,creak(t1-t0,70,130,401),.44); s.e(t0,wind(t1-t0,120,700,402),.40); s.e(t1,boom(1.6,40,403),.62); s.m(t1,coup_sourd(404,1.),.62); s.m(c20,cordes(F_('D3 F3 A3 D4'),t1-c20,.2,.05,.4,405),.20); G='D4 C4 A3 G3 F3 D3 A2'.split()
    for k in range(7): t=t1-.06+.17*k; s.e(t,pouf(410+k,.24),.44,(-.6,.6)[k%2]*(1-k/8)); s.m(t,cordes([N(G[k]),N(G[k])*1.5],.30,.01,.10,.4,420+k),.22); s.m(t,taiko(66-4*k,1.2,430+k),.40); s.e(t+.02,zap(.22,900-90*k,90,440+k),.05)
    s.coupe(t1+1.02,b+1,'m',.25,.12); s.e(t1+1.1,B.goutte_(450),.18,.3); OUT.append((a,s.rend(.96,1.,.20,.13,2.,fin=b+.04)))
# ================================================================ 7. la cire chaude, sans un cri ; ils arrivent
def cire_():
    a,b=s0('o21'),s0('o25'); s=Sec(a,b,1.4); c22,c23,c24=s0('o22'),s0('o23'),s0('o24'); tc=w('g06','cire'); ti=w('g06','interdit'); r=random.Random(8); s.e(a,wind(b-a,160,420,460),.14); s.m(a,cordes(F_('D2 A2'),b-a,.6,.2,.2,461),.12)
    # la foule : des gouttes partout ; puis quatre visages : la goutte tombe, « mmh ! » ; sur la mamie, elle tinte dans une assiette
    T0=tc-.42; der=min(.66,(c22-T0)*.36); pas_=(c22-T0-der)/3; tr_=min(.14,pas_*.34); ar=[T0+k*pas_+(tr_ if k else 0.) for k in range(4)]; tk=[q_-.02 for q_ in ar[:-1]]+[ar[-1]+.08]
    for k in range(10): s.e(a+.12+(T0-a-.2)*k/10,B.goutte_(462+k),.15,r.uniform(-.8,.8))
    for k,t in enumerate(tk):
        if k: s.e(T0+k*pas_-.02,fouet(.16,900+k),.16,(-.4,.4)[k%2])
        s.e(t-.13,B.goutte_(480+k),.20)
        if k<3: s.e(t,hp(pn(.24,480+k),2800)*np.exp(-tt(.24)/.07)*.34,.42); s.e(t+.04,lp(voc((330,190,300)[k],max(.2,pas_-.08),'u',520+k,(420,250,380)[k],.01,.08,.10),700),.24,(-.25,.25)[k%2]); s.m(t+.03,pizz(N(('D4','F4','G#4')[k]),500+k),.34)
        else: s.e(t,B.ting(505),.30); s.e(t+.012,modal([2240,3650,5900],[.16,.09,.05],[1,.5,.25],.5,506,.2,(3000,9000),.002),.22); [s.m(t+.10+.07*j,boite(N(x),507+j),.24) for j,x in enumerate(('A5','D6'))]
    t=c22+.42; tb=t+.38; s.e(c22+.02,B.goutte_(530),.20); s.e(c22+.08,B.sifflet(1700,520,max(.2,t-c22-.08),531),.12); s.e(t,splash(.25,532),.24); s.e(t+.01,hp(pn(.5,533),2600)*np.exp(-tt(.5)/.16)*.35,.55); s.coupe(t,tb,'m',.02,.2); s.e(tb,B.bois(534,300),.40); s.e(tb+.03,lp(voc(420,max(.3,c23-tb-.05),'u',535,640,.02,.1,.12),650),.30); s.e(tb+.06,creak(max(.2,c23-tb-.1),500,900,536),.12); s.m(tb,pizz(N('A2'),537),.5)
    # les lanternes grincent, les capes frôlent le sol
    s.m(c23,bourdon(36.7,b-c23,540,.5),.36); s.m(c23,cordes(F_('D3 G#3 A3 D#4'),c24-c23,.3,.05,.4,541,((0,.3),(1,.9)),9.),.20); [s.e(c23+.06+.30*k,creak(.24,420+60*k,520+50*k,542+k),.13,(-.6,.6)[k%2]) for k in range(4)]; s.e(c23,cloth(.5,546),.20,-.5); s.e(c23+.45,cloth(.5,547),.20,.5)
    t=c24+.60; s.e(c24+.02,B.inspire(max(.3,t-c24-.06),548),.46); s.m(c24,cordes(F_('A3 A#3 E4'),t-c24,.03,.02,.8,549,((0,.3),(1,1.)),16.),.24); s.e(c24+.05,verres(.45,550,10),.12); s.coupe(t-.01,t+.02,'m',.01); s.e(t,mixat(.4,[(.008*k,thud(130+12*k,.12,.8,551+k),.4) for k in range(8)]),.8); s.e(t,cloth(.2,560),.4); s.e(t+.14,lp(voc(260,.16,'u',561,200,.01,.08),500),.30); s.m(t+.05,pizz(N('D2'),562),.6); OUT.append((a,s.rend(1.,1.,.20,.12,2.,fin=b+.05)))
# ================================================================ 8. « Bonsoir. » … « Bonne nuit, petit. » … « Maintenant ! »
def bonsoir_():
    a,b=s0('o25'),s0('o28'); s=Sec(a,b,.8); c26,c27=s0('o26'),s0('o27'); g=w('g07'); tf=g-.26; v=w('v08'); te=w('v08',end=True); tg=te+.10; m_=w('g08'); s.e(a,wind(b-a,140,360,570),.10); s.m(a,bourdon(36.7,b-a,571,.35),.30); s.e(tf-.02,B.allume(572,1.),.66); s.e(tf+.05,B.brasier(c26-tf,573,.1,.1),.14); s.m(tf,boite(N('D5'),574),.30); [s.m(g+i*.17,boite(N(x),575+i),.26) for i,x in enumerate(('D5','F#5','A5'))]
    s.m(c26,cordes(F_('D2 A2 D3 G#3'),tg-c26,.2,.04,.4,580,((0,.3),(1,.8)),9.),.24); tk_=[c26+.02+.085*k+(.10 if k>5 else 0.) for k in range(8)]; cote=(.5,-.5,.9,-.9,.7,-.7,.4,-.4); [(s.e(t,fouet(.20,581+k,(cote[k],cote[k]*.4)),.30),s.e(t+.10,cloth(.20,760+k),.20,cote[k]),s.e(t+.13,creak(.12,520+60*k,300,768+k),.10,cote[k]),s.m(t+.14,pizz(N('D3 D#3 E3 F3 F#3 G3 G#3 A3'.split()[k]),776+k),.34,cote[k])) for k,t in enumerate(tk_)]; [(s.e(t,footstep(784+4*h+j),.16,cote[6+h]),s.m(t+.05,pizz(N(('A5','F5')[h]),792+4*h+j),.13,cote[6+h])) for h in (0,1) for j in range(1,8) for t in [tk_[6+h]+(j-.5*h)/2.1] if t<tg]; s.e(c26+.1,creak(.5,140,220,590),.14); [s.m(v+i*.30,boite(N(x),591+i),.22) for i,x in enumerate(('D5','C#5','A4'))]
    for k in range(9): s.e(tg-.10+.03*k,creak(max(.3,c27-tg+.1),200+30*k,520+60*k,600+k),.07,(-.8,.8)[k%2]*(k/9)); s.e(tg+.02*k,B.inspire(max(.35,c27-tg),610+k),.18,(-.8,.8)[k%2]*(k/9))
    s.m(tg-.1,cordes(F_('D3 G#3 D4 D#4 A4'),b-tg+.05,.1,.02,.8,620,((0,.3),(1,1.)),15.),.30); s.m(tg,riser(max(.3,m_-tg),160,2600,621),.22); [s.e(tg+.12*k,coeur(622+k),.40) for k in range(int(max(0,m_-tg)/.30))]; s.coupe(m_-.06,m_-.02,'me',.01); s.m(m_,coup_sourd(630,1.2),.74); s.e(m_,B.embrase(.6,631),.30); s.m(m_+.05,riser(max(.2,b-m_-.05),300,4200,632),.34); s.m(m_+.05,gonfle(max(.2,b-m_-.05),633),.28); s.e(m_+.12,fouet(.34,634),.40); s.coupe(b-.03,b,'me',.006); OUT.append((a,s.rend(1.,1.,.16,.10,1.6,fin=b+.01)))
# ================================================================ 9. RETOUR DE FLAMME : l'ouragan, le stade, le demi-tour, la vague, les quilles
def vague_():
    a,b=s0('o28'),s0('o34'); s=Sec(a,b,1.6); g=w('g09')-.04; c=[s0(x) for x in ('o29','o30','o31','o32','o33')]; tr=c[2]+.72; to=c[3]; tq=c[4]+.40
    coeur_foule(s,g,1.1); s.e(g,B.embrase(1.6,640),1.); s.e(g,boom(1.8,44,641),.9); [s.e(g+.03+.045*k,B.allume(642+k,.8+.05*k),.30,(-.8,.8)[k%2]) for k in range(12)]; [s.e(g+.02+.05*k,fouet(.16,660+k,((-.8,.2),(.8,-.2))[k%2]),.18) for k in range(9)]
    # musique : ré majeur héroïque, le motif à l'envers aux cuivres et au chœur, galop de cordes ; un silence avant chaque grand choc
    AC=[('D2','D4 F#4 A4 D5'),('G2','D4 G4 B4 D5'),('A2','E4 A4 C#5 E5'),('B1','D4 F#4 B4 D5'),('G2','G4 B4 D5 G5'),('A1','A4 C#5 E5 A5')]; bord=[g,c[0],c[1],c[2],tr,to,tq]; MEL_=[('D5','F#5','A5'),('B5','A5','G5'),('A5','C#6','E6'),('D6','C#6','B5'),('B5','D6','G6'),('A5','C#6','E6')]
    for k in range(6):
        t0,t1=bord[k],bord[k+1]-(.05 if k in(3,5) else 0.); n_=max(4,int(round((t1-t0)/.115))); q=(t1-t0)/n_; ba,ar_=AC[k]; n=F_(ar_); u=k/5
        for i in range(n_): t=t0+i*q; s.m(t,spic([n[(0,1,2,3,2,1,2,1)[i%8]]],700+k*20+i,.13),(.20+.08*u)*(1.25 if i%4==0 else 1.),.3*math.sin(i)); (i%2==0) and s.m(t,taiko((52,78,60,88)[(i//2)%4],1.2,k*9+i),(.50,.24,.40,.26)[(i//2)%4]*(1+.2*u)); (i%4==0) and s.m(t,cordes([N(ba),N(ba)*2],q*3.7,.01,.05,.9,k*9+i),.24)
        s.m(t0,cuivres([x/2 for x in n[:3]]+[N(ba)*2],(t1-t0)*.92,720+k,1.2,.012),.34); s.m(t0,choeur(n,(t1-t0)*.98,'a',730+k,.03,.06),.30+.08*u); s.m(t0,grosse(740+k),.80); s.m(t0,cymb(1.6,750+k),.22); m=MEL_[k]; [s.m(t0+j*(t1-t0)/3,cuivres([N(x),N(x)/2],(t1-t0)/3*.95,760+k*4+j,1.25,.01),.26+.05*u) for j,x in enumerate(m)]
    s.e(c[0],tempete(1.2,800),.60); s.e(c[0],wind(tr-c[0],400,2600,801),.62); s.e(c[0],B.helice(tr-c[0],2.,6.,802,2,(-.7,.7)),.50); [s.e(c[0]+.02*k,B.souffle(1.2,803+k,280,2400,.4),.14,(-.8,.8)[k%2]) for k in range(9)]; s.e(c[0]+.2,B.brasier(tr-c[0]-.2,815,.5,.1),.40)       # l'ouragan aspire le feu
    for k,t in enumerate((.06,.20,.34,.48,.62,.76,.90)): s.e(c[1]+t,thud(70+6*k,.3,1.2,820+k),.60); s.e(c[1]+t,B.embrase(.5,830+k),.34,(-.6,.6)[k%2]); s.e(c[1]+t,zap(.16,200+60*k,1400+200*k,840+k),.05)                                                          # la ville s'allume, anneau par anneau : boum, boum, boum
    s.e(c[1]+.40,creak(.35,70,140,850),.34); s.e(c[1]+.72,boom(1.6,38,851),.85); s.e(c[1]+.66,B.embrase(1.4,852),.80)                                                                                                  # la grande bougie se retourne
    s.e(c[2]+.10,B.embrase(1.2,853),.90); s.e(c[2]+.10,B.sifflet(180,1400,.60,854,.01),.10); s.e(c[2]+.34,crowd(.6,9,'aoe',180,480,855,1.1,.7),.10); s.coupe(tr-.05,tr,'me',.008); s.e(tr,fouet(.5,856,(-.9,.9)),.9); s.e(tr,impact(857,1.1),.85); s.e(tr,tempete(1.1,858),.60)                       # il prend feu, il fait demi-tour
    d=tq-to; s.e(to-.1,B.brasier(d+.2,860,.2,.1),1.); s.e(to,lp(pn(d+.1,861),160)*np.linspace(.5,1.2,int((d+.1)*SR))*.8,.50); s.e(to,wind(d,200,900,862),.60); s.e(to,mixat(d+.3,[(.09*k,footstep(870+k),.7) for k in range(int(d/.09))]),.34); s.e(to+.05,crowd(d,9,'aoe',300,760,880,1.12,.6),.13); s.e(to+.62,boom(1.4,36,881),.62); s.e(c[4]-.45,B.souffle(.55,882,160,1500,.8),.80); s.m(to,riser(d,120,3000,883),.20)                 # la vague
    s.coupe(tq-.05,tq-.004,'me',.01); s.e(tq,impact(890,1.2),1.); s.e(tq,mixat(.9,[(.014*k,wood(300+70*k,.35,891+k),.5) for k in range(9)]),.95); s.e(tq,crash(.7,12,900,.7),.34); s.m(tq,cuivres(F_('D2 A2 D3 F#3 A3 D4 F#4'),b-tq,901,1.25,.01),.60); s.m(tq,choeur(F_('D4 F#4 A4 D5 F#5'),b-tq+.1,'a',902,.02,.2),.44); s.m(tq,grosse(903),1.); s.m(tq,cymb(2.2,904),.34)                                    # strike !
    for k in range(9): ta=c[4]+(.88+.026*k if k<8 else .99); s.e(tq+.03*k,ballon(max(.3,ta-tq),910+k,1.),.07,(-.8,.8)[k%2]*(k/9)); s.e(ta,pouf(920+k,.14),.20,(-.4,.4)[k%2]); s.e(ta,boite(N('D6 E6 F#6 A6 B6 D7 E7 F#7 A6'.split()[k]),930+k),.13,(-.4,.4)[k%2])                                                                                                      # toc, toc, toc sur la lune
    OUT.append((a,s.rend(.68,.62,.14,.08,1.7,fin=b+.12)))
# ================================================================ 10. « J'ai raté quoi ? » ; neuf Souffleurs sur la lune ; atchoum
def vol_lune():
    """les quatre instants du vol de la caméra dans o37 (mêmes formules que le plan) : départ, arrivée, retour, rue"""
    c=s0('o37'); ta=w('x04','Atchoum')-c; a2=w('x04','Ah',0.,1)-c; z1=max(.62,min(a2-.04,ta-.72)); return c+max(.16,z1-.44),c+z1,c+ta+.30,c+ta+.56
def voix_lune(x,sr):
    """« Ah… » : une voix minuscule tant qu'on est dans la rue ; proche dès qu'on est sur la lune ; lointaine à nouveau au retour"""
    z0,z1,r0,r1=vol_lune(); t=np.arange(len(x))/sr; a,b=s0('o37')-.05,s0('o38')-.02; k=np.interp(t,[a-.02,a,z0+.05,z1,r0+.05,r1+.05,b,b+.02],[0,1,1,0,0,.75,.75,0]); return x*(1-k)+.42*k*lp(hp(x,350),1900)
def lune_():
    a,b=s0('o34'),s0('o38'); s=Sec(a,b,1.); c35,c36,c37=s0('o35'),s0('o36'),s0('o37'); t0=w('u12'); tj=w('u12',"J'ai"); te=w('u12',end=True); tl=t0+.36; s.e(max(a+.02,t0-.44),cire(.4,940),.60); s.e(t0-.20,B.embrase(.6,941),.60); s.e(t0-.03,fouet(.3,942,(-.4,.4)),.5); s.e(tl,thud(84,.3,1.,943),.6); s.e(tl,wood(230,.2,944),.34); s.m(t0,accordeon(F_('E4 G4 B4 E5'),.20,945,.9),.26); s.m(tl,pizz(N('E2'),946),.6); s.coupe(tl+.05,tl+.08,'m',.05); s.e(tl+.1,crowd(c35-tl,12,'aoe',200,520,947,1.03,.9),.05); [s.m(tj-.24+.24*i,pizz(N(x),948+i),.42) for i,x in enumerate(('B3','G3','E3'))]; s.e(te+.1,B.goutte_(951),.12) if te+.2<c35 else None
    q,n=pas_de(c35,c37,.27); CH=[('G2','B3 D4 G4'),('D2','A3 D4 F#4'),('E2','G3 B3 E4'),('C3','G3 C4 E4')]                          # une valse de foire, légère
    for i in range(n): h=CH[(i//3)%4]; s.m(c35+i*q,(pizz(N(h[0]),960+i) if i%3==0 else st(accordeon(F_(h[1]),.14,i,.6))),.60 if i%3==0 else .12); (i%3==0) and s.m(c35+i*q,taiko(60,.9,i),.22)
    for i,x in enumerate('D5 G5 B5 A5 F#5 D5 E5 G5 B5 C6 B5 G5'.split()[:n]): s.m(c35+i*q,boite(N(x),970+i),.24,.2); s.m(c35+i*q,flute_(N(x),q*.9,980+i),.08,-.2)
    s.e(c35,wind(c36-c35,500,1100,990),.05); [s.e(c35+.2+.3*k,lp(crowd(.3,5,'aoe',330,640,991+k,1.1,.6),1600),.10,(-.4,.4)[k%2]) for k in range(5)]; s.e(c36,crowd(c37-c36+.2,16,'aoe',200,520,996,1.03,.9),.11); s.e(c36,B.brasier(c37-c36,997,.1,.1),.08); [s.e(c36+.1+.33*k,noisette(k),.16,(-.7,.7)[k%2]) for k in range(6)]
    ta=w('x04','Atchoum'); tm=ta+.76; z0,z1,r0,r1=vol_lune(); A=[w('x04','Ah',0.,k) for k in (0,1)]; s.coupe(c37,c37+.05,'m',.05); [s.m(t,cordes([N('A3')*2**(k/6),N('E4')*2**(k/6)],(ta-t) if k else .4,.03,.04,.6,1000+k,((0,.3),(1,1.)),14.),.24) for k,t in enumerate(A)]; s.e(c37,wind(ta-c37,300,800,1002),.06); s.e(ta-.4,B.inspire(.38,1003),.30)
    # le vol jusqu'à la lune, les huit qui se bouchent les oreilles, le nez qui gonfle, le bouchon qui saute
    s.e(z0,fouet(z1-z0+.10,1020,(-.3,.2)),.72); s.m(z0,riser(z1-z0,180,2600,1021),.30); s.m(z1-.02,pizz(N('E3'),1022),.50); s.e(z1,cloth(.2,1023),.20); [(s.e(A[1]+.18+.05*k,cloth(.16,1024+k),.13,(-.8,.8)[k%2]),s.m(A[1]+.20+.05*k,pizz(N('B4')*2**(k/12),1032+k),.13,(-.7,.7)[k%2])) for k in range(8)]; [s.e(t,creak(.20,190+70*k,420+150*k,1040+k),.20) for k,t in enumerate((A[1]+.02,A[1]+.33,ta-.22))]
    s.coupe(ta-.04,ta,'me',.008); s.e(ta,tempete(1.6,1004),.95); s.e(ta,boom(1.4,46,1005),.66); s.m(ta,cuivres(F_('A2 E3 A#3'),.3,1006,1.2,.01),.34); s.e(r0-.04,fouet(r1-r0+.16,1050,(.2,-.3)),.62); s.e(r1,wind(.9,300,2200,1007),.40); [s.m(ta+.07+.035*k,B.sifflet(420+70*k,1500+110*k,.50,1060+k,.02),.055,(-.8,.8)[k%2]) for k in range(8)]; [s.e(r1+.02+.11*k,B.souffle(.12,1070+k,300,1500,.3),.22) for k in range(2)]; s.e(tm-.1,B.souffle(.3,1008,300,1800,.4),.44); s.e(tm,lp(pouf(1009,.4,1.),1200),.70); s.m(tm,boite(N('D4'),1010),.24); s.e(tm+.05,hp(pn(.9,1011),3000)*np.exp(-tt(.9)/.3)*.2,.30); s.coupe(tm+.02,tm+.04,'m',.02); s.m(tm+.22,pizz(N('A3'),1012),.36); s.m(tm+.41,pizz(N('F3'),1013),.36); s.m(tm+.60,pizz(N('D3'),1014),.44); OUT.append((a,s.rend(.98,1.,.15,.12,1.6,fin=b+.10)))
def noisette(k): return st(hp(rng(1100+k).standard_normal(int(.02*SR)),1500)*np.exp(-np.arange(int(.02*SR))/SR/.004)*.6)
# ================================================================ 11. dans le noir : « ils étaient pas dix ? » ; le dernier anneau roule ; zéro
def grillons(d,seed=0): n=int(d*SR); t=np.arange(n)/SR; return st(np.sin(2*np.pi*4300*t)*np.clip(np.sin(2*np.pi*27*t),0,1)*np.clip(np.sin(2*np.pi*1.7*t+seed)*3,0,1)*.5)
def noir_():
    a,b=s0('o38'),s0('o42'); s=Sec(a,b,1.6); c39,c40,c41=s0('o39'),s0('o40'),s0('o41'); s.e(a,grillons(c40-a,1),.045,.5); s.e(a,wind(b-a,160,420,1020),.12); s.e(a,B.brasier(c40-a,1021,.1,.1),.07); [s.m(w('g11','lune')+i*.2,boite(N(x),1022+i),.20) for i,x in enumerate(('A4','F4','D4'))]; s.m(w('g11',end=True)+.2,pizz(N('D3'),1025),.4) if w('g11',end=True)+.25<c39 else None
    td=w('u13','dix'); ti=w('u13','ils'); [s.m(float(t),pizz(N(x),1026+i),.34) for i,(t,x) in enumerate(zip(np.linspace(w('u13')+.34,ti+.30,5),('D4','E4','F4','G4','A4')))]; s.m(td,coup_sourd(1032,.8),.50); s.m(td,cordes(F_('D3 G#3 C#4'),c40-td,.1,.05,.4,1033,((0,.3),(1,1.)),10.),.22); s.coupe(c40-.02,c40+.02,'me',.03)
    # ding ; il roule ; une chaussure
    tb=c40+.16; ts=c41-.52; s.e(tb-.02,anneau(0.,.02,ts-tb,1034),.95); s.e(tb,ting(1035),.34); s.e(tb+.4,mixat(ts-tb,[(k*.045,metal(2350+240*math.sin(k*.9),.08,1040+k),.10) for k in range(int((ts-tb-.45)/.045))]),.60); s.e(ts-.02,footstep(1080),.72); s.e(ts,thud(58,.3,1.,1081),.55); s.e(ts+.01,metal(2100,.25,1082),.14); s.m(ts,coup_sourd(1083,.7),.40)
    z=w('g12'); ze=w('g12',end=True); s.m(z-.02,bell(N('D3'),3.5,1084,.6),.36); s.m(c41,cordes(F_('D2 A2 D#3 A3'),b-c41,.2,.05,.5,1085,((0,.3),(1,1.)),10.),.26); s.e(c41+.05,cire(max(.6,b-c41-.1),1086),.80); [s.e(c41+.10+.42*k,coeur(1090+k),.44) for k in range(int((b-c41)/.42))]; s.e(c41,B.brasier(b-c41,1095,.1,.1),.10); OUT.append((a,s.rend(1.02,1.,.22,.14,2.2,fin=b+.08)))
# ================================================================ 12. Maman
def maman_():
    a,b=s0('o42'),TOT; s=Sec(a,b,2.); c=[s0('o%d'%k) for k in range(43,49)]; D_=c[0]-a; tl=a+D_*.44; s.e(a,wind(c[2]-a,140,380,1100),.12); [s.e(a+.10+.24*k,footstep(1101+k),.30-.03*k) for k in range(3)]; s.e(a+.1,cloth(.7,1105),.18); s.m(a,bourdon(36.7,tl-a,1106,.3),.26); s.coupe(tl-.02,tl+.02,'m',.10); s.e(tl,cloth(.4,1107),.30); s.e(tl+.05,wood(900,.08,1108),.16); s.e(tl+.20,B.allume(1109,.7),.30); s.m(tl+.22,mixat(3.,[(i*.07,harpe(f,1110+i),.2) for i,f in enumerate(F_('D4 A4 D5 E5 F#5 A5'))]),.8); s.e(tl+.25,glace(1.2,1118),.07); s.m(tl+.2,cordes(F_('D3 A3 D4 F#4'),c[0]-tl,.6,.2,.25,1119),.20)
    # le motif, comme une berceuse
    q=.40; AIR_=[(0,'A5'),(1,'F#5'),(1.5,'D5'),(2.5,'E5'),(3,'F#5'),(4.5,'G5'),(5.5,'E5'),(6,'C#5'),(7,'D5'),(7.5,'E5'),(9,'F#5')]; f=c[1]-.05
    for x,n in AIR_: s.m(c[0]+.05+x*q,boite(N(n),int(x*4)+1120),.24) if c[0]+.05+x*q<f else None
    for k,h in enumerate(('D3 A3 D4 F#4','G2 D3 G3 B3','A2 E3 A3 C#4','B2 F#3 B3 D4')): t=c[0]+k*1.2; s.m(t,cordes(F_(h),min(1.35,max(.2,f-t)),.35,.3,.25,1130+k),.21) if t<f-.2 else None
    # « Maman ? » : plus un bruit
    s.coupe(c[1]-.04,c[2],'me',.10,0.); s.e(c[1]+.02,B.brasier(c[2]-c[1]-.02,1140,.1,.1),.045)
    tp,tq=c[2]+.55,c[2]+1.40; s.m(c[2],cordes(F_('D3 A3 D4 F#4'),tq-c[2],.8,.1,.3,1141,((0,.3),(1,1.))),.24); s.m(c[2]+.1,choeur(F_('D4 F#4 A4'),tq-c[2],'u',1142,.6,.2,'a'),.16); s.e(c[2]+.36,metal(2700,.4,1143),.10); s.e(tq-.02,ting(1144),.42); s.e(tq,B.embrase(.8,1145),.30); s.m(tq,mixat(2.5,[(i*.045,harpe(f_,1146+i),.2) for i,f_ in enumerate(F_('D4 A4 D5 F#5 A5 D6'))]),.8); s.m(tq,cordes(F_('D3 A3 D4 F#4 A4 D5'),c[3]-tq+.3,.08,.4,.55,1152),.34); s.m(tq,choeur(F_('D4 F#4 A4 D5'),c[3]-tq+.2,'a',1153,.1,.4),.24); s.e(tq+.10,cire(.6,1154),.62)
    for k,h in enumerate(('B2 F#3 B3 D4','G2 D3 G3 B3')): t=c[3]+.1+k*1.45; s.m(t,cordes(F_(h),min(1.6,max(.2,c[4]-t)),.3,.3,.3,1160+k),.24) if t<c[4]-.2 else None
    for x,n in ((0,'D5'),(1,'F#5'),(1.5,'A5'),(3,'G5'),(4,'F#5'),(5,'E5')): s.m(c[3]+.15+x*q,boite(N(n),int(x*4)+1165),.22) if c[3]+.15+x*q<c[4] else None
    te=c[5]+.62; v=c[4]
    for k,h in enumerate(('A2 E3 A3 C#4','D3 A3 D4 F#4')): t=v+k*1.2; s.m(t,cordes(F_(h),min(1.4,max(.2,te-t)),.3,.25,.25,1170+k),.22) if t<te-.2 else None
    for x,n in ((0,'A5'),(1,'F#5'),(1.5,'D5'),(2.5,'E5'),(3.5,'F#5')): s.m(v+.10+x*q*1.1,boite(N(n),int(x*4)+1175),.24) if v+.10+x*q*1.1<te-.05 else None
    s.e(c[2]+.3,B.brasier(te-c[2]-.3,1180,.3,.05),.05); s.coupe(te-.02,te+.02,'m',.05); s.e(te-.03,B.souffle(.22,1181,300,1300,.4),.22); s.e(te+.02,lp(pouf(1182,.3,1.),1500),.40); s.e(te+.10,cire(1.1,1183),.50)          # sa flamme s'éteint : plus rien que la cire
    s.m(te+.95,boite(N('A5'),1184,2.),.26); s.m(te+.95+q*1.3,boite(N('F#5'),1185,2.),.24); s.m(te+.95+q*2.1,boite(N('D5'),1186,2.5),.24); s.e(te+.4,wind(b-te-.4,140,360,1187),.14); s.m(te+.95,cordes(F_('D2 A2 D3'),b-te-.9,.5,.7,.2,1188),.18); OUT.append((a,s.rend(1.06,.98,.24,.13,2.6,fin=b-.02)))
bande.VOIX_FX=[voix_lune]
bande.SECTIONS=[cercle_,abri_,suie_neuf_,cachette_,creperie2_,rumeur_,cire_,bonsoir_,vague_,lune_,noir_,maman_]
if __name__=='__main__': bande.principal(sys.argv[1:])
