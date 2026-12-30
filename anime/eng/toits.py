"""Les toits, la nuit : ardoises et tuiles, faîtes, cheminées, mer de toits bleue sous une lune énorme. Faîte de combat le long de x, à z = ZF."""
from combat import *
from cast2 import *
from monde import *
from decor import *
import ville
ZF=10.6                                              # hauteur du faîte principal
def mats_toits():
    ville.town_mats(); M('ardo','#4b608f',rough=.42,coat=.22,noise=(12,.35),vary=.42,varys=.9); M('ardo2','#8b5a55',rough=.55,coat=.12,noise=(12,.35),vary=.40,varys=.9); M('faitM','#55608a',rough=.5,coat=.2,noise=(10,.3),vary=.25,varys=.8); M('sousT','#141a30',rough=.95); M('briqT','#8a5648',rough=.82,noise=(12,.5),vary=.36,varys=.8); M('potT','#b0674a',rough=.6,noise=(9,.35),vary=.2); M('enduiT','#a9a0a6',rough=.9,noise=(5,.3)); M('boisT','#4a3a3c',rough=.8,noise=(8,.4)); M('zinc','#8c98ae',rough=.35,metal=.8,noise=(12,.3))
def ecaille(w=.33,l=.50,mat='ardo'):
    """une ardoise en écaille, bas arrondi, dans le plan xz, face vers -y"""
    q=unary_union([rrect(0,l*.18,w-.012,l*.64,.012),ell(0,-l*.14,w/2-.006,l*.36,18)]); return extrude(q,.030,.009,mat,back=True)
def pan(L,S,mat='ardo',seed=0,w=.33,pas=.335):
    """un pan de toit : rangs d'écailles qui se recouvrent, du bas (z=0) au faîte (z=S), face vers -y"""
    r=random.Random(seed); e=ecaille(w,.50,mat); g=[box(L,.05,S,0,1,'sousT').at(0,.055,S/2)]; n=int(S/pas)+1; m=int(L/w)+1
    for j in range(n):
        for i in range(m+(j%2)):
            x=-L/2+(i+.5-(.5 if j%2 else 0))*L/m
            if abs(x)>L/2: x=math.copysign(L/2-.05,x)
            g.append(e.copy().rx(-3.6+r.uniform(-1.2,1.2)).rz(r.uniform(-1.5,1.5)).ry(r.uniform(-1.6,1.6)).at(x,-.012-r.uniform(0,.012),j*pas+.16))
    return join(g)
def toit(L=7.,W=2.5,H=2.5,seed=0,mat='ardo',corps=9.,lit=.6):
    """toit à deux pans, faîte à z=0 le long de x, murs dessous ; environ 2W de profondeur"""
    r=random.Random(seed+50); S=math.hypot(W,H); a=math.degrees(math.atan2(W,H)); g=[]
    p=pan(L,S,mat,seed); g+=[p.rx(-a).at(0,-W,-H),pan(L,S,mat,seed+7).rx(-a).at(0,-W,-H).rz(180)]
    k=int(L/.40); g+=[tube([(-L/2+i*L/k-.02,0,.015),(-L/2+(i+1)*L/k+.03,0,.030)],[.098,.112],14,'faitM') for i in range(k)]
    g+=[extrude(Polygon([(-W+.22,-H),(W-.22,-H),(0,-.20)]),.16,.01,'enduiT',back=True).rz(90).at(s*(L/2-.22),0,0) for s in (-1,1)]+[box(L-.40,2*W-.44,corps,0,1,'enduiT').at(0,0,-H-corps/2+.02)]
    g+=[box(.10,S+.10,.17,.02,1,'boisT').rx(s2*(90-a)).at(s*(L/2-.03),s2*-W/2,-H/2-.05) for s in (-1,1) for s2 in (-1,1)]+[tube([(-L/2-.05,s*(W+.06),-H-.02),(L/2+.05,s*(W+.06),-H-.02)],.065,12,'zinc') for s in (-1,1)]
    for i in range(max(1,int(L/2.1))):                                         # fenêtres sous l'égout
        x=-L/2+1.1+i*2.05; m='glassw' if r.random()<lit else 'sousT'; g+=[box(.72,.05,1.0,.01,1,m).at(x,-W+.20,-H-1.15)]+[box(.045,.08,1.0,.008,1,'boisT').at(x+q,-W+.17,-H-1.15) for q in (-.36,0,.36)]+[box(.80,.08,.05,.008,1,'boisT').at(x,-W+.17,-H-1.15+q) for q in (-.5,.0,.5)]
    return join(g)
def souche(h=1.15,w=.70,d=.52,pots=2,seed=0,coiffe=True):
    """souche de cheminée en briques, couronne, pots de terre ; base à z=0"""
    r=random.Random(seed); bh=.105; g=[box(w-.05,d-.05,h,0,1,'joint').at(0,0,h/2)]
    for j in range(int(h/bh)):
        z=(j+.5)*bh; o=j%2
        for s in (-1,1):
            n=3; g+=[soft(w/n-.012,.10,bh-.012,.014,'briqT',4).at(-w/2+(i+.5+(.5 if o else 0))*w/n,s*(d/2-.03),z) for i in range(n-o)]+[soft(.10,d/2-.012,bh-.012,.014,'briqT',4).at(s*(w/2-.03),-d/2+(i+.5)*d/2,z) for i in range(2)]
            if o: g+=[soft(w/n/2,.10,bh-.012,.014,'briqT',4).at(q*(w/2-w/n/4),s*(d/2-.03),z) for q in (-1,1)]
    if coiffe: g+=[soft(w+.14,d+.14,.085,.025,'enduiT',8).at(0,0,h+.03),soft(w+.04,d+.04,.06,.02,'enduiT',8).at(0,0,h+.10)]+[lathe([(.075,0),(.115,0,.01),(.105,.20,.02),(.125,.30,.01),(.122,.34,.01),(.085,.34),(.080,.10)],22,'potT').at((i-(pots-1)/2)*.30,0,h+.12) for i in range(pots)]
    return join(g)
class Nuit: pass
def mer_de_toits(D,vide=(),flammes=True,seed=4,y0=-4.,y1=120.,lit=.55):
    """la ville autour : rangées de maisons, un peu plus basses que le faîte de combat ; vide = [(x,y,r)]"""
    maisons(D,lit); D.toits=[]; D.ft=[]; r=random.Random(seed); y=y0; j=0
    while y<y1:
        w=7.4+.03*max(0,y); n=int((22+y*.80)/w)+1
        for i in range(-n,n+1):
            x=i*w+(w/2 if j%2 else 0)+r.uniform(-.8,.8); yy=y+r.uniform(-.9,.9)
            if any(math.hypot(x-a,yy-b)<c for a,b,c in vide): continue
            pose_maison(D,(i*3+j*5+7)%8,T(x,yy,r.uniform(-3.6,-1.5)-.012*max(0,y-20)**1.25)@RZ(90*r.randrange(4)+r.uniform(-9,9))@S(1,1,r.uniform(.90,1.12)),flammes and y<64,1.25)
        y+=8.2+.035*max(0,y); j+=1
    bl.obj('solN',box(420,420,.1,0,1,'joint').at(0,0,-6.)); return D
LUNE_T=(26,150,62)
def toits(X,dur=None,spp=5,W=720,H=1280,lit=.55,flammes=True,vide=((0,0,8.5),(8,0,7.),(-8,0,7.)),lune_=LUNE_T,rl=30,cam=(0,-6,11.),decor_=True,etoiles_=1.,w={}):
    """la scène des toits : trois faîtes alignés sur x (A à gauche, B au centre, C à droite), cheminées, girouette, lune"""
    P=Plan(X.nom,dur or X.dur,'noir',W=W,H=H,spp=spp,**{**dict(stars=etoiles_,amb=.42,se=1.15,hz=dict(dens=.0095,start=11,top=34,max=.90,col='#13224f',sun='#5f82d0')),**w}); mats_toits(); combat_mats(); mats_toits(); lune_mat('#fbeedd',1.25); P.D=D=Nuit(); mer_de_toits(D,vide,flammes,lit=lit) if decor_ else None
    mk=lambda n,f,m: bl.obj(n,bl.mesh(n,cache('to_'+n,f)),M=m); P.fa=[(-9.6,-3.0,ZF-.35),(-2.6,3.4,ZF),(4.3,10.6,ZF+.55)]
    mk('toitA',lambda: toit(6.6,2.6,2.5,1,'ardo2'),T(-6.3,.15,ZF-.35)); mk('toitB',lambda: toit(6.0,2.6,2.6,2,'ardo'),T(.4,0,ZF)); mk('toitC',lambda: toit(6.3,2.6,2.5,3,'ardo'),T(7.45,.1,ZF+.55))
    P.chem=[(-5.0,.55,ZF-.75,1.35),(2.35,-.62,ZF-.95,1.55),(8.8,.55,ZF-.05,1.25)]; [mk('souche%d'%k,lambda h=h,k=k: souche(h,seed=k),T(x,y,z)) for k,(x,y,z,h) in enumerate(P.chem)]
    mt,cq=girouette(); P.gir=T(-1.9,0,ZF+.02); bl.obj('mat',bl.mesh('mat',mt.sc(.72)),M=P.gir); P.coq=bl.obj('coqp',bl.mesh('coqp',cq.sc(.72)),M=P.gir)
    if lune_ is not None: P.lune=lune(lune_,rl,cam)
    if decor_ and flammes: [fx.flicker(o,1,T(*p)@S(q),1,i) for i,(o,p,q) in enumerate(D.ft)] if False else None
    return P
def lum_toits(P,k=1.,vers=(0,0,ZF+1.)):
    """clair de lune : grande nappe bleue derrière, bord froid, un peu de ciel devant"""
    v=np.array(vers,float); froid_=[(900*k,'#9db8ff',(5.5,7.5,7.5),2.2),(520*k,'#7f9ef5',(-6.5,4.5,4.5),1.6),(120*k,'#8aa6f0',(-3.,-6.5,3.2),1.8)]
    for i,(e,col,o,s) in enumerate(froid_): bl.light('AREA','lt%d'%i,e,hx(col),bl.look(v+np.array(o),v),size=s)
