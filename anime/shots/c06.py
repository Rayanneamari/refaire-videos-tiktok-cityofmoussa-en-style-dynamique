import sys; sys.path.insert(0,'/home/user/anime/eng')
from jeu import *
def build(dur=2.8,mots=None):
    """« …de flamme ! » : élan, la bougie monte, la spirale de feu jaillit, la caméra tourne autour de Plume et recule"""
    P=Plan('c06',dur,'noir',W=720,H=1280,spp=5); lune_mat(); D=place(lit=0.,flames=False,sign=False,stand=False); D.gf.hide_render=True; lune((-50,150,82),27,(0,0,1)); n=P.n
    c=Char('plume',plume); head_candle(c,candle_plume(),False,holderR=.058); H=.44                                                        # H : instant du coup
    mots=mots or [('de',.30,.40),('flamme',.42,1.30),('!',1.30,1.55)]
    A=pose(y=1.2,yaw=8,tx=16,tz=22,sR=-34,oR=24,eR=26,sL=44,oL=22,eL=66,nx=2,nz=-14,gR=-20,qR=10,kR=26,gL=30,qL=10,kL=34,fL=0,hz=-.10)
    A2=pose(y=1.2,yaw=8,tx=24,tz=34,sR=-58,oR=26,eR=30,sL=56,oL=24,eL=74,nx=4,nz=-22,gR=-24,qR=10,kR=34,gL=36,qL=11,kL=46,fL=0,hz=-.17)
    B=pose(y=1.2,yaw=8,tx=-9,tz=-12,sR=158,oR=17,eR=8,sL=-40,oL=38,eL=30,nx=-8,nz=8,ny=-4,gR=18,qR=10,kR=8,gL=-24,qL=13,kL=12,fL=8,hz=-.03)
    C_=pose(y=1.2,yaw=8,tx=-6,tz=-10,sR=150,oR=20,eR=14,sL=-34,oL=34,eL=38,nx=-6,nz=6,ny=-4,gR=16,qR=9,kR=10,gL=-22,qL=12,kL=14,fL=8,hz=-.04)
    Ps=suite(c,n,[(0,A),(.02,A2,.24,'ez'),(H-.12,B,.17),(H+.35,C_,.5,'ez')],seed=3,vie=1.6)
    for i,p in enumerate(Ps): t=i/FPS; p['z']+=.13*math.sin(math.pi*min(1,max(0,(t-(H-.10))/.30))); v=ease(t,H,H+.2); p['tx']+=1.2*v*fx.noise1(t*7,1); p['nz']+=1.5*v*fx.noise1(t*8,2); p['sR']+=2.*v*fx.noise1(t*9,3)
    wind=lambda t,q: np.array([10+16*ease(t,H,H+.3)+8*math.sin(t*6+q[2]*2),5+5*math.sin(t*5.1+1),3+12*ease(t,H,H+.3)+6*math.sin(t*7.1+q[0]*3)]); Ws=anime(c,Ps,wind,cand=False)
    P.face(c,visage(dict(tilt=.05,ba=17,brow=-.05,mouth='teeth',mo=.4,mw=.22,openL=.9,openR=.9,lid=.2,iris2='#ffd24a',sm=.1),None,cles=((.28,dict(mouth='open',mo=.9,mw=.28,openL=1.08,openR=1.08,lid=.10)),(.62,dict(mo=1.,mw=.30)),(1.62,dict(mo=.75,mw=.27)))))
    # la bougie dans la main droite, mèche en haut
    b=c.ex['boug']; c.ex['hold'].hide_render=True; Mb=[]
    for w in Ws: h=w['handR']; q=(h@np.array([0,-.02,-.10,1]))[:3]; u=-(h[:3,2]/np.linalg.norm(h[:3,2]))*1.; u=u*.55+np.array([0,0,.45]) if u[2]>-.2 else u*.3+np.array([.0,-.2,.6]); u/=np.linalg.norm(u); x=np.cross([0,-1.,0],u); x/=np.linalg.norm(x); m=np.eye(4); m[:3,0]=x; m[:3,1]=np.cross(u,x); m[:3,2]=u; m[:3,3]=q-u*.02; Mb.append(m)
    bl.A.mats(b,Mb); tip=np.array([(m@np.array([0,0,.42,1]))[:3] for m in Mb]); vt=np.gradient(tip,axis=0)*FPS; vt=fx.spring(np.clip(vt,-7,7),4,.5); sz=[.34+.06*math.sin(i*.9) if i/FPS<H-.08 else lerp(.34,1.,elast(i/FPS,H-.08,H+.10)) for i in range(n)]
    lv=[np.linalg.inv(m)[:3,:3]@v for m,v in zip(Mb,vt)]; fx.flamme_heros('gfl',n,1.02,.20,b,T(0,0,.385),size=sz,vel=lv)
    g_=lambda t: ease(t,H-.04,H+.18); L=bl.light('POINT','feu',10,hx('#ffa040'),shadow_soft_size=.25); bl.A.mats(L,[T(*(p+[0,-.25,.35])) for p in tip]); fx.lumiere(L,[lerp(9,70,g_(t))*(1+.12*fx.noise1(t*13,1)) for t in P.t])
    for k,(e,cl,q,s) in enumerate(((150,'#ff7a22',(-2.4,3.6,2.2),.6),(150,'#ff8a2a',(2.8,4.2,3.2),.6),(70,'#ffb35a',(.9,-1.4,.5),.5))): l=bl.light('POINT','fx%d'%k,e,hx(cl),T(*q),shadow_soft_size=s); fx.lumiere(l,[e*ease(t,H,H+.22)*(1+.15*fx.noise1(t*11,k+5)) for t in P.t])
    # caméra : en bas, tourne de la droite vers la gauche en reculant
    vf=P.pts(Ws,'head',(0,-.1,.2),3.)
    def cam(t):
        u=eout(t,H-.10,H+1.0); a=math.radians(lerp(34,-26,ease(t,.15,dur+.6))); r=lerp(lerp(2.35,2.0,ease(t,0,H-.1)),3.75,u); F=vf(t); p=np.array([math.sin(a)*r,1.2-math.cos(a)*r,lerp(.62,.42,u)]); q=lerp(F+np.array([0,0,-.12]),np.array([-.08,1.7,2.05]),u); return dict(p=p,t=q,fov=lerp(44,60,u),roll=lerp(-9,6,ease(t,.1,1.4)),fs=2.6,foc=np.linalg.norm(F-p)-.2)
    P.camera(cam,shake=lambda t: sh(t,H,3.2,.6)+.25*ease(t,H,H+.1)*np.array([fx.noise1(t*24,1),fx.noise1(t*22,2),fx.noise1(t*20,3)]),hand=.4)
    moon=np.array([-50,150,82.]); G1=[]; G0=[]
    for i,t in enumerate(P.t):                                    # avant le coup : la tornade bleue du Souffleur le frôle
        if t>H+.10: G0.append(None); continue
        cp=P.camM[i][:3,3]; mk=fx.degage(cp,(0,1.2,1.25),.75,1.5); w=2*math.pi*1.9*t; k=1-ease(t,H-.03,H+.10); ax=[(0,1.0,-.2),(.1,1.5,1.2),(.2,2.6,2.8),(1.2,5,5.5)]; G0.append(join([fx.vortex(ax,[1.7,1.75,2.1,3.],2.6,7,.42,'soufR',120,w,lambda u,k=k: float(ss(0,.12,u)*(1-ss(.8,1,u))*k),seed=5,mask=mk),fx.vortex(ax,[2.6,2.5,2.9,4.],2.2,6,.6,'soufD',120,w*.8+1,lambda u,k=k: float(ss(0,.12,u)*(1-ss(.8,1,u))*k),seed=6,mask=mk)]))
    fx.par_image('souf',G0)
    for k,(e,q) in enumerate(((95,(-1.9,-.6,2.3)),(120,(2.1,2.9,2.0)),(26,(.7,-1.6,.6)))): l=bl.light('POINT','fr%d'%k,e,hx('#7fa8ff'),T(*q),shadow_soft_size=.5); fx.lumiere(l,[e*(1-ease(t,H-.02,H+.12)) for t in P.t])
    for i,t in enumerate(P.t):
        if t<H-.05: G1.append(None); continue
        k=t-H+.05; cp=P.camM[i][:3,3]; mk=fx.degage(cp,(0,1.2,1.25)); mk2=fx.degage(cp,tip[i]+[0,0,.35],.34,.85); 
        def mask(p,mk=mk,mk2=mk2,cp=cp): d=(p-cp)/np.linalg.norm(p-cp,axis=1,keepdims=True); m=(moon-cp)/np.linalg.norm(moon-cp); return mk(p)*mk2(p)*ss(.10,.24,np.linalg.norm(d-m,axis=1))
        g=eout(k,0,.75,2)*1.15; r=.25+.75*back(k,0,.40,1.2); sw=.5*math.sin(t*3.1); ax=[(0,1.2,-.1),(.1,1.6,1.2),(-.1+sw*.3,2.4,3.0),(.5+sw,4.5,5.8),(-2.5+sw*1.6,10,9.5),(-12+sw*2,30,20)]; al=lambda u,g=g: float(ss(0,.10,u)*(1-ss(g-.16,g,u))); w=2*math.pi*1.55*k
        G1.append(join([fx.vortex(ax,[1.9*r,1.9*r,2.2*r,2.8*r,3.8*r,5.*r],4.2,6,.46,'feuR',170,-w,al,seed=1,mask=mask),fx.vortex(ax,[2.5*r,2.4*r,2.8*r,3.5*r,4.6*r,6.5*r],3.2,6,.70,'feuR2',170,.4-w*.8,al,seed=2,mask=mask)]+([fx.onde(.3+9*eout(k,0,.55,2),.02,.8*(1-k/.6),'feuR2',(0,1.2,0),a=(1-k/.6)**.7)] if k<.58 else [])))
    fx.par_image('vort',G1); fx.mat_time(('feuR','feuR2','soufR','soufD'),n)
    fx.braises(420,lambda r,t: (r.uniform(-2.6,2.6),r.uniform(-.6,4),r.uniform(0,3.6)),lambda r,q,t: (-q[1]*1.8+1.5,q[0]*1.8,r.uniform(.8,4.4)),n,seed=3,size=(.004,.013),t0=H+.02)
    P.gf=lambda t: dict(bl=.055,th=1.6,sat=1.22,flash=((1.,.86,.62),.55*max(0,1-abs(t-H-.02)/.07))); return P
if __name__=='__main__':
    P=build(); m=sys.argv[1]
    if m=='essai': a,b=int(sys.argv[2]),int(sys.argv[3]); P.rendu('essai',range(a,min(b,P.n),int(sys.argv[4]) if len(sys.argv)>4 else 1))
    else: P.rendu('final',[int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else None)
