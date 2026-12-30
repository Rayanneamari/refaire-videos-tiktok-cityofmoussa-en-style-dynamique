"""l'allumoir : une perche de laiton et de bois tente d'allumer la bougie sans mèche (deux petits coups), puis sa flamme abandonne"""
import math,numpy as np
import bl,fx,mats
from mats import M,hx
from geo import T,S,RX,RY,RZ,lathe,tube,join,torus
from jeu import ease
from shp import flame_mesh
from combat import cles,nv
import props
def temps(t2,t3): return dict(e=t2+.18,a=t2+.52,b=t2+.80,x=t3+.05,s=t3+.27)         # entrée, coup 1, coup 2, la flamme s'éteint, sortie (sert aussi au son)
def allumoir(P,Mb,q,h=.40,d=(-.80,-.30,-.52)):
    """Mb : repère de la bougie image par image ; q = temps(...) ; d : direction du manche"""
    if 'cire_a' not in mats.DEF: M('cire_a','#f3e3bd',rough=.45,wax=True); M('laiton_a','#d79a3c',rough=.24,metal=1.); M('bois_a','#5a3420',rough=.55,coat=.25)
    z=nv(np.array(d,float)); x=nv(np.cross([0,0,1.],z)); y=np.cross(z,x); R=np.eye(4); R[:3,0],R[:3,1],R[:3,2]=x,y,z
    me=join([lathe([(0,0),(.0075,.002,.003),(.0085,.10),(0,.10)],16,'cire_a'),lathe([(0,.075),(.0125,.078,.003),(.0165,.115,.006),(.0125,.150,.004),(.0165,.160,.003),(.0165,.178,.003),(.0125,.190,.003),(0,.190)],22,'laiton_a'),torus(.020,.0048,22,8,'laiton_a').at(0,0,.169),tube([(0,0,.185),(0,0,.80),(0,0,1.7)],.0115,14,'bois_a')])
    o=bl.obj('allumoir',bl.mesh('allumoir',me)); f=bl.obj('allu_f',bl.mesh('allu_f',flame_mesh(.105,.026))); l=bl.light('POINT','allu_l',0,hx('#ffb45a'),shadow_soft_size=.03)
    K=[(0,(-.95,-.24,-.34)),(q['e'],(-.075,-.05,.095),.26,'out'),(q['a']-.09,(-.018,-.02,.004),.09,'in'),(q['a']+.02,(-.030,-.03,.066),.15,'out'),(q['b']-.08,(.012,-.02,.004),.08,'in'),(q['b']+.02,(-.012,-.03,.052),.18,'out'),(q['x']+.03,(-.020,-.03,.030),.20,'ez'),(q['s'],(-.98,-.26,-.36),.26,'in')]
    Mo=[];Mf=[];E=[];Pt=[]
    for i,t in enumerate(P.t):
        p=(Mb[i]@np.append(np.array(cles(t,K))+[0,0,h],1.))[:3]; k=ease(t,q['x']-.02,q['x']+.10); w=3.*math.sin(38*(t-q['a']))*math.exp(-9*abs(t-q['a']))*(t>q['a'])+3.*math.sin(38*(t-q['b']))*math.exp(-9*abs(t-q['b']))*(t>q['b'])
        Mo.append(T(*p)@RY(w)@R); s=(1-k)*(1+.35*math.exp(-60*(t-q['x']+.06)**2)); v=(np.array(cles(min(t+.02,P.dur),K))-np.array(cles(max(0,t-.02),K)))/.04; fl=1+.16*fx.noise1(t*9,3)
        Mf.append(T(*(p+np.array([0,0,-.004])))@RY(float(np.clip(-v[0]*16,-58,58))+7*fx.noise1(t*6,1))@RX(5*fx.noise1(t*5,2))@S(max(1e-4,s*(1-.05*fx.noise1(t*11,5))),max(1e-4,s),max(1e-4,s*fl))); E.append(5.5*s*fl); Pt.append(p+[-.03,-.06,.06])
    bl.A.mats(o,Mo); bl.A.mats(f,Mf); bl.A.mats(l,[T(*p) for p in Pt]); fx.lumiere(l,E); vis=[1. if q['e']-.04<t<q['s']+.30 else 0. for t in P.t]; bl.A.hide(o,vis); bl.A.hide(f,[a*(1. if t<q['x']+.10 else 0.) for a,t in zip(vis,P.t)])
    base=np.array([Mb[i]@np.array([-.012,-.02,h+.045,1.]) for i in range(P.n)])[:,:3]                                                # filet de fumée après l'extinction
    fx.par_image('allu_v',[props.vapeur(base[i]+[-.004,0,0],.06+.34*ease(t,q['x'],q['x']+.55),3,9,t,W=.035) if t>q['x']+.02 else None for i,t in enumerate(P.t)])
