"""Le dessin du panneau « interdit de souffler » prend vie : la petite tête gonfle les joues, pousse la barre rouge en soufflant… et se la prend en pleine figure."""
from plan import *
from geo import ell,stroke,star,flatpoly,extrude,join,lathe
from shapely.affinity import affine_transform
import fx
A_=.80; loc=lambda x,y: np.array([(x-.5)*A_,(.5-y)*A_])                              # coordonnées du dessin -> mètres sur le panneau
CF=loc(.36,.50); H_=np.array([.232,.232]); N_=np.array([-1.,1.])/math.sqrt(2)           # centre de la tête, charnière de la barre, côté de la tête
def matieres():
    for n,c in (('pv_creme','#f6efdb'),('pv_rouge','#c4261f'),('pv_encre','#2a1d22'),('pv_peau','#f2bd92'),('pv_joue','#e8694f'),('pv_bouche','#7a1f22'),('pv_bleu','#4f86c6'),('pv_eclat','#ffe28a')): M(n,c,rough=.35,coat=.4)
def tete(gonfle,souf,ecr,t):
    """une image de la petite tête ; gonfle, souf, ecr de 0 à 1 (joues pleines, souffle, écrasée)"""
    r=1+.24*gonfle-.04*souf; k=1-.30*ecr; e=1+.14*ecr; A=np.outer(N_,N_)*k+(np.eye(2)-np.outer(N_,N_))*e; A=A*r; c=CF+N_*(.026*ecr)+np.array([.004*math.sin(t*70)*souf,.003*math.cos(t*83)*souf])
    q=lambda p: affine_transform(p,[A[0,0],A[0,1],A[1,0],A[1,1],c[0],c[1]]); L=[flatpoly(q(ell(0,0,.124,.124,48)),'pv_encre',0.),flatpoly(q(ell(0,0,.109,.109,48)),'pv_peau',-.0010)]
    j=.0224*(1+1.1*gonfle+.3*ecr); L.append(flatpoly(q(ell(-.004+.030*gonfle,-.030,j,j*.92,24)),'pv_joue',-.0018)); L+= [flatpoly(q(ell(-.078,-.030,j*.72,j*.66,20)),'pv_joue',-.0018)] if gonfle>.15 or ecr>.3 else []
    if ecr>.12:
        for s,x in ((1,-.044),(-1,.034)): L.append(flatpoly(q(stroke([(x-s*.017,.054),(x+s*.012,.036),(x-s*.017,.018)],.0115)),'pv_encre',-.0026))
        L.append(flatpoly(q(stroke([(.020+.056*u,-.046+.0075*math.sin(u*14+t*9)) for u in np.linspace(0,1,14)],.0110)),'pv_encre',-.0026))
    else:
        o=max(.10,1-.95*max(gonfle*.55,souf))
        for x in (-.036,.032): L.append(flatpoly(q(ell(x,.036,.0148,.0148*o,18)),'pv_encre',-.0026))
        if souf>.1: L+=[flatpoly(q(stroke([(x-.020,.066-s*.010),(x+.018,.066+s*.010)],.010)),'pv_encre',-.0026) for s,x in ((-1,-.036),(1,.032))]
        w=1-.55*gonfle*(1-souf); L.append(flatpoly(q(ell(.076+.012*souf,-.036,.024*w*(1+.25*souf),.029*w*(1-.10*souf),20)),'pv_bouche',-.0026))
    return join(L)
def vent(t,g,lg):
    """les trois filets de souffle ; g : longueur, lg : agitation"""
    if g<.03: return None
    L=[]; D=ell(0,0,.300,.300,48)
    for i,(dy,l) in enumerate(((-.075,.20),(0,.27),(.075,.20))):
        z0=(.5-(.545+dy*.75))*A_; z1=(.5-(.545+dy*1.2))*A_; X=np.linspace(0,1,22); x=(.53-.5)*A_+l*A_*g*X; z=z0+(z1-z0)*X+(.010+.017*lg)*np.sin(X*6.6-t*(4+34*lg)+i*1.7)*np.minimum(1,X*3); p=stroke(np.stack([x,z],1),.0180).intersection(D)
        if not p.is_empty: L.append(flatpoly(p,'pv_bleu',0.))
    return join(L) if L else None
def panneau_vif(P,S_,ta,th,ob=None):
    """S_ : repère du panneau (la vibration reste dans son plan : le dessin, refait à chaque image, ne passe jamais derrière le fond) ; ta : la tête commence à gonfler ; th : la barre s'abat. ob : panneau du décor, qui vibre avec"""
    matieres(); d=max(.30,th-ta); t1,t2,t3=ta+.40*d,ta+.46*d,th-.075; T_=P.t
    g=lambda t: back(t,ta,t1,2.2)*(1-.72*ease(t,t2,t2+.10))*(t<th); so=lambda t: ease(t,t2,t2+.06)*(t<th); ch=lambda t: math.exp(-7*(t-th))*math.cos(38*(t-th)) if t>=th else 0.; ec=lambda t: 0. if t<th-1e-6 else .62+.38*ch(t)+.02*math.sin(t*40)
    ang=lambda t: (39*eout(t,t2,t2+.20)+2.2*math.sin(t*64)*so(t))*(1-ein(t,t3,th,2)) if t<th else 7*abs(ch(t))*(t>th+.02); vib=lambda t: S_@RY(1.3*ch(t)); F_=lambda t,y: vib(t)@T(0,y,2.45)
    if ob is not None: bl.A.mats(ob,[vib(t) for t in T_])
    fo=bl.obj('pv_fond',bl.mesh('pv_fond',flatpoly(ell(0,0,.390,.390,72),'pv_creme'))); bl.A.mats(fo,[F_(t,-.002) for t in T_])
    an=bl.obj('pv_anneau',bl.mesh('pv_anneau',lathe([(.302,0),(.370,0),(.370,.010,.003),(.302,.010,.003),(.302,0)],96,'pv_rouge').rx(90))); bl.A.mats(an,[F_(t,-.012) for t in T_])
    ba=bl.obj('pv_barre',bl.mesh('pv_barre',join([extrude(stroke([(0,0),(-.464,-.464)],.066,14),.013,.004,'pv_rouge'),extrude(ell(0,0,.012,.012,16),.004,.001,'silver').at(0,-.013,0)]))); bl.A.mats(ba,[F_(t,-.024)@T(H_[0],0,H_[1])@RY(-ang(t)) for t in T_])
    fx.par_image('pv_tete',[tete(max(0.,g(t)),so(t),max(0.,ec(t)),t).xf(F_(t,-.007)) for t in T_]); lg=lambda t: 1. if t<ta else ((1-ease(t,ta,ta+.10)) if t<t2 else (1.35*eout(t,t2,t2+.12) if t<th-.02 else 0.)); G=[]
    for t in T_: v=vent(t,lg(t),so(t)); G.append(v.xf(F_(t,-.005)) if v is not None else None)
    fx.par_image('pv_vent',G); E=[]
    for t in T_:                                                                         # le choc : étoile de bande dessinée, derrière la tête
        k=(t-th+.02)/.24; e=None
        if 0<=k<1: r=.255*(.80+.20*eout(k,0,.3))*(1-ein(k,.35,1.,2)); p=CF+.18*(np.array([0.,0.])-CF); e=join([flatpoly(star(p[0],p[1],r*1.10,r*.60,9,12+30*k),'pv_encre',0.),flatpoly(star(p[0],p[1],r,r*.50,9,12+30*k),'pv_eclat',-.0008)]).xf(F_(t,-.0058))
        E.append(e)
    fx.par_image('pv_choc',E); B=[]; M('pv_bosse','#e2574a',rough=.35,coat=.4)
    for t in T_:                                                                         # sonné : une bosse pousse, trois petites étoiles tournent autour de la tête
        b=back(t,th+.24,th+.44,3.2); e=None
        if b>.02:
            c=CF+N_*.026; w=1+.10*math.sin(t*15)*math.exp(-2.6*max(0,t-th-.44)); p=c+np.array([-.040,.120]); h=.050*b*w; g_=[flatpoly(ell(p[0],p[1]+h*.42,.0300*min(1,b)+.0085,h+.0085,26),'pv_encre',0.),flatpoly(ell(p[0],p[1]+h*.42,.0300*min(1,b),h,26),'pv_bosse',-.0006)]; u0=ease(t,th+.30,th+.46)
            for k in range(3):
                a=t*5.4+k*2.0944; q_=c+np.array([-.020+.150*math.cos(a),.138+.034*math.sin(a)]); r=.031*u0*(1-.22*math.sin(a)); d=0. if math.sin(a)>0 else -.0034
                if r>.003: g_+=[flatpoly(star(q_[0],q_[1],r*1.42,r*.70,5,40*t+k*20),'pv_encre',d-.0002),flatpoly(star(q_[0],q_[1],r,r*.46,5,40*t+k*20),'pv_eclat',d-.0010)]
            e=join(g_).xf(F_(t,-.0064))
        B.append(e)
    fx.par_image('pv_sonne',B); return th
