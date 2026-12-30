"""Bande son complète de l'épisode, calée sur la ligne de temps (voix réelle si elle existe, sinon provisoire)."""
import sys,os,time; sys.path[:0]=['/home/user/anime/eng','/home/user/anime/shots']
from bruits import *
from montage import decoupage
PART=os.environ.get('PARTIE','p1'); T,PL=decoupage(PART); S={n:(a,b) for n,a,b in PL}; TOT=T.total; w=lambda l,mot=None,off=0.,n=0,end=False: T.w(l,mot,off,n,end); s0=lambda n: S[n][0]; s1=lambda n: S[n][1]
class Sec:
    """une section : ses deux pistes (musique, bruitages), sa réverbération, son niveau"""
    def __init__(s,a,b,queue=1.6): s.a=a; s.b=b; s.M=Piste(b-a+queue); s.E=Piste(b-a+queue)
    def m(s,t,x,g=1.,p=0.): s.M.add(t-s.a,x,g,p)
    def e(s,t,x,g=1.,p=0.): s.E.add(t-s.a,x,g,p)
    def coupe(s,t0,t1,qui='me',rel=.03,k=0.): [q.coupe(t0-s.a,t1-s.a,rel,k) for c,q in (('m',s.M),('e',s.E)) if c in qui]
    def rend(s,gm,ge,wet=.14,wete=.08,d=1.6,fin=None):
        s.M.rev(wet,d,6500); s.E.rev(wete,1.2,7000)
        if fin is not None: s.M.coupe(fin-s.a,1e9,.06); s.E.coupe(fin-s.a+.10,1e9,.15)
        return s.M.y*gm,s.E.y*ge
def pas_de(t0,t1,approx):
    n=max(1,round((t1-t0)/approx)); return (t1-t0)/n,n
# ---------------------------------------------------------------- bruitages propres à l'épisode
def pouf(seed=0,d=.20,k=1.): n=int(d*SR); t=np.arange(n)/SR; return nrm(bp(pn(d,seed),500*k,3600*k)*np.exp(-((t-.05)/.05)**2)+.4*bp(pn(d,seed+1),200,900)*np.exp(-t/.06))
def cire(d=.6,seed=0):
    r=rng(seed); L=[(d*r.random()**.8,glass(r.uniform(1500,4800),.22,seed+i),r.uniform(.08,.30),r.uniform(-.7,.7)) for i in range(int(46*d))]+[(d*r.random(),tick(r.uniform(900,2600),seed+i),r.uniform(.15,.5),r.uniform(-.7,.7)) for i in range(int(40*d))]; return mixat(d+.4,L+[(0,creak(d,240,520,seed),.16),(0,st(hp(pn(d,seed),2600)*np.linspace(.2,1,int(d*SR))**2*.05),1.)])
def tonnerre(seed=0): return mixat(2.0,[(0,hp(rng(seed).standard_normal(int(.10*SR)),1200)*np.exp(-np.arange(int(.10*SR))/SR/.018),.75),(0,zap(.30,3800,180,seed),.30),(.02,crash(.5,5,seed,.8),.12),(.02,boom(1.8,52,seed),.60)])
def chaine(seed=0,n=8,d=.5): return jingle(d,seed,n)
def ballon(d=1.4,seed=0,loin=0.):
    """un ballon qui se dégonfle en volant partout"""
    n=int(d*SR); t=np.arange(n)/SR; u=t/d; r=rng(seed); f=520*(1+.45*np.sin(2*np.pi*1.7*t+.4)+.18*np.sin(2*np.pi*4.3*t))*(1+.6*u); fl=.55+.45*np.sign(np.sin(2*np.pi*(34+16*u)*t)); fl=lp(fl,300); x=(osc(f,'saw')*.6+osc(f*2.01,'square')*.25)*fl+.35*bp(r.standard_normal(n),1200,5200)*fl; x=svf(nrm(x),900+2200*(1-loin*u),1.3,1); return nrm(x)*ar(n,.02,.12)*(1-loin*u**.6*.85)
def pas(seed=0): r=rng(seed); return mixat(.25,[(0,thud(88,.18,.6,seed),.55),(.002,wood(r.uniform(520,680),.10,seed),.30)])
def cloches(notes,gap=.10,seed=0): return mixat(gap*len(notes)+3.,[(i*gap,bell(f,2.6,seed+i,.8),.5) for i,f in enumerate(notes)])
def murmure(d,seed=0): return crowd(d,9,'aoe',170,390,seed,1.,.9)
def anneau(t1,t2,fin,seed=0):
    """l'anneau se dégage, tombe, rebondit, roule"""
    L=[(0,metal(3100,.25,seed),.10)]; k=0.; b=t2
    for i,dt in enumerate((0,.21,.16,.12,.09,.07,.055,.045,.04,.035)): b+=dt; L.append((b,metal(2650*(1+.012*i),.9 if i==0 else .5,seed+i),.55*.72**i))
    q=fin-b; 
    for i in range(int(q*30)): u=i/(q*30); L.append((b+q*(u**.8),metal(2350+300*math.sin(i),.12,seed+i),.05*(1-u)))
    return rev(mixat(fin+1.2,L),.22,1.4)
def coup_sourd(seed=0,k=1.): return mixat(1.4,[(0,taiko(56,1.3,seed),.8*k),(0,cuivres([N('D2'),N('A2')],.35,seed,.9,.01),.34*k)])
def galop(sec,t0,q,chords,g=.24,seed=0,cres=(1.,1.)):
    """arpège de cordes en doubles croches ; chords = [(temps, nb de temps, notes)]"""
    tot=sum(c[1] for c in chords); k=0
    for b0,nb,ar_ in chords:
        n=F_(ar_)
        for i in range(int(nb*4)): sec.m(t0+(b0+i/4)*q,spic([n[(0,1,2,3,2,1,2,1)[i%8]%len(n)]],seed+k,.14),g*(.72 if i%4 else 1.)*lerp_(cres[0],cres[1],(b0+i/4)/tot),.3*math.sin(k)); k+=1
lerp_=lambda a,b,u: a+(b-a)*u
MOTIF=[(0,'A5',1.),(1,'F#5',.5),(1.5,'D5',1.),(2.5,'E5',.5),(3,'F#5',1.5)]                                   # « tu retournes »
MOTIF_INV=[(0,'D5',1.),(1,'F#5',.5),(1.5,'A5',1.),(2.5,'G5',.5),(3,'A5',.5),(3.5,'D6',2.)]                      # le même, à l'envers : il monte
OUT=[]
def ouverture():
    a,b=0.,s0('s02'); s=Sec(a,b); q=(b-a)/8; AC_=[(0,4,'D2 A2 D3','D4 F4 A4 D5','D4 A4 F5'),(4,2,'A#1 F2 A#2','D4 F4 A#4 D5','D4 A#4 F5'),(6,2,'C2 G2 C3','E4 G4 C5 E5','E4 C5 G5')]
    for b0,nb,ba,ar_,ch in AC_: s.m(a+b0*q,cordes(F_(ba),nb*q+.05,.02,.10,.45,b0),.34); s.m(a+b0*q,choeur(F_(ch),nb*q+.12,'a',b0,.08,.20),.17+.02*b0)
    galop(s,a,q,[(x[0],x[1],x[3]) for x in AC_],.28,0,(.8,1.2))
    for b0,d,n in ((0,1.5,'D4 D3'),(1.5,.5,'F4 F3'),(2,2,'A4 A3'),(4,1.,'A#4 A#3'),(5,1.,'A4 F3'),(6,1.,'C5 C4'),(7,.9,'E5 C4')): s.m(a+b0*q,cuivres(F_(n),d*q+.06,int(b0*3),.9),.30)
    for b0,g in ((0,1.),(1.5,.6),(2,.8),(3,.7),(3.5,.55),(4,1.),(5,.7),(5.5,.6),(6,.95),(6.5,.6),(7,.8),(7.25,.6),(7.5,.8),(7.75,.7)): s.m(a+b0*q,taiko(62 if b0%2==0 else 74,1.2,int(b0*8)),.40*g)
    s.m(0,cymb(1.6,3),.12); s.m(b-1.3,gonfle(1.28,4),.10); k=(b-a)/3.0; s.e(0,wind(b+.2,300,1500,3),.30); s.e(0,whoosh(1.1*k,220,1700,.75,.8,2,(-.7,.4)),.34)
    for t,p,g in ((.78,(-.9,.6),.42),(1.10,(.8,-.8),.36),(1.33,(-.8,.8),.40),(1.62,(.9,-.7),.48),(2.05,(-.6,.6),.50),(2.62,(-.2,.2),.60)): s.e(t*k,fouet(.42,int(t*50),p),g)
    s.e(1.45*k,crowd(1.2,10,'aoe',170,420,4,1.02,.7),.07); s.e(b-.42,flame(.7,5,.25,.10),.34); OUT.append((a,s.rend(.80,.95,fin=b+.04)))
def pouvoirs():
    a,b=s0('s02'),s0('s07'); s=Sec(a,b); tp=w('a02','pouvoir'); tm=s0('s04')+.72; tf=w('a04','foudre'); tc=w('a04','café'); q,n=pas_de(a,s0('s06'),.36); ch=['D4 F4 A4 D5','C4 F4 A4 C5','A#3 D4 F4 A#4','C4 E4 G4 C5']; bs=['D2','F2','A#1','C2']; k=0
    while k<n: c=(k//4)%4; galop(s,a+k*q,q,[(0,min(4,n-k),ch[c])],.18,k); k+=4
    for i in range(n): s.m(a+i*q,pizz(N(bs[(i//4)%4])*(1 if i%2==0 else 1.5),i),.55); s.m(a+(i+.5)*q,tic(i),.07); (i%4==0) and s.m(a+i*q,taiko(66,1.,i),.26); (i%4==2) and s.m(a+i*q,taiko(84,.7,i),.18)
    s.e(tp-.16,fouet(.34,3),.42); s.m(tp,cuivres(F_('D4 A4 D5'),.45,2,1.),.26); s.e(tp+.02,flame(.55,3,.02,.4),.22); s.e(s0('s04')+.16,rumble(1.1,3),.55); s.e(s0('s04')+.42,fouet(.45,4,(.6,-.6)),.55)                      # la maison monte
    s.m(tm,cuivres(F_('A#2 F3 A#3 D4 F4'),.75,4,1.1,.02),.42); s.m(tm,choeur(F_('F4 A#4 D5'),.85,'a',3,.05,.3),.20); s.e(tm,coup_sourd(5,.7),.55); s.e(tm-.1,crash(.9,9,4,.5),.20); s.e(tf-.02,tonnerre(4),.80); s.m(tf,cuivres(F_('C3 G3 C4 E4 G4'),.45,5,1.2,.01),.30)
    s.coupe(s0('s06')-.02,s0('s06')+.02,'m',.02); s.e(s0('s06')+.18,chime(F_('G6 C7'),.09,3,.5),.16); s.e(s0('s06')+.10,bubbles(.9,12,3,300,900),.12); s.e(s0('s06')+.25,zap(.30,900,300,3),.05); u=tc+.05
    for i,(f,d) in enumerate((('C4 E4 G4',.12),('C4 E4 G4',.12),('F4 A4 C5',.34))): s.m(u+(0,.16,.32)[i],accordeon(F_(f),d,i),.13); s.m(u+(0,.16,.32)[i],pizz(N(('C3','C3','F2')[i]),i),.45)
    tk=tp-.18; s.e(tk,splash(.45,31),.16,-.4); s.e(tk+.02,whoosh(.62,420,2600,.45,.7,32,(-.6,.5)),.24); s.m(tk+.04,chime(F_('D6 A6 D7 F7 A7'),.045,33,.45),.11); s.e(tk+.30,splash(.35,34),.07,.4)                       # la carpe de lumière
    s.e(a,murmure(b-a,3),.02); OUT.append((a,s.rend(.86,.92,fin=b+.05)))
def crepier():
    a,b=s0('s07'),s0('s09'); s=Sec(a,b); ty=w('a05','Yvon'); tr=w('a05','retourne'); t8=s0('s08'); q,n=pas_de(a,t8,.30); ch=[('F2','F3 A3 C4'),('C2','E3 G3 C4'),('A#1','F3 A#3 D4')]; mel='C5 F5 A5 G5 F5 E5 D5 C5 A4'.split()
    for i in range(n): c=ch[(i//3)%3]; s.m(a+i*q,(pizz(N(c[0]),i) if i%3==0 else st(accordeon(F_(c[1]),.13,i))),.55 if i%3==0 else .12); s.m(a+i*q,accordeon([N(mel[i%9])],q*.92,i+20,.9),.10,.2)
    s.e(ty-.10,fouet(.3,5),.36); s.e(tr-.03,fouet(.32,6,(-.4,.5)),.50); s.m(tr,mixat(1.6,[(i*.035,harpe(N(f),i),.22) for i,f in enumerate('F4 A4 C5 F5 A5 C6'.split())]),.8)
    q2,m=pas_de(t8,b,.12); L='F4 G4 A4 A#4 C5 D5 E5 F5 G5 A5'.split(); s.m(t8,cuivres(F_('F2 C3 F3 A3 C4 F4'),b-t8,7,1.1,.02,),.40); s.m(t8,choeur(F_('A4 C5 F5'),b-t8,'a',5,.04,.15),.20); s.m(t8,cymb(1.4,4),.16); s.m(t8,taiko(60,1.3,5),.40)
    for i in range(m): s.e(t8+i*q2,whoosh(.20,300+60*i,2400+200*i,.4,1.,i,((-.8,.2),(.8,-.2))[i%2]),.26); s.m(t8+i*q2,spic([N(L[min(i,9)])],i,.12),.22)
    s.e(a,murmure(b-a,5),.025); OUT.append((a,s.rend(.86,.90,fin=b+.04)))
def plume():
    a,b=s0('s09'),s0('s12'); s=Sec(a,b); t2,t3=w('a06','Et'),w('a06','elle'); m_=w('a06','mèche'); ta=s0('s10'); tj=ta+.42; ts=s0('s11'); tg=ts+.52; tq=w('a07','Mes'); ti=w('a07','si'); q,n=pas_de(a,t2,.36); ba=F_('F2 C3 A2 C3 F2 C3 A2 C3'); mel=[(0,'C5'),(.5,'A4'),(1,'F4'),(1.5,'A4'),(2,'C5'),(2.5,'D5'),(3,'C5'),(3.5,'A4'),(4,'F5'),(4.5,'C5')]
    s.e(a-.02,fouet(.35,31,(-.6,.6)),.34)
    for i in range(n):
        s.m(a+i*q,pizz(ba[i%8],i),.62); [s.m(a+(i+.5)*q,pizz(f,i+int(f)),.20) for f in F_('A3 C4 F4')]; s.m(a+(i+.5)*q,tic(i),.06)
    for x,f in mel:
        if x<n: s.m(a+x*q,boite(N(f),int(x*4)),.20,.15); s.m(a+x*q,flute_(N(f),.20,int(x*3)),.09,-.2)
    s.e(t2-.12,fouet(.34,41,(-.7,.5)),.52); [s.m(t2-.02+i*.036,harpe(f,i),.22,-.5+i*.16) for i,f in enumerate(F_('F4 A4 C5 F5 A5 C6 F6'))]; s.m(t2+.24,cordes(F_('C5 E5 G5'),max(.4,t3-t2+.20),.25,.12,.35,9,None,11.),.085); s.e(t2+.27,glace(.8,6),.20); s.e(t2+.27,cling(3),.05)
    import allumoir as al; qa=al.temps(t2,t3); s.e(qa['e']-.02,whoosh(.30,300,1500,.7,.6,33,(-.7,-.1)),.20); [s.e(qa[k]-.004,wood(u,.10,i+3),.34) or s.e(qa[k]-.002,tick(1300,i),.10) for i,(k,u) in enumerate((('a',520),('b',455)))]; s.e(qa['x'],hp(pn(.42,15),2600)*np.exp(-tt(.42)/.12)*.30,.55); s.e(qa['s']+.02,whoosh(.26,1400,300,.5,.6,34,(-.1,-.7)),.16)      # l'allumoir : toc, toc, pschh
    s.e(t3+.40,fouet(.34,43,(.6,-.6)),.46); L=np.linspace(t3+.62,m_+.05,4)
    for t,f in zip(L,F_('C4 B3 A#3 A3')): s.m(float(t),pizz(f,int(f)),.50); s.m(float(t),pizz(f/2,int(f)+1),.34)
    s.m(m_+.34,pizz(N('F2'),5),.70); s.e(m_+.34,wood(330,.2,3),.16); s.e(a,murmure(ta-a,8),.02)
    s.m(ta,cordes(F_('D3 G#3 D4'),.42,.05,.02,.8,14,((0,.3),(1,1.)),13.),.26); s.e(tj-.30,riser(.30,200,1800,4),.20); s.e(tj,flame(ts-tj+.10,9,.02,.08),.85); s.e(tj,boom(1.2,50,4),.50); s.m(tj,cuivres(F_('D2 A2 D3 G#3'),ts-tj+.05,9,1.2,.02),.44); s.m(tj,cymb(1.2,7),.16); [s.m(tj+i*.16,taiko(64,1.,i),.34) for i in range(int((ts-tj)/.16)+1)]      # lance-flammes
    s.coupe(ts-.01,ts+.05,'me',.015); s.e(ts+.05,hp(pn(1.2,5),3000)*np.exp(-tt(1.2)/.45)*.10,1.); s.e(tg,glace(.6,9),.22); s.m(tg,boite(N('F6'),3),.30); s.e(tq-.38,fouet(.28,47),.34); import sourcils as so; [s.e(x,hp(pn(.34,60+i),1700)*np.exp(-tt(.34)/.075)*.32,.60) or s.e(x+.01,rev(tick(2300,i),.3,.6),.16) for i,x in enumerate(so.temps(tq,w('a07','sourcils'),ti))]; s.m(ti,pizz(N('F3'),4),.5); s.m(ti+.16,pizz(N('C3'),5),.5); s.m(ti+.34,pizz(N('F2'),6),.72); s.e(ti-.02,hp(pn(.35,8),2500)*np.exp(-tt(.35)/.10)*.3,.5); OUT.append((a,s.rend(.95,.95,fin=b+.05)))
def yvon_():
    a,b=s0('s12'),s0('s16'); s=Sec(a,b,2.); ty=w('a08','Sauf'); y=s0('s14'); tr=w('y01','tu',-.10); c=s0('s15'); tc=c+.30; te=w('a09','Enfin'); tj=w('a09','je')
    s.m(a,cordes(F_('D3 A3 D4 F4'),ty-a+.10,.10,.15,.28,3),.20); [s.e(a+x,cloth(.16,int(x*50)),.22) for x in (.42,.62,.80)]; s.e(ty,thud(74,.4,.8,3),.36); s.m(ty+.10,cordes(F_('F3 C4 F4 A4'),y-ty+.10,.06,.2,.4,4),.24); s.m(ty+.10,harpe(N('F3'),2),.4)
    q=max(.30,(tr-y)/4); [s.m(y+i*q,harpe(N(f),i),.26) for i,f in enumerate(('A#2','F3','A#3','D4')) if y+i*q<tr]; s.m(y,cordes(F_('A#2 F3 D4'),tr-y+.05,.2,.2,.25,5),.20)
    s.e(tr-.02,fouet(.34,8,(-.3,.3)),.46); s.m(tr+.05,cordes(F_('D3 A3 F#4 A4 D5'),c-tr+.10,.12,.10,.42,6,((0,.5),(.5,1.),(1,.9))),.26); s.m(tr+.05,choeur(F_('D4 F#4 A4'),c-tr+.05,'u',4,.25,.15),.13); q=min(.30,(c-tr-.1)/5.2)                                                  # la crêpe au ralenti : le motif
    for x,f,d in MOTIF: s.m(tr+.18+x*q,boite(N(f),int(x*4)),.34,.1)
    [s.m(tr+.02+i*.03,harpe(f,i),.16) for i,f in enumerate(F_('D4 F#4 A4 D5 F#5'))]; s.e(tr+.1,glace(1.,4),.08)
    s.e(tc,mixat(.5,[(0,cloth(.22,3),.9),(0,thud(120,.25,.5,3),.5),(.01,splash(.35,4),.18)]),.62); s.m(tc+.02,pizz(N('D2'),3),.6)                                         # sur la tête
    s.m(te-.05,cordes(F_('A#2 F3 C4 D4'),b-te,.35,.25,.22,8),.22); s.m(tj+.25,boite(N('A5'),4),.20); s.m(tj+.55,boite(N('F#5'),5),.17); s.m(tj+.85,boite(N('D5'),6),.14) if tj+.9<b else None; s.e(a,murmure(y-a,12),.018); s.e(y,wind(c-y,300,700,5),.04); OUT.append((a,s.rend(1.,.95,.20,.08,2.,fin=b+.05)))
def glisse(f0,f1,d=.2):
    """petit son de dessin animé qui monte (ou descend)"""
    t=tt(d); f=f0*(f1/f0)**((t/d)**.8); f=f*(1+.05*np.sin(2*np.pi*22*t)*(t/d)); x=np.sin(2*np.pi*np.cumsum(f)/SR); return (x+.25*np.sin(4*np.pi*np.cumsum(f)/SR))*np.minimum(1,t/.008)*np.minimum(1,(d-t)/.05)
def regle():
    a,b=s0('s16'),s0('s21'); s=Sec(a,b); tr,to,tj=[w('b01',m,-.02) for m in ('une','On','Jamais')]; u7,u8,u9,u0=s0('s17'),s0('s18'),s0('s19'),s0('s20'); ts=w('b02','soupe'); tp=w('b03','prison'); te=w('b04',"s'éteint"); td=w('b04','tu'); tc=w('b04','cire'); tm=w('b05','Même')
    for t,k in ((tr,.7),(to,.9),(tj,1.25)): s.e(t-.12,fouet(.22,int(t*9)),.36); s.m(t,coup_sourd(int(t*7),k),.62); s.e(t,wood(260,.2,3),.2)
    pa,ph=tr+.08,to+.005; pd=max(.30,ph-pa); s.e(pa,inspire(max(.14,.40*pd),21),.34,-.2); s.e(pa+.02,creak(max(.14,.36*pd),620,1250,22),.07,-.2); s.e(pa+.46*pd,rafale_s(max(.18,.56*pd),23,.8),.30,(-.3)); s.e(ph,poele(24),.20); s.e(ph,cling(25),.30); s.e(ph+.045,voc(820,.13,'i',26,500,.01,.2),.075,-.15)       # le dessin du panneau : joues gonflées, souffle, la barre qui s'abat
    s.e(ph+.24,glisse(300,900,.20),.16,-.15); [s.m(ph+.40+i*.115,boite(N(f),40+i),.085,-.3+.1*i) for i,f in enumerate(('C7','E7','G7','E7','C7','G6')) if ph+.40+i*.115<tj-.08]                                   # sonné : la bosse qui pousse, les petites étoiles
    s.m(tj,cuivres(F_('D2 A2 D#3 A3'),.7,5,1.2,.01),.30); q,n=pas_de(a,u7,.30); [s.e(a+i*q,tick(1700 if i%2 else 2100,i),.20) for i in range(n)]; s.m(a,cordes(F_('D3 A3'),tr-a,.1,.05,.3,2,None,12.),.10)
    q,n=pas_de(u7,u9,.24); L=['D3','F3','E3','C#3','D3','A2','A#2','A2']; [s.m(u7+i*q,pizz(N(L[i%8]),i),.50) for i in range(n)]; [s.m(u7+(i+.5)*q,tic(i),.05) for i in range(n)]
    s.e(ts-.06,fouet(.26,6),.34); s.e(ts+.08,voc(420,.22,'o',3,620,.02,.2),.10); s.e(u7,bubbles(u8-u7,9,4,260,700),.09); tb=u8+.42 if tp-u8>.7 else u8+.25                                       # soupe, puis flûte et prison
    [s.e(u8+.02+i*.09,flute_(N(f),.10,i,.004),.18,-.1) for i,f in enumerate(('A5','B5','C#6')) if u8+.02+i*.09<tb]; s.e(tb,cling(5),.50); s.e(tb,crash(.5,6,8,.7),.22); s.e(tb+.02,thud(60,.5,1.,3),.5); s.e(tp-.05,fouet(.3,7,(-.6,.6)),.36); tc_,tf_=tp+.17,tp+.42; s.e(tc_-.09,fouet(.16,51),.24); s.e(tc_,thud(95,.4,1.,52),.62); s.e(tc_,wood(210,.2,53),.42); s.e(tc_+.015,cling(54),.10); s.e(tf_,wood(1700,.06,55),.26); s.e(tf_+.02,glisse(1500,520,.32),.10,.1); s.e(tf_+.36,wood(620,.16,56),.34); s.e(tf_+.37,flute_(N('D5'),.16,57,.01),.10)                       # tampon, flûte qui bascule (mêmes temps que temps_piece() dans acte1.py)
    s.m(tb+.04,cuivres(F_('D2 G#2'),.5,4,.9),.30); [s.m(tp+.10+i*.13,flute_(N(f),.14,9+i),.12) for i,f in enumerate(('F5','E5','D#5','D5'))]
    s.m(u9,cordes(F_('D3 A3 C#4'),te-u9+.05,.15,.05,.35,6,((0,.4),(1,1.)),10.),.18); s.e(te,pouf(4,.24),.55); s.e(te+.02,hp(pn(.5,3),2500)*np.exp(-tt(.5)/.14)*.4,.5); s.m(te+.05,choeur(F_('D4 G#4 A4'),max(.5,tc-te),'u',7,.3,.2),.16); s.e(td,cire(max(.5,tc-td+.25),5),.62); s.m(td,cordes(F_('D2 A2 D#3'),max(.5,tc-td),.1,.1,.4,7,((0,.3),(1,1.))),.26); s.m(tc,bell(N('D3'),3.,4,.8),.42); s.e(tc,fouet(.3,9),.30); s.m(tc,taiko(52,1.6,4),.46)
    m=9; dt=max(.05,(tm-u0-.10)/m); G='D4 F4 G4 A4 C5 D5 F5 G5 A5'.split()
    for k in range(m): t=u0+.06+k*dt; s.e(t,mixat(.35,[(0,wood(300+30*k,.2,k),.7),(0,thud(110,.2,.5,k),.5),(.012,metal(900+70*k,.25,k),.12)]),.46,(-.5,.5)[k%2]); s.m(t,spic([N(G[k])],k,.14),.24); s.m(t,pizz(N(G[k])/4,k),.36)
    s.e(tm+.02,fouet(.42,10,(-.5,.5)),.52); s.e(tm+.16,chaine(5,10,.6),.42); s.e(tm+.30,cling(7),.20); s.m(tm+.14,coup_sourd(8,.9),.55); s.m(tm+.20,cordes(F_('D3 A3 D4'),b-tm-.15,.03,.12,.35,8,None,12.),.14); s.e(a,murmure(u9-a,15),.018); OUT.append((a,s.rend(.95,.95,fin=b+.05)))
def girouette_():
    a,b=s0('s21'),s0('s22'); s=Sec(a,b,2.5); tb=w('b06','girouette',.02); tf=w('b06','tourné',.05); s.e(a,wind(b-a+1.,240,900,21),.34); s.m(a,bourdon(36.7,b-a+.4,3,.35),.30); s.m(a+.05,bell(N('D3'),4.,3,.7),.34); t1=w('b06','soir'); t2=t1+(tb-t1)*.48; tk=[t2+(tb-t2)*k for k in (.0,.38,.70)]                                    # mêmes temps que temps_girouette() dans acte1.py
    s.e(t1-.10,fouet(.24,31),.40); s.m(t1,coup_sourd(32,.9),.62); s.e(t1,chaine(33,9,.45),.42); s.e(t1+.03,creak(max(.12,t2-t1-.16),240,330,34),.17); s.e(t2-.10,fouet(.20,35),.36); s.m(t2,coup_sourd(36,1.),.66)
    for k,(q,f) in enumerate(zip(tk,(1500,1900,2400))): s.e(q,cling(40+k),.17+.05*k); s.e(q,wood(f,.06,41+k),.30+.06*k); s.e(q,chaine(44+k,4,.2),.22)
    s.e(t2+.04,creak(max(.12,tb-t2-.06),300,1250,37),.20); s.m(t2,cordes(F_('D4 D#4'),tb-t2,.25,.02,.9,5,None,15.),.13); s.e(tb-.10,fouet(.36,14),.50); s.e(tb,chaine(9,16,.8),.60); s.e(tb,cling(8),.36); s.e(tb,crash(.7,8,3,.5),.20); s.m(tb,coup_sourd(11,1.1),.75)
    s.e(tb+.10,creak(max(.4,tf-tb),180,620,8),.36); s.e(tb+.1,whoosh(max(.5,tf-tb+.2),260,1900,.7,.8,3),.42); s.m(tb+.05,cordes(F_('D2 D3 G#3 D4 D#4'),max(.4,tf-tb+.25),.1,.08,.6,9,((0,.3),(1,1.)),12.),.26); s.m(tf+.28,coup_sourd(12,1.2),.80); s.m(tf+.28,choeur(F_('D3 A3 D4 G#4'),max(.6,b-tf),'a',9,.04,.5,'u'),.22); OUT.append((a,s.rend(1.,.95,.22,.12,2.2)))
def ostinato(sec,t0,t1,q=.11,g=(.16,.26),motif='D4 D4 F4 D4 A4 D4 G4 F4',basse='D2',seed=0,tamb=1.):
    """cordes en doubles croches, tambours, basse : le moteur du combat"""
    m=motif.split(); n=max(1,int(round((t1-t0)/q))); q=(t1-t0)/n
    for i in range(n):
        u=i/n; x=N(m[i%len(m)]); sec.m(t0+i*q,spic([x,x/2],seed+i,.13),(g[0]+(g[1]-g[0])*u)*(1.25 if i%4==0 else 1.),.25*math.sin(i))
        if i%4==0: sec.m(t0+i*q,taiko((56,70)[(i//4)%2],1.1,seed+i),(.40+.12*u)*tamb); sec.m(t0+i*q,cordes([N(basse),N(basse)*2],q*3.4,.01,.10,.7,seed+i),.17)
        if i%8==6: sec.m(t0+i*q,taiko(92,.6,seed+i),.22*tamb)
def accent(sec,t,notes='D3 A3 D4 F4',g=.42,d=.5,seed=0,gr=.5): sec.m(t,cuivres(F_(notes),d,seed,1.15,.012),g); sec.m(t,cordes(F_(notes),d*.9,.01,.2,.9,seed),g*.5); sec.m(t,grosse(seed),gr)
VOIX_FX=[]                                      # retouches de voix propres à une partie (une voix lointaine…)
def place_voix(f,x,but=7.5,mx=7. if PART=='p1' else 12.):
    """baisse encore le fond pendant les répliques où la voix dépasse de moins de « but » décibels (jamais plus de « mx »)"""
    g=np.zeros(len(f)); r=lambda q: math.sqrt(float((q**2).mean())+1e-12)
    L=[]
    for i,q in T.L.items():                                                       # une réplique coupée par une longue pause (combat 2) compte pour deux
        g0=q['t0']; W=q.get('words') or []
        for u_,v_ in zip(W,W[1:]):
            if PART!='p1' and v_[1]-u_[2]>1.2: L.append((i,dict(t0=g0,t1=u_[2]))); g0=v_[1]
        L.append((i,dict(t0=g0,t1=q['t1'])))
    for i,q in L:
        a,b=int(q['t0']*SR),int(q['t1']*SR); e=20*math.log10(r(x[a:b])/r(f[a:b].mean(1)))-but
        if e<0: d=max(-mx,e*1.25); u=int(.10*SR); v=int(.30*SR); a0=max(0,a-u); b1=min(len(g),b+v); w_=np.interp(np.arange(a0,b1),[a0,a,b,b1],[0,1,1,0]); w_=w_*w_*(3-2*w_); g[a0:b1]=np.minimum(g[a0:b1],d*w_); print('   voix %s : fond baissé de %.1f dB'%(i,-d))
    return f*(10**(g/20))[:,None]
def arrivee():
    """s22 à s25 : il arrive, il souffle la ville, puis le couloir"""
    a,b=s0('s22'),s0('k1'); s=Sec(a,b,2.); v1=w('v01'); L=s0('s23'); P3=S['s23']; c4,c5=s0('s24'),s0('s25'); tc=w('c01','comme',-.05); tB=tc+.26
    s.m(a,bourdon(36.7,tB-a,5,.45),.34); s.e(a,wind(b-a,200,760,31),.20); s.m(a+.05,choeur(F_('D3 F3 A3 C#4'),L-a+.1,'u',3,.6,.3),.19); s.m(v1-.03,bell(N('D3'),4.,5,.7),.32)
    for i in range(int(max(0,(v1-.1-a-.12)/.46))+1): s.e(a+.12+i*.46,rev(pas(i),.4,1.8),.42,(-.15,.15)[i%2]); s.e(a+.20+i*.46,tick(1500,i),.10)       # ses pas, sa hampe
    s.e(v1-.05,cloth(.30,4),.30); s.e(v1+.10,metal(2100,.35,3),.05)                                                                                      # il soulève son chapeau
    dt=[.13,.12,.11,.10,.09,.08,.075,.07,.065]; k0=(P3[1]-P3[0]-.24)/sum([.20]+dt); t=[.14*k0]; [t.append(t[-1]+d*k0) for d in [.20]+dt[1:]]                                     # les rangées s'éteignent, vers nous
    s.e(L+t[0]-.06,tempete(1.0,3),.55); s.e(L+t[0],boom(1.6,40,3),.50); s.e(L,whoosh(P3[1]-L+.1,160,1700,.88,.7,5,(-.4,.4)),.60)
    for i,x in enumerate(t): s.e(L+x,pouf(i,.22,1.-.04*i),.50+.03*i); s.m(L+x,taiko(58+5*i,1.2,i),.42+.03*i); s.m(L+x,cuivres([N('D2')*2**(-(i%3)/12.),N('D3')*2**(-(i%3)/12.)],.16,i,.8,.01),.24); s.e(L+x,wood(420-22*i,.16,i),.20)
    s.e(P3[1]-.06,thud(44,.8,1.4,4),.62); s.coupe(P3[1]-.02,P3[1]+.05,'m',.02)
    s.e(c4+.13,pas_eau(3,1.1),.75); s.e(c4+.13,boom(1.1,50,6),.30); s.e(c4+.16,fouet(.50,15,(-.2,.3)),.42); s.m(c4+.06,cuivres(F_('D2 G#2 D3 D#3'),max(.5,c5-c4-.05),6,1.1,.02),.34); s.m(w('c01')-.02,taiko(50,1.7,7),.55)
    q=.42; n=int((tc-c5)/q)+1; [s.e(c5+.10+i*q,pas_eau(i,.8),.36,(-.2,.2)[i%2]) for i in range(n)]
    ys=lambda x: 7.3+(4.2-7.3)*min(1,x/(tc-c5)); fr=lambda x: ys(x)-.1 if x<tB-c5 else 4.1-np.clip((x-(tB-c5))/(b-.12-tB),0,1)**1.35*16.2; X_=np.arange(0,b-c5,.004); Y_=np.array([fr(x) for x in X_])
    for k in range(23):                                                                                                                                 # deux par deux, puis tout le couloir d'un coup
        y=8.8-.90*k; i=np.argmax(Y_<=y) if (Y_<=y).any() else None
        if y>=7.2 or i is None: continue
        x=float(X_[i]); av=x<tB-c5; s.e(c5+x,pouf(k*2,.18,1.1),.36 if av else .24,-.8 if av else -.6); s.e(c5+x+(.06 if av else .012),pouf(k*2+1,.18,1.1),.36 if av else .24,.8 if av else .6)
        s.m(c5+x,pizz(N('D2' if k%2 else 'A2'),k),.34 if av else .18); av or s.m(c5+x,taiko(66+3*k,1.,k),.22)
    s.m(c5,cordes(F_('D3 F3'),tc-c5+.05,.4,.1,.3,8,((0,.4),(1,1.)),9.),.17); s.e(tc,inspire(max(.2,tB-tc),4),.32); s.e(tB,tempete(1.3,9),.95); s.e(tB,thud(46,.8,1.5,3),.60); s.m(tB,cuivres(F_('D2 G#2 D3 F3'),b-tB-.1,9,1.15,.02),.42); s.m(tB,choeur(F_('D3 F3 G#3 C#4'),b-tB,'a',5,.05,.3),.26)
    s.e(tB+.05,whoosh(b-tB,900,180,.35,.8,8,(.2,-.2)),.55); OUT.append((a,s.rend(1.,1.,.20,.10,2.2,fin=b+.10)))
def combat1_():
    """k1 à k8 : la maison, les coups dans le vide, la foudre"""
    k1,k2,k3,k4,k5,k6,k7,k8=[s0('k%d'%i) for i in range(1,9)]; a,b=k1,s0('s26'); s=Sec(a,b,2.); H=k1+.50; tp=w('k01','un',-.10); I=k4+.19; G1,G2,G3=k5+.26,k5+.66,k5+1.12; tH=k6+.30; tL=k7-.17; F1,F2,F3,F4=[k7+x for x in (.22,.58,.96,1.27)]; te=w('k02','yeux')
    # ---- k1 : la maison arrachée du sol, puis lancée
    ostinato(s,a,k2,.105,(.16,.24),seed=1); accent(s,a,'D2 A2 D3 F3',.36,.40,1,.5); s.e(a,rumble(.8,3),.62); s.e(a,creak(.50,60,120,3),.42); s.e(a+.05,debris(.6,4,16,.5),.30); s.e(a+.10,voc(118,.36,'a',5,175,.02,.35),.16)
    s.e(H-.10,fouet(.44,1,(.7,-.4)),.75); s.e(H,thud(50,.6,1.3,3),.85); s.e(H,crash(.8,12,4,.4),.24); accent(s,H,'D3 A3 D4 F4',.40,.55,2,.6); s.e(H-.02,survol(k2-H+.42,5,.62),1.10)
    # ---- k2 : chez le locataire, tout est calme (la musique passe dans la pièce d'à côté)
    d2=k3-k2; q=d2/6; [s.m(k2+i*q,accordeon(F_(('F3 A3 C4','E3 G3 C4','F3 A3 C4')[i//2] if i%2 else ('F2','C3','F2')[i//2]),q*.7,i,.5),.15) for i in range(6)]; [s.m(k2+(i+.0)*q,boite(N(x),i),.26) for i,x in enumerate(('A5','C6','F6','E6','C6','A5'))]
    s.e(k2,whoosh(d2+.1,300,900,.5,1.2,7,(-.9,.9)),.30); s.e(k2+.18,mixat(.4,[(0,st(nrm(bp(pn(.26,8),1400,5200)*np.linspace(.2,1,int(.26*SR))*(.6+.4*np.sign(np.sin(2*np.pi*34*np.arange(int(.26*SR))/SR))))),.6),(.27,metal(3300,.30,4),.35)]),.34)
    # ---- k3 : au ralenti, il fait un pas
    s.e(k3,mixat(1.6,[(0,osc(92*np.exp(-np.arange(int(.7*SR))/SR/.16)+33)*np.exp(-np.arange(int(.7*SR))/SR/.30),1.)]),.62); s.m(k3,bourdon(36.7,k4-k3,7,.35),.42); s.m(k3,cordes(F_('D3 G#3 D4'),k4-k3,.25,.02,.4,11,((0,.3),(1,1.)),10.),.20)
    [s.e(k3+.16+i*.52,coeur(i),.62) for i in range(int((k4-k3-.2)/.52)+1)]; s.e(k3+.05,lp(survol(k4-k3+.1,8,.55),900),.80); s.e(tp+.20,rev(mixat(.4,[(0,pas(5),1.),(0,wood(410,.12,3),.4)]),.5,2.4),.80); s.m(tp+.20,pizz(N('D3'),5),.50); s.e(k4-.34,whoosh(.36,240,3000,.92,.8,14,(.8,-.8)),.55)
    s.m(k4-.40,riser(.56,200,3000,6),.16); s.coupe(I-.05,I-.005,'me',.012)
    # ---- k4 : la maison éclate derrière lui
    s.e(I,explosion(4),1.25); s.e(I+.12,debris(1.35,6,42,.6),.62); s.m(I,cuivres(F_('D2 D3 A3 D4 F4 A4'),.95,6,1.2,.012),.52); s.m(I,choeur(F_('D3 A3 D4 F4 A4'),1.05,'a',7,.03,.3),.34); s.m(I,grosse(3),.75); s.m(I,cymb(2.0,4),.28); s.e(I+.04,cloth(.40,9),.34); s.e(I+.42,cloth(.22,11),.26); s.e(I+.50,ting(4),.14)
    # ---- k5 : trois coups, trois fois dans le vide
    ostinato(s,k5,G3-.06,.10,(.18,.28),'D4 D4 Bb4 D4 A4 G4 F4 E4'.replace('Bb4','A#4'),'D2',5); [s.e(k5+.03+i*.075,footstep(i),.42,.5-.2*i) for i in range(3)]
    s.e(G1-.14,fouet(.30,21,(.8,-.8)),.95); s.e(G1,tempete(.55,22),.30); s.e(G1-.02,cloth(.24,3),.34); s.m(G1,cuivres(F_('D3 A3'),.14,8,1.1,.01),.26)
    s.e(G2-.15,fouet(.32,23,(.9,-.9)),1.0); s.e(G2,tempete(.55,24),.34); s.e(G2-.06,pop(420,.12),.34); s.e(G2+.02,metal(2300,.4,5),.05); s.m(G2,cuivres(F_('D3 A#3'),.14,9,1.1,.01),.28); s.e(G2+.12,voc(132,.30,'a',7,205,.02,.35),.15); s.e(G3-.26,fouet(.28,25,(-.2,.2)),.70); s.e(G3-.20,frotte(.30,26,700,500),.10)
    s.coupe(G3-.03,G3-.002,'m',.01); s.e(G3,impact(5,1.),.80); s.e(G3,crash(1.,16,6,1.),.36); s.e(G3+.03,debris(.8,9,20,.25),.40); accent(s,G3,'D2 A2 D3 F3',.42,.34,10,.8); s.e(G3+.18,frotte(.25,27,600,480),.06)
    # ---- k6 : elle appelle la foudre
    dL=tL-tH; s.m(k6,cordes(F_('D3 F3 A3'),tH-k6+.05,.08,.03,.4,12,((0,.4),(1,1.)),12.),.24); [s.e(k6+.04+i*.07,zap(.10,2600+300*i,1400,i),.07,(-.6,.6)[i%2]) for i in range(4)]; s.e(tH-.08,eclair_son(6,.95),.85); s.e(tH,elec(dL+.1,7,lambda u: .35+.75*u**1.5),.52); s.e(tH+.05,riser(dL-.03,150,4200,8),.36)
    s.m(tH,choeur(F_('D3 A3 D4 F4'),dL,'a',9,.06,.03),.30); s.m(tH,cuivres(F_('D2 A2 D3'),dL,11,1.,.05),.26); [s.m(tH+dL*(1-.80**i),taiko(60+4*i,1.,i),.26+.035*i) for i in range(8)]; s.e(tH+dL*.5,eclair_son(9,.5,.4),.50,-.4); s.coupe(tL-.03,tL,'m',.01); s.e(tL,eclair_son(8,1.2),1.0); s.m(tL,grosse(6),.6)
    # ---- k7 : il pare, il pare, il encaisse, il rend tout au sol
    ostinato(s,k7,F4-.04,.095,(.18,.28),'D5 D4 A4 D4 F5 D4 E5 C#5','D2',13,.8); r_=(('D3 A3 D4 F4',.0),('A#2 F3 A#3 D4',.0),('C3 G3 C4 E4',.0))
    for j,(t,p) in enumerate(((F1,-.1),(F2,.25),(F3,-.05))): s.m(t-.01,cuivres(F_(r_[j][0]),.30,12+j,1.15,.012),.36); s.m(t,grosse(j),.42); s.e(t-.10,eclair_son(20+j,1.),.86,p); s.e(t,cling(30+j),.50,p); s.e(t+.004,ting(33+j),.14); s.e(t+.02,frotte(.16,36+j,2600,1500),.16)
    s.e(F2+.02,mixat(1.,[(0,impact(8,.7),.8),(.02,splash(.6,8),.4),(.03,debris(.5,12,12,.2),.5)]),.70); s.e(F3+.02,elec(F4-F3,14,lambda u: .7+.5*u),.60); s.e(F3,riser(F4-F3,300,5000,15),.22)
    s.coupe(F4-.03,F4-.003,'m',.01); s.e(F4,impact(9,1.),.85); s.e(F4,eclair_son(26,1.),.60); s.e(F4+.02,splash(1.,9),.55); s.e(F4+.04,elec(.55,16,lambda u: (1-u)**1.5),.50); accent(s,F4,'D2 D3 A3 D4 F4',.46,.42,16,.8); s.e(F4+.10,voc(520,.30,'o',9,330,.05,.3),.07)
    # ---- k8 : il n'a même pas ouvert les yeux
    s.coupe(k8+.02,k8+.06,'m',.10,0.); s.m(k8+.05,bourdon(36.7,b-k8,9,.35),.36); s.e(k8,elec(1.0,17,lambda u: .5*(1-u)**2+.12*(np.sin(u*40)>.93)),.26); s.e(k8+.05,crepite(b-k8,10,18),.14); [s.e(k8+x,goutte_(i),.13,(-.5,.4)[i%2]) for i,x in enumerate((.40,.95))]
    s.m(te-.40,cordes(F_('D4 G#4'),.50,.1,.05,.3,18,((0,.3),(1,1.)),12.),.12); s.m(te+.10,bell(N('D3'),3.,19,.6),.30); s.m(te+.10,pizz(N('D2'),8),.55); s.e(te+.12,ting(6),.07); OUT.append((a,s.rend(.86,.66,.16,.09,1.8,fin=b+.10)))
def bonsoirs():
    """s26 à s29c : « bonne nuit », « bonne nuit, madame », Plume, puis le noir et le CLANG"""
    c6,c7,c8,c9,cb,cc=[s0(x) for x in ('s26','s27','s28','s29','s29b','s29c')]; b=TOT; a=c6; s=Sec(a,b,2.5)
    s.m(a,bourdon(36.7,c8-a+.42,5,.45),.34); s.e(a,wind(c8-a,200,760,33),.16)
    tb=w('v02'); te=tb+.16; tz=te+.34; [s.e(c6+.02+i*.085,footstep(i),.44,.6-.12*i) for i in range(4)]; s.e(c6,whoosh(max(.25,te-c6),300,1900,.75,.8,8,(.8,.1)),.50); s.e(c6+.02,voc(150,max(.25,te-c6),'a',4,205,.02,.3),.14); s.m(c6,cordes(F_('D3 G#3'),te-c6,.05,.03,.6,20,((0,.4),(1,1.)),13.),.22)
    s.e(te-.13,tempete(.6,24),.42); s.e(te,pouf(21,.26),.66); s.e(te+.02,cire(.55,7),.62); s.e(tz,thud(70,.3,1.,8),.55); s.e(tz,cire(.3,17),.35); s.m(te+.02,bell(N('C#3'),3.,6,.7),.32); s.coupe(tz,tz+.05,'m',.04,.7); s.e(tz+.25,goutte_(5),.10,.3)
    tb=w('v02','Bonne',0.,1); te=tb+.36; tm=w('v02','madame'); s.e(c7,zap(max(.2,tb-c7),1800,2600,6),.10); s.e(c7+.02,cloth(.24,5),.24); [s.e(tb-.02+i*.09,zap(.05,3200,1800,i),.07,(-.2,.2)[i%2]) for i in range(3)]; s.e(tb+.20,elec(.10,27),.10); s.e(te-.10,tempete(.5,28),.34); s.e(te,pouf(22,.26),.62); s.e(te+.04,cire(.55,8),.60); s.m(te,bell(N('A2'),3.,7,.7),.32); s.e(tm+.35,ting(9),.05) if tm+.4<c8 else None
    ts=c8+.46; tf=ts+.46; tl=w('c02'); s.e(c8+.02,inspire(.42,29),.46); s.m(c8+.02,riser(.42,300,2400,6),.22); s.e(ts-.02,tempete(1.0,30),.98); s.e(ts-.02,whoosh(.52,500,3800,.25,.8,12,(.6,-.6)),.55); s.m(ts-.02,taiko(52,1.5,9),.45); s.m(ts-.02,cuivres(F_('D2 G#2 D3'),.40,21,1.,.02),.30); s.coupe(tf+.03,tf+.06,'m',.03)
    s.e(tf+.10,mixat(.8,[(i*.165,metal(1500+60*i,.16,i),.30*.7**i) for i in range(4)]),.34,-.3); s.e(tf+.24,tick(1300,3),.16); s.e(tf+.50,tick(1300,4),.14)                                    # la bougie se redresse, il cligne des yeux
    s.m(tl-.10,pizz(N('D3'),4),.34); e_=w('c02',None,0.,end=True); s.m(e_+.08,pizz(N('A2'),5),.40); s.m(e_+.26,pizz(N('D2'),6),.55) if e_+.3<c9 else None
    tm_=min(w('v03','mèche',-.12),c9+(cb-c9)-.80); th=tm_+.34; fv=w('v03',None,0.,end=True); tf=min(cc-.30,fv+.08); tn=tf+.17
    s.m(c9,bourdon(36.7,tn-c9,8,.5),.36); s.e(c9,wind(tn-c9,240,900,41),.20); s.m(w('v03')-.03,bell(N('D3'),3.,9,.6),.24); s.e(tm_,fouet(.34,35,(-.4,.2)),.55); s.e(tm_+.05,frotte(.24,36,1400,2600),.07); s.e(th+.08,ting(11),.30); s.m(tm_,cordes(F_('D3 A3 D4 G#4'),max(.6,tn-tm_),.4,.04,.5,9,((0,.2),(1,1.)),11.),.28); s.m(tm_+.2,choeur(F_('D3 F3 G#3 D4'),max(.5,tn-tm_-.2),'u',12,.6,.04,'a'),.20)
    [s.e(cb+.12+i*.43,creak(.34,150-10*i,230,40+i),.16,(-.5,.5)[i%2]) for i in range(int((tf-cb-.1)/.43))]; s.e(tf-.16,cloth(.16,42),.2); s.e(tf,whoosh(.24,300,4200,.85,.9,17,(-.3,.0)),.95); s.m(tn-.60,riser(.60,180,2800,8),.24); s.m(tn-.42,gonfle(.42,6),.18); s.coupe(tn-.01,cc+.18,'me',.008)              # noir, silence
    tc=cc+.20; s.E.y[int((tn-a)*SR):int((tc-a)*SR)]=0; s.M.y[int((tn-a)*SR):int((tc-a)*SR)]=0; s.e(tc,poele(7),1.0); s.e(tc,crepite(.9,60,44),.30); s.e(tc+.02,frotte(.14,45,3000,1800),.14); OUT.append((a,s.rend(1.,1.,.14,.05,1.8,fin=b-.10)))
def entree_():
    """s30 : l'éteignoir tombe, Yvon déboule, CLANG ; il tient, il renvoie (mêmes temps que s30 dans combat2.py)"""
    a,b=s0('s30'),s0('m1'); s=Sec(a,b,1.8); H=a+.20; TO=w('y02','Touche'); R=w('y02','apprenti')+.10
    s.e(a,slide(1500,360,.19,9.,3,.2),.16,.2); s.e(a,fouet(.30,3,(.5,-.1)),.75); s.e(a,frotte(.24,4,700,460,.02,.05),.20,-.4); s.e(a,splash(.4,5),.26,-.4); s.m(a,riser(.20,220,3600,6),.26); s.m(a,cordes(F_('D3 G#3 D4 D#4'),.18,.01,.01,.9,7,None,14.),.26); s.coupe(H-.02,H-.002,'me',.006)
    s.e(H,poele(7),1.0); s.e(H,impact(4,1.1),.85); s.e(H,cling(11),.55); s.e(H,crash(.8,14,4,.3),.18); s.e(H+.02,crepite(1.0,70,44),.34); s.e(H+.02,frotte(.16,45,3000,1800),.16); s.e(H+.03,splash(.7,9),.30); s.e(H+.08,frotte(.26,46,620,430,.02,.1),.12,-.4)
    s.m(H,grosse(3),.70); s.m(H,cuivres(F_('F2 C3 F3 A3 C4 F4'),.62,4,1.25,.012),.50); s.m(H,choeur(F_('F3 A3 C4 F4'),.60,'a',5,.02,.25),.22); q=.17; n=int((R-.10-H)/q); [s.m(H+.06+i*q,taiko(62 if i%4==0 else 76,1.1,i),(.40 if i%4==0 else .22)) for i in range(1,n)]
    galop(s,H+.06,q*2,[(1,max(1,n//2-1),'D4 F4 A#4 D5')],.17,3); s.m(H+.62,cuivres(F_('A#2 F3 A#3 D4'),max(.3,R-H-.72),5,1.0,.03),.28); s.e(H+.10,mixat(1.2,[(0,metal(430,1.1,8),1.)])*1.,.16); s.e(TO-.06,fouet(.22,12,(-.3,.2)),.34)
    s.e(R-.14,fouet(.26,13,(-.6,.5)),.80); s.coupe(R-.02,R-.002,'m',.008); s.e(R,poele(9),.62); s.e(R,impact(6,.95),.75); s.e(R,cling(14),.42,.2); s.e(R+.01,crepite(.6,60,47),.26); s.e(R+.02,whoosh(.50,420,3400,.35,.8,15,(.0,.7)),.55); s.e(R+.26,mixat(.6,[(0,metal(900,.5,16),.7),(.09,metal(1010,.4,17),.4)]),.16,.5)
    s.m(R,cuivres(F_('A#2 F3 A#3 D4 F4 A#4'),max(.4,b-R+.1),6,1.2,.012),.46); s.m(R,grosse(7),.60); s.m(R,cymb(1.6,8),.16); OUT.append((a,s.rend(.92,.90,.16,.09,1.8,fin=b+.20)))
def combat2_():
    """m1 à m5 : poêle contre éteignoir ; la crêpe ; le grand coup sur le chapeau ; service ! (mêmes temps que combat2.py)"""
    m1,m2,m3,m4,m5=[s0('m%d'%i) for i in range(1,6)]; a,b=m1,s0('s31'); s=Sec(a,b,2.); G1,G2,G3=m1+.28,m1+.76,m1+1.26; B,R_,E_=m2+.34,m2+.86,m2+1.16; F,SP=m3+.27,m3+.70; J=m4+.06; H=w('k03','il',-.17); L=H+.55; PL,BO=m5+.33,m5+.54
    def coup_(t,k,j,p=0.,ac='D3 A3 D4 F4'):
        s.e(t,poele(20+j),.55*k,p); s.e(t,impact(20+j,k),.62*k); s.e(t,cling(23+j),.40*k,p); s.e(t+.004,ting(26+j),.10); s.e(t+.01,crepite(.55,60,29+j),.24*k); s.e(t+.02,frotte(.14,32+j,2400,1500),.14); s.m(t-.01,cuivres(F_(ac),.32,12+j,1.15,.012),.34*k); s.m(t,grosse(j),.44*k)
    # ---- m1 : trois coups
    ostinato(s,a,F-.05,.105,(.17,.26),'D4 D4 F4 D4 A4 D4 G4 F4','D2',3); s.e(G1-.15,fouet(.28,1,(-.8,.3)),.85); s.e(G1-.12,fouet(.24,2,(.8,.0)),.50); coup_(G1,.9,0,-.05); s.e(G2-.16,fouet(.28,3,(-.6,.4)),.80); s.e(G2-.12,fouet(.26,4,(.9,.1)),.55); coup_(G2,.9,1,.10,'D3 A#3 D4 G4')
    s.e(G3-.40,fouet(.44,5,(-.9,.9)),.70); s.e(G3-.38,embrase(.5,6),.40); s.e(G3-.36,brasier(.40,7,.04,.05),.40); s.e(G3-.12,fouet(.22,8,(-.7,.5)),.95); s.coupe(G3-.02,G3-.002,'m',.008); coup_(G3,1.2,2,.10,'D2 D3 A3 D4 F4'); s.e(G3,splash(.8,9),.34,.3); s.e(G3+.03,frotte(.40,10,560,360,.02,.12),.18,.5); s.e(G3+.02,poele(8),.30)
    # ---- m2 : il souffle ; la poêle coupe le vent
    s.e(m2+.02,inspire(.30,11),.46,.4); s.m(m2+.02,riser(.30,260,2600,12),.20); s.e(B-.02,tempete(1.0,13),.95,.1); s.e(B,whoosh(E_-B+.2,420,2600,.3,.7,14,(.5,-.6)),.55); s.e(B,wind(E_-B+.25,500,2700,15),.42); s.e(B,thud(48,.7,1.3,16),.50); n=int((E_-B+.1)*SR); t_=np.arange(n)/SR
    s.e(B,st(nrm(np.sin(2*np.pi*(236+3*np.sin(2*np.pi*6*t_))*t_)*(1+.5*np.sin(2*np.pi*17*t_))+.5*np.sin(2*np.pi*391*t_)*(1+.6*np.sin(2*np.pi*23*t_)))*ar(n,.05,.15)),.10,-.3); s.e(B+.02,crepite(E_-B,90,17),.34,-.2); s.e(B+.02,frotte(.45,18,640,380,.02,.2),.18,-.5); s.e(B+.04,st(nrm(hp(pn(E_-B,19),3600))),.06,-.3)
    s.m(B,cuivres(F_('D2 G#2 D3 G#3'),R_-B,21,1.1,.02),.30); s.m(R_,cuivres(F_('D2 A2 D3 F3 A3'),E_-R_+.15,22,1.2,.02),.36); s.m(R_,grosse(5),.42); s.e(R_-.08,fouet(.24,23,(-.6,.2)),.50); s.e(R_+.02,footstep(5),.45,-.4)
    # ---- m3 : la crêpe part, tout se tait, elle tourne… SPLAT
    s.e(m3+.02,fouet(.20,31,(-.5,-.1)),.35); s.e(F-.10,fouet(.26,32,(-.5,.3)),.85); s.e(F,pop(300,.12),.24); s.coupe(F-.03,SP-.002,'m',.03,.0); s.e(F+.02,slide(480,1500,SP-F-.04,7.,3,.25),.13,.1); [s.e(F+.03+k*.105,fouet(.12,33+k,(-.4+.25*k,-.1+.25*k)),.26+.05*k) for k in range(4)]; s.e(SP-.14,whoosh(.15,500,4200,.9,.9,37,(-.3,.2)),.50)
    s.e(SP,mixat(.6,[(0,thud(105,.22,1.2,38),.9),(0,pouf(39,.18,1.1),.8),(0,splash(.35,40),.75),(.012,nrm(lp(pn(.12,41),2200)*np.exp(-np.arange(int(.12*SR))/SR/.03)),.8)]),.95,.1); s.m(SP,cuivres(F_('D2 G#2'),.16,31,1.,.01),.34); s.m(SP,grosse(8),.40); s.e(SP+.05,crepite(.45,110,42),.34); s.e(SP+.06,st(nrm(hp(pn(.45,43),3200)*np.linspace(1,0,int(.45*SR)))),.09); s.e(SP+.16,glisse(860,330,.28),.12,.1); [s.m(SP+.14+i*.09,pizz(N(f),i),.34) for i,f in enumerate(('D4','C#4','C4'))]
    # ---- m4 : il saute devant la lune, tout ralentit… BONG
    s.e(m4,footstep(7),.5,-.4); s.e(J-.02,fouet(.40,51,(-.6,-.1)),.75); s.e(J,embrase(.8,52),.34); s.e(J,splash(.4,53),.20,-.4); s.e(J+.02,voc(150,.24,'a',4,215,.02,.3),.13,-.2); s.m(J+.08,choeur(F_('D3 A3 D4 F4'),max(.2,H-J-.22),'u',54,.12,.05,'a'),.30); s.m(J+.08,cordes(F_('D4 F4 A4 D5'),max(.2,H-J-.20),.06,.02,.5,55,((0,.4),(1,1.)),12.),.22); s.e(J+.14,lp(brasier(max(.2,H-J-.30),56,.06,.06),800),.36); s.e(m4+.05,wood(520,.1,57),.08,.5); s.e(m4+.30,cloth(.2,58),.12,.5)
    s.e(H-.20,whoosh(.21,260,3600,.92,.9,59,(-.5,.2)),.90); s.m(H-.30,gonfle(.29,6),.22); s.coupe(H-.03,H-.002,'me',.008); s.e(H,impact(60,1.35),1.0); s.e(H,poele(61),.90); s.e(H,explosion(62)[:int(.9*SR)]*np.linspace(1,0,int(.9*SR))[:,None],.42); u=np.arange(int(1.3*SR))/SR; bo=bell(N('D3'),2.2,63,.9); bo=bo if bo.ndim==1 else bo.mean(1); k_=min(len(bo),len(u)); s.e(H+.01,st(bo[:k_]*(1+.55*np.sin(2*np.pi*9.5*u[:k_]))*np.exp(-u[:k_]/.7)),.62,.15)
    s.m(H,cuivres(F_('D2 A2 D3 A3 D4'),.55,64,1.25,.01),.50); s.m(H,grosse(9),.80); s.m(H,cymb(1.8,65),.22); s.e(H+.02,accordeon(F_('A4 C#5 E5 G5'),.16,66),.24,.2); s.e(H+.10,glisse(1250,300,.30),.12,.2); s.e(H+.03,whoosh(.55,300,2600,.35,.8,67,(.1,.3)),.34); [s.m(H+.30+i*.10,boite(N(f),70+i),.11,.2+.1*i) for i,f in enumerate(('C7','E7','G7','E7','C7'))]; s.e(L,thud(82,.36,1.1,68),.55,-.3); s.e(L,splash(.5,69),.28,-.3); s.e(L+.01,poele(70),.10,-.2)
    # ---- m5 : service !
    s.e(m5,slide(1700,620,PL-m5,6.,3,.2),.10); s.e(PL,mixat(.4,[(0,pouf(81,.16,1.),.8),(0,thud(150,.2,.7,82),.6),(0,metal(560,.35,83),.22)]),.60,-.1); s.e(PL+.03,crepite(b-PL,80,84),.26,-.1); s.e(PL+.03,st(nrm(hp(pn(b-PL,85),3400))),.05); s.e(BO-.06,creak(.08,260,600,86),.14,.3); s.e(BO,pop(240,.16),.40,.3); s.e(BO,glisse(240,1100,.22),.16,.3); s.e(BO+.02,wood(330,.16,87),.24,.3)
    s.m(PL,pizz(N('D3'),5),.55); s.m(PL+.17,pizz(N('A2'),6),.50); s.m(PL+.17,bell(N('A6'),1.6,88,.5),.20); s.e(PL+.17,ting(89),.12); OUT.append((a,s.rend(1.10,1.04,.15,.08,1.7,fin=b+.16)))
def duel_():
    """f1 à h2 : le son du duel (son_duel.py), recalé sur la ligne de temps de l'épisode"""
    a,b=s0('f1'),s0('s38'); src=open('/home/user/anime/shots/son_duel.py').read().split("if __name__=='__main__':")[0]; k=src.index('FIN=t_;'); ns={'__name__':'duel_son'}
    src=src[:k]+'S=S_;'+src[k:].replace('FIN=t_;','FIN=FIN_;',1); ns['S_']={n:s0(n)-a for n in ('f1','f2','f3','f4','f5','f6','f7','g1','g2','f8','f9','h1','h2')}; ns['FIN_']=b-a; exec(compile(src,'son_duel','exec'),ns); s=Sec(a,b,2.2)
    for q,z in ((s.M,ns['M']),(s.E,ns['E'])): n=min(len(q.y),len(z.y)); q.y[:n]+=z.y[:n]
    s.e(s0('h2')+.585,pouf(125,.30),.62,-.05); s.e(s0('h2')+.44,fouet(.30,126,(-.5,.0)),.20,-.15)                # le feu rentre dans la bougie de Plume
    OUT.append((a,s.rend(.86,.90,.18,.09,1.7,fin=b+.10)))
def apprenti():
    a,b=s0('s31'),s0('s34'); s=Sec(a,b,2.); c=a; tr=w('y03','retournes',.02); d=s0('s32'); te=w('v04')+.42; f=s0('s33')
    s.m(c+.02,cordes(F_('D3 A3 D4 F#4'),d-c+.1,.30,.25,.28,7),.24); q=max(.16,(tr-c)/4.)
    for x,g,_ in MOTIF: s.m(tr-3.0*.24+x*.24,boite(N(g),int(x*4)),.32) if tr-3.0*.24+x*.24<d+.2 else None
    s.e(tr-.12,fouet(.34,8,(-.3,.4)),.55); [s.m(tr+i*.03,harpe(g,i),.18) for i,g in enumerate(F_('D4 F#4 A4 D5 F#5 A5'))]
    s.m(d,cordes(F_('D3 A3 D4'),te-d+.05,.1,.05,.25,9),.18); s.e(te-.08,pouf(31,.32),.62); s.e(te+.10,cire(1.0,12),.60); s.m(te+.05,cordes(F_('A#2 F3 C#4'),f-te,.2,.5,.2,10,((0,1.),(1,.2))),.20); s.m(te+.02,bell(N('D3'),4.,12,.5),.30); s.e(f,wind(b-f+.4,180,520,51),.16); s.e(f+.15,coeur(3),.42); s.e(f+.80,coeur(4),.34); s.m(f+.72,harpe(N('A4'),3),.20); OUT.append((a,s.rend(1.,.95,.20,.10,2.2)))
def envers():
    a,b=s0('s34'),s0('s36'); s=Sec(a,b,2.); te=w('c03',"l'envers"); c=s0('s35'); tc=c+min(.72,(b-c)*.45); q=(te+.30-a-.35)/5.2
    s.m(a,cordes(F_('D3 A3'),tc-a,.6,.02,.30,3,((0,.25),(.55,.5),(1,1.))),.24); s.m(a+.9,cordes(F_('F#4 A4 D5'),tc-a-.9,.8,.02,.5,4,((0,.2),(1,1.))),.22); s.m(a+1.2,choeur(F_('D4 F#4 A4'),tc-a-1.2,'u',5,.7,.02,'a'),.16)
    for x,f,d in MOTIF_INV: s.m(a+.35+x*q,boite(N(f),int(x*4)),.40,.1); s.m(a+.35+x*q,harpe(N(f)/2,int(x*4)+3),.16,-.2)
    s.e(a+.40,cling(4),.20); s.e(a+.95,mixat(.9,[(0,metal(1500,.5,3),.6),(.14,metal(1700,.4,4),.35),(.24,metal(1850,.3,5),.22)]),.26); s.e(a,wind(tc-a,200,600,55),.10); s.e(te+.22,glace(.9,4),.24); s.m(te+.28,boite(N('D7'),3),.22); s.e(c,slide(420,1900,tc-c,9.,4,.2),.16); s.e(c,flame(tc-c+.1,6,.2,.05),.26); s.m(tc-.60,gonfle(.60,6),.20); s.coupe(tc-.05,tc,'me',.012)
    s.e(tc,impact(6,.75),.66); s.e(tc,flame(1.4,8,.02,.8),.50); s.m(tc,cuivres(F_('D3 A3 D4 F#4 A4 D5'),b-tc+.3,8,1.,.02),.44); s.m(tc,cordes(F_('D4 F#4 A4 D5'),b-tc+.4,.02,.4,.7,8),.28); s.m(tc,choeur(F_('F#4 A4 D5 F#5'),b-tc+.4,'a',8,.04,.5),.30); s.m(tc,cymb(2.2,8),.22); [s.m(tc+i*.028,harpe(f,i),.20,-.6+.1*i) for i,f in enumerate(F_('D4 F#4 A4 D5 F#5 A5 D6 F#6 A6'))]; s.e(tc+.05,glace(1.2,11),.18); OUT.append((a,s.rend(1.05,.95,.20,.10,2.2,fin=b+.12)))
def defi():
    a,b=s0('s36'),s0('f1'); s=Sec(a,b,1.); v=w('v05'); to=a+max(.16,v-a-.12); c=s0('s37'); tv=w('c04','vous',-.05); s.e(to-.05,fouet(.24,3),.45); s.m(to,cordes(F_('D4 D#4 G#4 A4'),c-to,.01,.03,.6,3,((0,1.),(.3,.45),(1,.5)),13.),.22); s.m(to,taiko(54,1.4,3),.44); [s.e(to+.3+i*.42,coeur(i),.34) for i in range(int((c-to-.3)/.42))]; s.e(w('v05',"l'a"),fouet(.24,5),.24)
    s.m(c+.02,pizz(N('D3'),3),.5); s.m(tv,pizz(N('A2'),4),.5); s.m(tv+.14,pizz(N('D2'),5),.7); s.e(tv,fouet(.2,6),.34); OUT.append((a,s.rend(1.,.95,.14,.08,1.6,fin=b+.04)))
def soufflez():
    a,b=s0('s38'),s0('s39'); s=Sec(a,b,1.); d=a; ts=w('c05','Soufflez',-.05); q=max(.20,(b-d)/6)
    for i in range(6): s.m(d+i*q,taiko(56 if i%2==0 else 70,1.2,i),.30+.05*i); s.m(d+i*q,cuivres([N('D2')],q*.8,i,.7,.01),.14+.03*i)
    s.m(d,cordes(F_('D3 A3 D4'),b-d,.2,.02,.4,6,((0,.3),(1,1.)),12.),.20); s.e(ts-.04,fouet(.24,9),.46); s.m(ts,coup_sourd(4,1.),.60); s.e(d,flame(b-d,5,.2,.05),.14); OUT.append((a,s.rend(1.,.95,.14,.08,1.6,fin=b+.04)))
def tempete_():
    a=s0('s39'); c=s0('s40'); t0=c+.16; r=s0('s41'); d=s0('s42'); H=d+.44; s=Sec(a,H,.3); L=c-a
    s.e(a,st(bp(pn(L+.1,3),300,2600)*np.linspace(.1,1,int((L+.1)*SR))**1.5*.4),1.); s.e(a,riser(L+.02,160,3000,4),.44); s.e(a,wind(L+.2,400,2200,61),.50); s.m(a,cordes(F_('D2 D3 G#3 D4 D#4'),L,.2,.02,.7,5,((0,.2),(1,1.)),13.),.34); [s.m(a+L*(1-.82**i),taiko(64+3*i,1.,i),.22+.035*i) for i in range(1,11)]; s.e(a+L*.3,crash(.9,14,6,.2),.14)
    s.coupe(c+.03,t0-.02,'me',.015,.08); s.e(t0,impact(7,.9),.70); s.e(t0,whoosh(r-t0+.5,240,2600,.2,.7,9,(-.3,.3)),.90); s.e(t0,wind(d-t0+.5,500,2800,62),.95); s.e(t0,rumble(d-t0+.4,7),.50); s.m(t0,cuivres(F_('D2 G#2 D3 G#3'),r-t0,7,1.2,.02),.44); [s.m(t0+i*.13,taiko(60 if i%3==0 else 74,1.1,i),.42 if i%3==0 else .26) for i in range(int((r-t0)/.13)+1)]; s.e(t0+.1,crash(1.,18,9,.25),.22)
    s.m(r,cordes(F_('D3 G#3 D4 D#4'),H-r-.05,.05,.03,.8,14,((0,.35),(1,1.)),13.),.40); s.m(H-.55,riser(.50,260,4200,3),.24); s.e(H-.42,coeur(1),.55); s.e(H-.62,whoosh(.60,240,3400,.88,.8,14,(-.8,.8)),.60); s.coupe(H-.05,H+9,'me',.012); OUT.append((a,s.rend(.84,.84,.12,.06,1.2,fin=H-.02)))
def retour():
    a0=s0('s42'); H=a0+.44; K=a0+1.54; c=s0('s43'); th=c+.47; R=c+.86; d=s0('s44'); e=s1('s44')-.22; b=s0('s45'); s=Sec(H,b,1.6); s.e(H,impact(5),.80); s.e(H-.01,flame(c-H+.5,7,.03,.4),.60); s.e(H,whoosh(1.0,300,3600,.18,.7,17,(-.4,.4)),.55); [s.e(a0+t,whoosh(.40,300,2600,.5,.8,20+i,((-.9,.9),(.9,-.9))[i%2]),.44) for i,t in enumerate((.62,.86,1.10))]      # il fait tournoyer la flamme
    s.e(K-.26,whoosh(.27,260,3400,.92,.8,23,(.6,-.2)),.46); s.e(K,impact(9,1.),.80); s.e(K-.01,flame(c-K+.55,9,.02,.30),.72); s.e(K,whoosh(1.2,200,3000,.12,.7,24,(-.15,.15)),.60); s.e(K,rumble(c-K+.35,9),.40); s.m(K,cymb(2.2,7),.22)      # il la lance
    s.e(c,whoosh(.48,420,4400,.94,.8,25,(0,0)),.52); s.e(th,pop(210,.20),.62); s.m(th,coup_sourd(4,.8),.40); s.e(th+.03,creak(R-th-.04,230,980,6),.40); s.e(th+.04,slide(260,1250,R-th-.05,14.,6,.25),.12)      # il l'avale, il gonfle
    q,n=pas_de(H,th,.39); B=[(0,'D3 A3 D4 F4 A4','D2','F4 A4 D5 F5','D5 F5 A5'),(2,'A#2 F3 A#3 D4 F4','A#1','F4 A#4 D5 F5','D5 F5 A#5'),(4,'C3 G3 C4 E4 G4','C2','E4 G4 C5 E5','E5 G5 C6'),(6,'D3 A3 D4 F4 A4','D2','F4 A4 D5 F5','F5 A5 D6')]
    def accord(t,L,x,k,arp=True):
        s.m(t,cuivres(F_(x[1]),L+.05,k,1.1,.02),.50); s.m(t,cuivres(F_(x[2]),L+.05,k+9,.8,.02),.32); s.m(t,cordes(F_(x[1])[2:],L+.1,.03,.3,.8,k),.26); s.m(t,choeur(F_(x[4]),L+.15,'a',k,.05,.35),.26); s.m(t,grosse(k),.42)
        if arp: g=F_(x[3]); [s.m(t+i*q/4,spic([g[(0,2,1,3,2,3,1,2)[i%8]]],k*8+i,.13),.17,.3*math.sin(i)) for i in range(int(round(L/q*4)))]
    i=0
    while i<n: accord(H+i*q,min(2,n-i)*q,B[(i//2)%4],i); i+=2
    for i in range(n): (i%2) and s.m(H+i*q,caisse(i),.16); [s.m(H+(i+x)*q,taiko(70,1.1,i),.24*g) for x,g in ((.5,.8),(.75,1.))]
    s.coupe(th+.03,R-.015,'m',.03,.01); th=R; q2,m=pas_de(th,b,.39); s.e(th,impact(8,.8),.62); s.e(th,pop(430,.16),.45); s.m(th,cymb(2.,4),.20); i=0                                          # il s'envole : le thème continue, plus léger
    while i<m: accord(th+i*q2,min(2,m-i)*q2,(B[1],B[2],('', 'F2 C3 F3 A3 C4','F2','F4 A4 C5 F5','F5 A5 C6'),B[2])[(i//2)%4],i+20); i+=2
    s.e(th,ballon(d-th+.02,5),.42); s.e(th,fouet(.5,31,(-.5,.9)),.5); s.e(d,ballon(e-d,6,1.),.34); s.e(d,slide(700,1900,e-d,8.,5,.2)*np.linspace(1,.2,int((e-d)*SR)),.10); s.e(e,chime(F_('A6 D7'),.03,3,.8),.34); s.e(e,glace(.5,4),.10); OUT.append((H,s.rend(1.05,1.,.17,.08,1.7,fin=b+.10)))
def fete():
    a,b=s0('s45'),s0('s48'); s=Sec(a,b,2.); m=s0('s46'); y=s0('s47'); s.e(a+.04,impact(12,.8),.66); s.e(a+.04,flame(1.4,12,.02,.9),.40); r=rng(5); [s.e(a+.12+.9*r.random(),whoosh(.5,500,4200,.3,1.,40+i,(r.uniform(-1,1),r.uniform(-1,1))),.16) for i in range(9)]; [s.e(a+.6+.055*i,pop(500+45*i,.09),.10,r.uniform(-.8,.8)) for i in range(12)]; s.e(a+.3,glace(1.6,8),.18)
    q,n=pas_de(a,y,.42); B=[('D2 A2 D3 F#3 A3 D4','D2','D4 F#4 A4 D5','F#4 A4 D5'),('G2 D3 G3 B3 D4','G1','D4 G4 B4 D5','G4 B4 D5'),('A2 E3 A3 C#4 E4','A1','E4 A4 C#5 E5','A4 C#5 E5'),('D3 A3 D4 F#4 A4','D2','F#4 A4 D5 F#5','A4 D5 F#5')]
    for i in range(0,n,2): x=B[(i//2)%4]; L=min(2,n-i)*q; s.m(a+i*q,cuivres(F_(x[0]),L+.05,i,1.,.03),.42); s.m(a+i*q,cordes(F_(x[2]),L+.1,.05,.3,.6,i),.26); s.m(a+i*q,choeur(F_(x[3]),L+.15,'a',i,.06,.35),.26); s.m(a+i*q,grosse(i),.36); g=F_(x[2]); [s.m(a+i*q+j*q/4,harpe(g[j%4]*(2 if j%8>3 else 1),j),.13,.5*math.sin(j)) for j in range(int(round(L/q*4)))]
    s.m(a+.04,cymb(2.4,6),.22); [s.m(a+i*q,bell(N(f),2.4,i,.9),.13) for i,f in enumerate(('D5','A4','F#4','A4','D5','E5')) if i<n]; ta=m+.10; tm=m+(y-m)*.52; s.e(m,fouet(.24,3),.3); s.e(ta+.04,cire(.25,4),.42); s.e(ta+.06,pop(300,.14),.30); s.e(ta+.24,whoosh(.26,200,1500,.4,.8,5,(-.5,.3)),.40); s.e(tm-.06,fouet(.22,5,(-.7,.7)),.40); s.e(tm+.12,cire(.22,6),.36); s.e(tm+.10,pop(380,.14),.28); s.e(tm+.22,zap(.34,2600,1200,5),.20)
    v=w('y04'); ta=max(y+.06,v-.62); tl=v-.10; tq=w('y04','Cuite'); s.e(ta+.02,pop(260,.16),.30); s.e(ta+.04,cire(.3,9),.42); s.e(tl,mixat(.5,[(0,cloth(.2,3),.8),(0,thud(130,.25,.5,3),.5),(0,metal(700,.6,3),.22)]),.60); s.e(tl+.02,hp(pn(.6,4),3000)*np.exp(-tt(.6)/.2)*.25,.5)
    s.m(y,cordes(F_('D3 A3 D4 F#4'),tl-y,.15,.03,.3,5),.20); s.m(tl+.10,cordes(F_('G2 D3 B3 D4'),b-tl,.25,.3,.32,6),.24); q=.21                                       # le motif, une dernière fois, à l'endroit
    for x,f,_ in MOTIF: s.m(tq+x*q,boite(N(f),int(x*4)),.34); s.m(tq+x*q,accordeon([N(f)/2],q*.9*max(.5,_),int(x*5)),.09)
    s.m(tq+4.9*q,mixat(1.5,[(i*.03,harpe(f,i),.2) for i,f in enumerate(F_('D3 A3 D4 F#4 A4 D5'))]),.9); OUT.append((a,s.rend(1.02,.95,.20,.08,2.,fin=b+.30)))
def mot():
    a,b=s0('s48'),s0('s52'); s=Sec(a,b,1.5); td=w('d02','dix',-.04); tr=max(w('d02','Il',-.12),td+.80); t1=tr+.34; t2=t1+.563; [s.m(td+.05+.062*i,boite(N(f),i,.8),.20+.014*i) for i,f in enumerate(('D5','E5','F#5','A5','B5','D6','E6','F#6','A6','B6'))]; c=s0('s49'); tm=w('d03','y',-.08); d=s0('s50'); ts=w('d04','Signé',-.05); tj=w('d04','jamais',-.04); e=s0('s51'); to=w('d05')
    s.m(a,cordes(F_('D3 A3 E4'),c-a+.1,.5,.3,.22,3),.17); [s.m(a+.05+i*.30,boite(N(f),i),.22) for i,f in enumerate(('A5','F#5','D5')) if a+.05+i*.30<td]; s.e(a,flame(d-a,31,.3,.3),.035); s.e(tr,anneau(t1-tr,t2-tr,c-tr+.1,4),.62); s.e(tr-.35,metal(3300,.3,5),.06)
    s.m(c,cordes(F_('D3 A#3 E4'),d-c+.1,.4,.2,.25,5),.18); s.e(c+.10,creak(.5,300,420,3),.12); s.e(tm-.04,fouet(.26,7),.30); s.e(tm+.05,rustle(.4,4),.26); s.e(tm+.10,glace(.7,6),.18); s.m(tm+.1,boite(N('F6'),3),.24); s.m(tm+.34,boite(N('E6'),4),.20)
    s.e(d+.02,rustle(.45,8),.40); s.m(d,bourdon(36.7,e-d+.05,6,.4),.30); s.m(d+.1,cordes(F_('D3 F3 C#4'),tj-d,.3,.03,.35,7,((0,.3),(1,1.)),10.),.17); s.e(tj-.10,fouet(.24,9),.42); s.m(tj,coup_sourd(6,1.1),.70); s.m(tj,cuivres(F_('D2 G#2 D3 D#3'),.8,8,1.,.02),.28); s.m(ts+.05,choeur(F_('D4 F4 A4 C#5'),max(.6,e-ts),'u',6,.2,.2),.20); s.m(ts+.10,bell(N('D3'),3.,8,.6),.34); [s.e(d+.3+i*.62,coeur(i),.30) for i in range(int((e-d-.3)/.62))]
    s.coupe(e-.02,b,'m',.02); s.e(e+.10,rustle(.25,5),.14); s.e(e+.02,tick(1200,4),.12); s.m(to+.30,pizz(N('D2'),4),.0); s.e(w('d05',None,.08,end=True),wind(1.2,300,1300,71),.42); OUT.append((a,s.rend(1.,1.,.20,.12,2.,fin=b+.35)))
def toits():
    a=s0('s52'); b=TOT; s=Sec(a,b,.4); tg=a+.55; t0=a+1.15; tn=b-.42; s.e(a,wind(tn-a+.1,300,1500,81),.55); s.m(a,bourdon(36.7,tn-a,9,.5),.40); [s.e(tg+.02*i,creak(.42,200+40*i,460+50*i,i),.14,(-.8,.8)[i%2]*.7) for i in range(9)]; s.e(tg,chaine(4,14,.5),.20); s.m(tg+.40,coup_sourd(3,1.1),.62); s.m(tg+.40,bell(N('D3'),4.,3,.7),.34)
    n=F_('D3 A3 D4 F4 G#4 A4 C#5 D5 F5 G#5')
    for k in range(10): t=t0+.085*k; s.m(t,taiko(50+3*k,1.3,k),.34+.03*k); s.m(t,choeur([n[k]],tn-t,'a',k,.03,.03,'o'),.055+.005*k,(-.7,.7)[k%2]*(k/10)); s.e(t,fouet(.18,k,((-.5,.3),(.5,-.3))[k%2]),.20)
    tf=t0+1.02                                                                   # les dix lanternes s'allument, les dix silhouettes se penchent
    for k in range(10): s.e(tf+.02*k,pouf(40+k,.20,1.5),.17,(-.7,.7)[k%2]*(k/10))
    s.m(tf+.05,coup_sourd(21,1.2),.66); s.e(tf+.03,creak(.40,150,320,33),.16); s.e(tn-.44,fouet(.42,31,(-.3,.3)),.34)
    s.m(t0+.85,cordes(F_('D2 D3 G#3 D4 D#4 A4'),tn-t0-.85,.1,.02,.8,5,((0,.35),(1,1.)),13.),.34); s.m(tn-.9,riser(.88,160,3800,5),.30); s.m(tn-.8,gonfle(.78,4),.24); s.coupe(tn,b+9,'me',.006); y=s.rend(1.05,1.,.14,.10,1.6,fin=tn-.01); fin=Sec(tn,b,.4); fin.e(tn,impact(9,1.),.80); fin.m(tn,cuivres(F_('D1 D2 A2'),.34,4,.9,.01),.34); OUT.append((a,y)); OUT.append((tn,fin.rend(1.,1.,.10,.10,1.)))
SECTIONS=dict(p1=[ouverture,pouvoirs,crepier,plume,yvon_,regle,girouette_,arrivee,combat1_,bonsoirs],p2=[entree_,combat2_,apprenti,envers,defi,duel_,soufflez,tempete_,retour,fete,mot,toits]).get(PART,[])                                    # p3 et p4 : bande3.py, bande4.py
def _un(k): OUT.clear(); t=time.time(); f=SECTIONS[k]; f(); return f.__name__,time.time()-t,[(a,m.astype(np.float32),e.astype(np.float32)) for a,(m,e) in OUT]
def construit(seul=None):
    """toutes les sections, quatre à la fois"""
    from multiprocessing import get_context
    n=int((TOT+.02)*SR); M=np.zeros((n,2)); E=np.zeros((n,2)); K=[k for k,f in enumerate(SECTIONS) if not seul or f.__name__ in seul]
    with get_context('fork').Pool(4) as po:
        for nom,d,L in po.imap(_un,K,1):
            for a,m,e in L: i=int(a*SR); q=min(len(m),n-i); M[i:i+q]+=m[:q]; E[i:i+q]+=e[:q]
            print('%-11s %.1f s'%(nom,d),flush=True)
    return M,E
def niveaux(y,titre='niveau par plan'):
    print(titre+' : '+'  '.join('%s %.0f'%(n,20*math.log10(np.sqrt((y[int(a*SR):int(b*SR)]**2).mean())+1e-9)) for n,a,b in PL))
def principal(seul=()):
    D='/home/user/anime/audio/'; M,E=construit(set(seul)); v=D+'voix_%s.wav'%PART; y=M+E
    if os.path.exists(v):
        import soundfile as sf; x,sr=sf.read(v); assert sr==SR; x=x if x.ndim==1 else x.mean(1); x=np.concatenate([x,np.zeros(max(0,len(M)-len(x)))])[:len(M)]
        for f_ in VOIX_FX: x=f_(x,sr)
        x=voice_chain(x); x=x/np.sqrt((x[np.abs(x)>.02]**2).mean())*.17; fd=place_voix(duck(M,x,9.5)*.58+duck(E,x,7.)*.68,x*1.08); y=fd+st(x)*1.08; np.save(D+'fond_%s.npy'%PART,fd.mean(1).astype(np.float32))
        np.save(D+'voix_mix_%s.npy'%PART,x.astype(np.float32))
    np.save(D+'pistes_%s.npy'%PART,np.stack([M,E]).astype(np.float32)); print('sonie %.1f LUFS, crête %.1f dBFS'%maitre(y,D+'bande_%s.wav'%PART,-14.,.70)); niveaux(y)
if __name__=='__main__': principal(sys.argv[1:])
