import sys; sys.path.insert(0,'/home/user/anime/eng')
from plan import *
def build(dur=3.0):
    P=Plan('a01',dur,'soir',W=720,H=1280,spp=5); nuage_mat(); D=place(bunt=True); ville_autour(D); soleil_passe(D,-74,78,garde=((-52,9),(-14,8),(24,7))); mer_nuages(); r=random.Random(3)
    pts=[]
    def z(r):
        for _ in range(60):
            a=r.uniform(0,6.283); q=r.uniform(2.6,11.5); x,y=q*math.cos(a),q*math.sin(a)
            if r.random()<.35: x,y=r.uniform(-2.6,2.6),r.uniform(12,44)
            if abs(x)<.9 or (x<-3.4 and 3<y<9): continue
            if all(math.hypot(x-u,y-v)>1.2 for u,v in pts): break
        pts.append((x,y)); return x,y,r.uniform(0,360)
    foule(D,56,z,3)
    for k,(x,y,zz,s,sd) in enumerate(((30,-116,74,15,1),(78,-126,70,13,2),(47,-128,97,12,3),(84,-84,45,9,1),(38,-74,46,8,2),(-140,330,90,66,1),(110,340,120,74,2),(-20,460,70,90,3),(210,300,60,60,0))): bl.obj('nuage',bl.mesh('nu%d'%sd,nuage(sd,1.)),M=T(x,y,zz)@RZ(k*47)@S(s,s*.8,s*.62))
    d=P.dur; KP=[(0,(52,-150,92)),(.16*d,(66,-104,62)),(.36*d,(56,-40,19)),(.52*d,(30,-17.6,4.6)),(.66*d,(5.5,-1.5,2.5)),(.78*d,(0,16,3.4)),(.90*d,(0,38,17)),(d,(0,51,40))]; KT=[(0,(6,-30,14)),(.16*d,(6,0,14)),(.36*d,(6,-3,8)),(.52*d,(2,1,4.6)),(.66*d,(-1.5,22,7)),(.78*d,(0,50,20)),(.90*d,(0,65,42)),(d,(.2,66.2,47.6))]; KF=[(0,56),(.36*d,66),(.78*d,72),(d,44)]; KR=[(0,-14),(.20*d,-9),(.40*d,12),(.60*d,-13),(.78*d,3),(d,0)]
    P.brume(dens=lambda t: lerp(.0030,.0085,ease(t,.25*d,.55*d)),start=lambda t: lerp(30,9,ease(t,.25*d,.55*d)))
    P.camera(lambda t: dict(p=keys(t,KP),t=keys(t,KT),fov=keys(t,KF),roll=keys(t,KR),fs=16),hand=.2,dof=False)
    n=P.n; D.gf.hide_render=True; fx.flamme_heros('gf',n,9.4,2.15,None,T(.3,66,44.4),seed=2,speed=.55)
    return P
if __name__=='__main__':
    P=build(); m=sys.argv[1]; print('scène prête',len(bpy.data.objects),flush=True)
    if m=='essai': a,b=int(sys.argv[2]),int(sys.argv[3]); P.rendu('essai',range(a,min(b,P.n),int(sys.argv[4]) if len(sys.argv)>4 else 1))
    else: P.rendu('final',[int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else None)
