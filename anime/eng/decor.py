"""Les décors assemblés : la place, la ville vue du ciel, la foule."""
from monde import *
from cast import *
import cast,fx,ville
class Decor: pass
def maisons(D,lit=.45):
    if getattr(D,'hs',None) is None: D.hs=houses(lit); D.hm=[bl.mesh('mais%d'%i,h[0]) for i,h in enumerate(D.hs)]; D.fm=bl.mesh('flame',flame_mesh())
def pose_maison(D,i,M,flames=True,sc=1.):
    m,inf,fl=D.hs[i]; h=bl.obj('maison',D.hm[i],M=M); D.__dict__.setdefault('mai',[]).append((h,M[0,3],M[1,3]))
    for x,y,z,q in fl:
        p=(M@np.array([x,y,z,1]))[:3]; D.toits.append(p); 
        if flames: o=bl.obj('ft',D.fm,M=T(*p)@S(q*.95*sc)); D.ft.append((o,p,q*.95*sc))
def place(lit=.45,ground=20,rings=2,seed=2,bunt=True,flames=True,props=True,cobble=True,candle=True,stand=True,sign=True):
    """la place centrale ; nord = +y, la grande bougie au bout de la rue"""
    D=Decor(); D.toits=[]; D.ft=[]; maisons(D,lit); r=random.Random(seed); D.r1=15.2; n=18
    for i in range(n):
        th=360*i/n+90
        if i in (0,6,12): continue                                          # trois rues
        k=(i*5+2)%8; a=th+(3 if i in(1,7,13) else -3 if i in(17,5,11) else 0); rr=D.r1+r.uniform(-.25,.5); pose_maison(D,k,T(rr*math.cos(math.radians(a)),rr*math.sin(math.radians(a)),-.05)@RZ(a-90)@S(1,1,r.uniform(.94,1.12)),flames)
    if rings>1:
        for i in range(27):
            th=360*i/27+90; rr=25.5+r.uniform(-.5,1.5)
            if min(abs((th-q+180)%360-180) for q in (90,210,330))<9: continue
            pose_maison(D,(i*3+1)%8,T(rr*math.cos(math.radians(th)),rr*math.sin(math.radians(th)),r.uniform(.6,2.2))@RZ(th-90)@S(1,1,r.uniform(1.,1.25)),flames)
        for q in (90,210,330):                                              # rues : deux files de maisons
            for j in range(6):
                for s in (-1,1): d=22+j*5.3; mm=RZ(q-90)@T(s*(4.3+.12*j),d,-.05-.04*j)@RZ(-90*s)@S(1,1,r.uniform(.95,1.2)); pose_maison(D,(j*3+(s>0)*4+q//30)%8,mm,flames)
    if cobble:
        ms=[bl.mesh('pav%d'%k,paves(seed=k)) for k in range(3)]
        for i in range(-7,8):
            for j in range(-7,8):
                if math.hypot(i*4,j*4)<ground+3: bl.obj('pave',ms[(i*5+j*3)%3],M=T(i*4,j*4,0)@RZ(90*((i*7+j*11)%4)))
        for q in (90,210,330):
            for j in range(5,14):
                for s in (-1,0,1): bl.obj('pave',ms[(s+j)%3],M=RZ(q-90)@T(s*4,j*4,0 if j<6 else -.02)@RZ(90*((s*3+j)%4)))
    M('terre0','#7a6650',rough=.95,noise=(3,.4)); bl.obj('fond',lathe([(0,0),(150,0)],64,'terre0'),M=T(0,0,-.12))
    if candle: D.gb=bl.obj('gbougie',bl.mesh('gbougie',grande_bougie()),M=T(0,66,-1)); D.gf=bl.obj('gflamme',D.fm,M=T(.3,66,44.6)@S(46,46,54))
    if stand: D.et=T(-5.6,6.4,0)@RZ(24); bl.obj('etal',bl.mesh('etal',etal()),M=D.et)
    if sign: bl.obj('panneau',bl.mesh('panneau',panneau()),M=T(4.4,5.4,0)@RZ(-16))
    D.lamps=[]
    if props:
        lp=bl.mesh('lampad',ville.KT.lamppost(3.7)); cr=[bl.mesh('caisse%d'%k,ville.KT.crate(f,k)) for k,f in enumerate(('fl_red','fl_org','leaf2'))]; tn=tonneau(); bt=bl.mesh('tonneau',tn)
        for i,a in enumerate((52,128,172,232,276,308,8)): x,y=11.6*math.cos(math.radians(a)),11.6*math.sin(math.radians(a)); bl.obj('lampad',lp,M=T(x,y,0)@RZ(a)); D.lamps.append((x,y,3.65))
        for i in range(16):
            a=math.radians(r.uniform(0,360)); 
            if min(abs((math.degrees(a)-q+180)%360-180) for q in (90,210,330))<17: continue
            q=r.uniform(12.9,13.7); x,y=q*math.cos(a),q*math.sin(a)
            for k in range(r.randint(1,3)): u,v=r.uniform(-.8,.8),r.uniform(-.4,.4); (bl.obj('caisse',cr[r.randrange(3)],M=T(x+u,y+v,0)@RZ(math.degrees(a)-90+r.uniform(-25,25))) if r.random()<.5 else bl.obj('tonneau',bt,M=T(x+u,y+v,0)@RZ(r.uniform(0,360))))
        bu=bl.mesh('jardin',ville.KT.bush(3,.55,'fl_pink')); 
        for a in (40,64,118,142,200,222,250,290,318,350): q=13.5; bl.obj('buisson',bu,M=T(q*math.cos(math.radians(a)),q*math.sin(math.radians(a)),0)@RZ(a*3))
    if bunt:
        P=lambda a,z,rr=14.6: (rr*math.cos(math.radians(a)),rr*math.sin(math.radians(a)),z)
        for k,(a,b,z,kd) in enumerate(((58,148,7.6,'fanions'),(122,32,8.4,'fanions'),(70,110,6.4,'lampions'),(20,160,9.2,'fanions'),(200,250,7.4,'fanions'),(290,340,7.6,'fanions'),(165,215,6.8,'lampions'))): L=np.linalg.norm(np.array(P(a,0))-np.array(P(b,0))); bl.obj('guirl',guirlande(P(a,z),P(b,z-.4),L*.055,int(L/ .62) if kd=='fanions' else int(L/1.5),kd,k))
    return D
def soleil_passe(D,az,w=62,c=(0,0),garde=()):
    """triche d'éclairage : les maisons côté soleil ne portent plus d'ombre sur la place"""
    for h,x,y in D.mai: 
        a=math.degrees(math.atan2(x-c[0],y-c[1])); d=(a-az+180)%360-180; h.visible_shadow=abs(d)>w or any(abs(d-g)<e for g,e in garde)
def tonneau():
    g=[lathe([(0,0),(.27,0,.02),(.33,.40,.2),(.27,.80,.02),(.245,.80,.01),(.24,.75),(0,.75)],26,'bois')]+[torus(q,.013,30,8,'fonte').sc(1,1,1.6).at(0,0,z) for q,z in ((.292,.12),(.318,.27),(.318,.53),(.292,.68))]; return join(g)
def foule(D,n,zone,seed=0,face=None,flames=True,hb=12,sz=1.,poses=None):
    """habitants figés (un maillage chacun) avec leur bougie ; zone(r) -> (x,y,cap)"""
    if not hasattr(D,'hab'):
        D.hab=[]
        for k in range(hb):
            c=Char('hab%d'%k,habitant,seed=k+20,mk=False); c.arrondit(); r=random.Random(k); p=pose(sR=r.uniform(-15,45),oR=r.uniform(5,18),eR=r.uniform(10,80),sL=r.uniform(-15,45),oL=r.uniform(5,18),eL=r.uniform(10,80),nz=r.uniform(-25,25),nx=r.uniform(-8,4),gR=r.uniform(-14,14),gL=r.uniform(-14,14),ty=r.uniform(-3,3)); c.face(**dict(mouth=r.choice(('line','open')),mo=.4,sm=.6,gx=r.uniform(-.5,.5))); D.hab.append((bl.mesh('habf%d'%k,c.posed(p)),c.top))
        D.cb=[bl.mesh('cbf%d'%k,join([holder(.052),candle(.30,.052,k)])) for k in range(4)]; D.pf=[]
    r=random.Random(seed)
    for i in range(n):
        x,y,cap=zone(r); m,top=D.hab[(i*7+seed)%len(D.hab)]; o=bl.obj('hab',m,M=T(x,y,0)@RZ(cap)@S(sz)); z=(top+.12)*sz; bl.obj('cbf',D.cb[i%4],M=T(x,y,z)@RZ(r.uniform(0,360))@S(sz))
        if flames: f=bl.obj('fp',D.fm,M=T(x,y,z+.312*sz)@S(1.15*sz)); D.pf.append((f,(x,y,z+.312*sz),1.15*sz))
    return D
def sol_z(r): return -.012*np.maximum(0,np.asarray(r,float)-30)**1.55
def ville_autour(D,rmax=104,seed=5,flames=True,fk=1.7):
    """le reste de la ville, en anneaux sur la colline"""
    r=random.Random(seed); rr=37.
    while rr<rmax:
        n=int(2*math.pi*rr/6.0)
        for i in range(n):
            th=360*(i+.5*r.random())/n+90
            if min(abs((th-q+180)%360-180) for q in (90,210,330))<math.degrees(7.4/rr): continue
            q=rr+r.uniform(-1.6,1.6); a=math.radians(th); z=float(sol_z(q))-.3; k=(i*3+int(rr))%8; flip=180 if r.random()<.35 else 0; pose_maison(D,k,T(q*math.cos(a),q*math.sin(a),z)@RZ(th-90+flip+r.uniform(-7,7))@S(1,1,r.uniform(.92,1.35)),flames,fk)
        rr+=r.uniform(9.2,10.6)
    tr=[bl.mesh('arbre%d'%k,cache('arbre%d'%k,lambda k=k: ville.KT.tree(k,4.6+k*.6,1.7+.2*k))) for k in range(3)]
    for i in range(330):
        a=r.uniform(0,6.283); q=rmax+r.uniform(-7,62) if i%5 else r.uniform(44,rmax); 
        if i%5==0 and min(abs((math.degrees(a)-g_+180)%360-180) for g_ in (90,210,330))<9: continue
        k=r.uniform(.9,1.7); bl.obj('arbre',tr[i%3],M=T(q*math.cos(a),q*math.sin(a),float(sol_z(q))-.4)@RZ(r.uniform(0,360))@S(k))
    R=np.concatenate([np.linspace(0,60,14),np.linspace(66,190,24)]); M('herbe0','#7d8a4a',rough=.95,noise=(1.2,.6),vary=.3,varys=.12); bl.obj('colline',lathe([(float(x),float(sol_z(x))-.35) for x in R],96,'herbe0'))
def mer_nuages(z=-26.,n=64,rin=125,rout=620,seed=3,s=(46,96)):
    r=random.Random(seed)
    for i in range(n): a=2*math.pi*i/n*1.0+r.uniform(-.1,.1); q=r.uniform(rin,rout) if i%3 else rin+r.uniform(0,40); k=r.uniform(*s); bl.obj('nuage',bl.mesh('nu%d'%(i%4),nuage(i%4,1.)),M=T(q*math.cos(a),q*math.sin(a),z+r.uniform(-6,6))@RZ(r.uniform(0,360))@S(k,k*.8,k*r.uniform(.4,.6)))
