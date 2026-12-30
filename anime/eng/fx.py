"""Mouvements secondaires : ressorts, écharpe, bougie qui suit, flammes, souffle, braises, fumée."""
from shp import *
import bl,mats
FPS=30.
def spring(x,f=3.,z=.5,r=0.,x0=None,dt=1/FPS):
    """suit x (n,k) avec retard et rebond (f en Hz, z amortissement)"""
    x=np.asarray(x,float); s=x.ndim==1; x=x[:,None] if s else x; w=2*math.pi*f; k1=z/(math.pi*f); k2=1/(w*w); k3=r*z/w; y=(x[0] if x0 is None else np.asarray(x0,float)).copy(); v=(x[1]-x[0])/dt if len(x)>1 else x[0]*0; o=[y.copy()]; m=6; h=dt/m
    for i in range(1,len(x)):
        for q in range(m):
            t=(q+1)/m; X=x[i-1]+(x[i]-x[i-1])*t; xd=(x[i]-x[i-1])/dt; y=y+h*v; v=v+h*(X+k3*xd-y-k1*v)/k2
        o.append(y.copy())
    o=np.array(o); return o[:,0] if s else o
def noise1(t,seed=0): return (math.sin(t*1.7+seed*12.9)+math.sin(t*2.9+seed*7.3)*.6+math.sin(t*4.7+seed*3.1)*.3)/1.9
def follow_candle(c,Ws,f0=1,gap=None,flick=1.,f=3.4,z=.42,up=.0,only=None,seed=0,size=1.,M=None):
    """la bougie flotte au-dessus de la tête, en retard sur elle ; renvoie les matrices"""
    gap=c.ex['gap'] if gap is None else gap; top=c.ex['top']-(c.off['torso'][2]+c.off['head'][2]); n=len(Ws); H=np.array([w['head'] for w in Ws]); P=np.array([(h@np.array([0,.01,top,1]))[:3] for h in H]); U=np.array([h[:3,2]/np.linalg.norm(h[:3,2]) for h in H]); sc=np.array([np.linalg.norm(h[:3,0]) for h in H]); tg=P+(U*.5+np.array([0,0,.5]))*(gap*sc)[:,None]; tg[:,2]+=np.array([.012*math.sin(i/FPS*2.6+seed) for i in range(n)]); Y=spring(tg,f,z); 
    vel=np.gradient(Y,axis=0)*FPS if n>1 else Y*0; acc=spring(np.clip(vel,-6,6),2.4,.4)
    Ms=[]
    for i in range(n):
        h=H[i]; yaw=math.degrees(math.atan2(h[1,0],h[0,0])); ax=np.array([-acc[i][1],acc[i][0],0]); an=min(38,np.linalg.norm(ax)*9); m=T(*Y[i])@(RA(ax/max(1e-6,np.linalg.norm(ax)),-an*.55) if an>.05 else np.eye(4))@RZ(yaw)@S(sc[i]*size); Ms.append(m)
    if M is not None: Ms=[M(i,m) for i,m in enumerate(Ms)]
    bl.A.mats(c.ex['boug'],Ms,f0) if n>1 else setattr(c.ex['boug'],'matrix_local',bl.MX(Ms[0]))
    if 'flam' in c.ex: flicker(c.ex['flam'],n,T(0,0,c.ex['ch']+.012),f0,seed,flick,acc)
    return Ms
def flicker(o,n,base,f0=1,seed=0,amp=1.,vel=None,size=1.):
    Ms=[]
    for i in range(n):
        t=i/FPS*9+seed*5.1; s=1+.13*noise1(t,seed); w=1-.07*noise1(t*1.3,seed+3); sz=size[i] if hasattr(size,'__len__') else size; m=base@S(max(1e-4,sz*w),max(1e-4,sz*w),max(1e-4,sz*s*amp)); lx=7*noise1(t*.6,seed+1); ly=7*noise1(t*.55,seed+2)
        if vel is not None: lx+=float(np.clip(vel[i][1]*10,-55,55)); ly+=float(np.clip(-vel[i][0]*10,-55,55))
        Ms.append(base@RX(lx)@RY(ly)@np.linalg.inv(base)@m)
    bl.A.mats(o,Ms,f0) if n>1 else setattr(o,'matrix_local',bl.MX(Ms[0]))
def ribbon2(P,sd,W,th=.012,mats_=('scarf',),rows=None,nw=5,puff=.6):
    """bande : points P, directions latérales sd ; rows(i) -> indice de matière"""
    P=np.asarray(P,float); n=len(P); W=np.broadcast_to(np.asarray(W,float),(n,)); tg=np.gradient(P,axis=0); tg/=np.maximum(1e-9,np.linalg.norm(tg,axis=1,keepdims=True)); sd=np.broadcast_to(np.asarray(sd,float),(n,3)); sd=sd-tg*(sd*tg).sum(1,keepdims=True); sd=sd/np.maximum(1e-9,np.linalg.norm(sd,axis=1,keepdims=True)); no=np.cross(sd,tg); u=np.linspace(-1,1,nw); prof=[(x,1) for x in u]+[(x,-1) for x in u[::-1]]; k=len(prof); ln=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))])
    V=np.stack([P+sd*(x*W/2)[:,None]+no*(s*th/2*(1-puff*x*x)) for x,s in prof],1); UV=np.stack([np.stack([x*W/2*s,ln],1) for x,s in prof],1); i=np.arange(n*k).reshape(n,k); j=np.roll(i,-1,1); a0,a1,a2,a3=i[:-1].ravel(),j[:-1].ravel(),j[1:].ravel(),i[1:].ravel(); t=np.concatenate([np.stack([a0,a1,a2],1),np.stack([a0,a2,a3],1)]); rr=np.repeat(np.arange(n-1),k); s=np.array([rows(q) if rows else 0 for q in range(n-1)])[rr]; s=np.concatenate([s,s]); caps=[]
    for r in (0,n-1):
        for q in range(1,k-1): caps.append((i[r,0],i[r,q+1],i[r,q]) if r==0 else (i[r,0],i[r,q],i[r,q+1]))
    return Mesh(V.reshape(-1,3),np.zeros((n*k,3)),UV.reshape(-1,2),np.concatenate([t,np.array(caps)]),sl=np.concatenate([s,np.zeros(len(caps),int)+(rows(n-2) if rows else 0)]),mats=list(mats_)).smooth()
def rope(anch,dirs,L=.95,N=14,wind=lambda t,p: np.zeros(3),grav=6.5,damp=.965,body=None,floor=.03,pre=20,seed=0,stiff=.10,it=14):
    """corde de Verlet accrochée à anch(i), départ dans la direction dirs(i) ; body(i) -> liste de (a,b,rayon) à éviter"""
    n=len(anch); s=L/(N-1); X=np.array([anch[0]+dirs[0]*s*k for k in range(N)],float); Xo=X.copy(); out=[]; sub=4; h=1/FPS/sub
    for i in range(-pre,n):
        a0=anch[max(0,i-1)]; a1=anch[max(0,i)]; d=dirs[max(0,i)]
        for q in range(sub):
            t=(i+(q+1)/sub)/FPS; V=(X-Xo)*damp**(1/sub*1.); Xo=X.copy(); w=np.array([wind(t,X[k]) for k in range(N)]); X=X+V+(np.array([0,0,-grav])+w)*h*h; A=a0+(a1-a0)*((q+1)/sub)
            for _ in range(it):
                X[0]=A; X[1]=X[1]+(A+d*s-X[1])*.5
                dl=X[1:]-X[:-1]; l=np.linalg.norm(dl,axis=1,keepdims=True); c=dl*(1-s/np.maximum(l,1e-6))*.5; X[1:]-=c; X[:-1]+=c
                b=(X[:-2]+X[2:])/2-X[1:-1]; X[1:-1]+=b*stiff
            if body is not None:
                for (p0,p1,r) in body(max(0,i)): ab=p1-p0; u=np.clip(((X-p0)@ab)/max(1e-9,ab@ab),0,1); c=p0+u[:,None]*ab; dv=X-c; l=np.linalg.norm(dv,axis=1); k=l<r; X[k]=c[k]+dv[k]/np.maximum(l[k],1e-6)[:,None]*r
            X[:,2]=np.maximum(X[:,2],floor)
        if i>=0: out.append(X.copy())
    return np.array(out)
def scarf_tails(c,Ws,wind,f0=1,L=(1.35,1.10),W=.150,seed=0,grav=5.0,spread=.10,wave=.10,wf=2.1,wk=1.25,visage=True):
    """les deux pans de l'écharpe de Plume"""
    n=len(Ws); os_=[]
    for q,(an,k) in enumerate(c.ex['tails']):
        A=np.array([(w['torso']@np.array([*an,1]))[:3] for w in Ws]); D=np.array([w['torso'][:3,:3]@np.array([.15*(1-2*q),1.,-.35]) for w in Ws]); D/=np.linalg.norm(D,axis=1,keepdims=True); X_=np.array([w['torso'][:3,0]/np.linalg.norm(w['torso'][:3,0]) for w in Ws])
        def body(i,Ws=Ws): m=Ws[i]['torso']; mh=Ws[i]['head']; p=lambda x,y,z: (m@np.array([x,y,z,1]))[:3]; h=lambda x,y,z: (mh@np.array([x,y,z,1]))[:3]; return [(p(-.12,0,.05),p(-.12,0,.50),.225),(p(.12,0,.05),p(.12,0,.50),.225),(p(0,0,-.30),p(0,0,.0),.24)]+([(h(0,-.34,.30),h(0,-1.7,.30),.38)] if visage else [])   # dernière capsule : l'écharpe ne passe jamais devant le visage
        wd=lambda t,p,q=q: wind(t+q*.37,p)+np.array([spread*(1-2*q)*8,0,0])*0
        R=rope(A,D,L[q%len(L)],15,wd,grav,body=body,seed=seed+q); Ms=[]
        for i in range(n):
            P=smoothpts(R[i],42); m=len(P); uu=np.linspace(0,1,m); tg=np.gradient(P,axis=0); tg/=np.linalg.norm(tg,axis=1,keepdims=True); nn=np.cross(X_[i],tg); nn/=np.maximum(1e-6,np.linalg.norm(nn,axis=1,keepdims=True)); ph=2*math.pi*(wk*uu*L[q%len(L)]-wf*i/FPS)+seed+q*1.9; P=P+nn*(wave*uu**1.15*np.sin(ph))[:,None]+X_[i]*(wave*.45*uu*np.sin(ph*.7+1.3))[:,None]; tw=np.array([.35*noise1(i/FPS*2.2+u*3.,seed+q) *u for u in np.linspace(0,1,m)]); tg=np.gradient(P,axis=0); tg/=np.linalg.norm(tg,axis=1,keepdims=True); s0=X_[i]; sd=[]
            for j in range(m): s0=s0-tg[j]*(s0@tg[j]); s0/=max(1e-6,np.linalg.norm(s0)); up=np.cross(s0,tg[j]); sd.append(s0*math.cos(tw[j])+up*math.sin(tw[j]))
            sd=np.array(sd); u=np.linspace(0,1,m); wd_=W*(.80+.25*ss_(0,.25,u)); g=[ribbon2(P,sd,wd_,.026,('scarf','scarfr'),lambda r: 1 if (m-9<=r<m-6 or m-4<=r<m-2) else 0,7,.45)]
            for f in range(6): b=P[-1]+sd[-1]*wd_[-1]*(-.42+.168*f); e=tg[-1]*.085+sd[-1]*.012*math.sin(f*2.1+i*.2); g.append(tube([b-tg[-1]*.01,b+e*.5,b+e+np.array([0,0,-.006])],[.011,.010,.013],6,'scarf' if f%2 else 'scarfr',caps=False))
            Ms.append(join(g))
        o=bl.obj('%s_pan%d'%(c.name,q),bl.mesh('%s_pan%d_%d'%(c.name,q,f0),Ms[0])); os_.append(o)
        if n>1: bl.morph(o,[x.v for x in Ms],f0)
    return os_
def ss_(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def springy(c,joints,Ws,f0=1,amp=1.,f=4.5,z=.22,axis_off=.25):
    """petites pièces souples (plume, basques) : angles à partir de l'accélération du parent. À ajouter aux poses avant bake : renvoie [ {joint: matrice} ]"""
    n=len(Ws); out=[dict() for _ in range(n)]
    for j in joints:
        pa=c.J[j]; P=np.array([(w[pa]@np.append(c.off[j]+np.array([0,0,axis_off]),1))[:3] for w in Ws]); Y=spring(P,f,z); d=Y-P
        for i in range(n):
            R=Ws[i][pa][:3,:3]; R=R/np.linalg.norm(R,axis=0); l=R.T@d[i]; out[i][j]=RX(float(np.clip(-l[1]*amp*220,-45,45)))@RY(float(np.clip(l[0]*amp*220,-45,45)))
    return out
# ------------------------------------------------------------------ souffle et feu : rubans à bruit défilant
def ruban_mat(name,cols=('#5a0a05','#ff4a0c','#ffb12c','#fff2c4'),k=(.22,.85,2.6),scroll=5.,thr=.545,scale=(2.2,.55),soft=.16,op=1.,hz=False):
    """bande lumineuse trouée par du bruit ; uv.x en travers (-1..1), uv.y le long (m) ; Col.r = opacité, Col.g = chaleur"""
    import bpy
    m=bpy.data.materials.new(name); nt=mats.NT(m); nt.N.remove(nt.N['Principled BSDF']); s=nt.n('SeparateXYZ'); nt.l(nt.n('UVMap',uv_map='UVMap').outputs[0],s.inputs[0]); tv=nt.N.new('ShaderNodeValue'); tv.name='t'; tv.outputs[0].default_value=0.; at=nt.n('Attribute',attribute_name='Col'); ac=nt.n('SeparateColor'); nt.l(at.outputs[0],ac.inputs[0])
    y=nt.math('SUBTRACT',s.outputs[1],nt.math('MULTIPLY',tv.outputs[0],scroll)); cb=nt.n('CombineXYZ'); nt.l(nt.math('MULTIPLY',s.outputs[0],scale[0]),cb.inputs[0]); nt.l(nt.math('MULTIPLY',y,scale[1]),cb.inputs[1]); nt.l(nt.math('MULTIPLY',tv.outputs[0],1.3),cb.inputs[2])
    no=nt.n('TexNoise'); no.inputs['Scale'].default_value=1.; no.inputs['Detail'].default_value=3.; no.inputs['Distortion'].default_value=.7; nt.l(cb.outputs[0],no.inputs['Vector']); e=nt.math('SUBTRACT',1.,nt.math('POWER',nt.math('ABSOLUTE',s.outputs[0]),2.4)); h=nt.math('MULTIPLY',nt.math('MULTIPLY',no.outputs[0],e),nt.math('ADD',.35,nt.math('MULTIPLY',ac.outputs[0],.9))); a=nt.math('MULTIPLY',nt.math('MULTIPLY',nt.math('DIVIDE',nt.math('SUBTRACT',h,thr*.72),soft,cl=True),ac.outputs[0],cl=True),op); a=nt.math('DIVIDE',nt.math('SUBTRACT',a,.07,cl=True),.93)    # rien sous 7 % : sinon des grains noirs devant la lune
    q=nt.math('MULTIPLY',nt.math('DIVIDE',nt.math('SUBTRACT',h,thr*.72),.34,cl=True),ac.outputs[1]); c=nt.ramp(q,[(0.,mats.hx(cols[0])),(.22,mats.hx(cols[1])),(.58,mats.hx(cols[2])),(1.,mats.hx(cols[3]))]); st=nt.ramp(q,[(0.,k[0]/20),(.45,k[1]/20),(1.,k[2]/20)]); em=nt.n('Emission'); nt.l(c,em.inputs[0]); nt.l(nt.math('MULTIPLY',st,20.),em.inputs[1]); tr=nt.n('BsdfTransparent'); mx=nt.n('MixShader'); nt.l(a,mx.inputs[0]); nt.l(tr.outputs[0],mx.inputs[1]); nt.l(em.outputs[0],mx.inputs[2]); mats.finish(nt,mx.outputs[0],hz); m.cycles.emission_sampling='NONE'; return m
mats.M('feuR',ruban_mat); mats.M('feuR2',ruban_mat,scroll=7.,thr=.60,scale=(1.6,.9),k=(.2,.75,2.2)); mats.M('soufR',ruban_mat,cols=('#2446a8','#4f86e8','#9cc6ff','#eaf4ff'),k=(.16,.48,1.05),scroll=6.,thr=.44,op=.85); mats.M('soufD',ruban_mat,cols=('#1b3382','#3d6cd0','#86b0f6','#dcebff'),k=(.12,.36,.85),scroll=5.,thr=.44,op=.8)
def mat_time(names,n,f0=1,t0=0.):
    for nm in names:
        if nm in mats._made: bl.A.curve(mats._made[nm].node_tree,'nodes["t"].outputs[0].default_value',[t0+i/FPS for i in range(n)],f0,typ='NODETREE')
def bande(P,sd,W,mat,al=None,heat=1.,nw=5):
    """ruban sans épaisseur pour ruban_mat ; al : opacité le long (n,) ; W largeur"""
    P=np.asarray(P,float); n=len(P); W=np.broadcast_to(np.asarray(W,float),(n,)); sd=np.broadcast_to(np.asarray(sd,float),(n,3)); u=np.linspace(-1,1,nw); ln=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]); V=P[:,None]+sd[:,None]*(u[None,:,None]*W[:,None,None]/2); UV=np.stack([np.repeat(u[None],n,0),np.repeat(ln[:,None],nw,1)],-1); al=np.ones(n) if al is None else np.clip(np.nan_to_num(np.real(np.asarray(al))).astype(float),0,None); heat=np.broadcast_to(np.asarray(heat,float),(n,)); C=np.stack([np.repeat(al[:,None],nw,1),np.repeat(heat[:,None],nw,1),np.ones((n,nw))],-1); i=np.arange(n*nw).reshape(n,nw); a0,a1,a2,a3=i[:-1,:-1].ravel(),i[1:,:-1].ravel(),i[1:,1:].ravel(),i[:-1,1:].ravel()
    return Mesh(V.reshape(-1,3),np.tile([0,-1.,0],(n*nw,1)),UV.reshape(-1,2),np.concatenate([np.stack([a0,a1,a2],1),np.stack([a0,a2,a3],1)]),mat,c=C.reshape(-1,3))
def filet(P,pos,t0,dur=.55,vie=1.15,v=.62,W=.034,seed=0,op=.95,nb=2,ond=.10,nom=None):
    """filet de fumée d'une mèche qui vient de s'éteindre : volutes pâles et molles (tubes de brume, doux sur les bords, visibles de partout) qui montent en ondulant, s'élargissent et se défont ; pos : point ou fonction du temps"""
    from vent import brume_mat
    if 'filetB' not in mats.DEF: mats.M('filetB',brume_mat,cols=('#565a70','#8b91aa','#bcc2d6','#eceef6'),k=(.10,.24,.50),scroll=.55,sx=1.5,sy=3.4 if W<.3 else .10,thr=.30,soft=.36,op=.86,bord=1.7)
    from scipy.ndimage import gaussian_filter1d as gf1
    r=np.random.default_rng(seed+77); f=pos if callable(pos) else (lambda t: pos); FT=np.arange(P.n+1)/30.; FF=np.array([np.asarray(f(min(x,P.t[-1])),float) for x in FT]); src=lambda x: np.stack([np.interp(x,FT,FF[:,q]) for q in range(3)],1); G=[]; ph=r.uniform(0,6.28,(nb,4)); m,nv=60,20; th=np.linspace(0,2*np.pi,nv); j=np.arange(m*nv).reshape(m,nv); a_,b_,c_,d_=j[:-1,:-1].ravel(),j[1:,:-1].ravel(),j[1:,1:].ravel(),j[:-1,1:].ravel(); T_=np.concatenate([np.stack([a_,b_,c_],1),np.stack([a_,c_,d_],1)])
    for t in P.t:
        a0=max(0.,t-(t0+dur)); a1=min(vie,t-t0)
        if a1<=.02 or a0>=vie: G.append(None); continue
        ag=np.linspace(a0,a1,m); B=src(np.maximum(0.,t-ag)); B=B+(gf1(B,3.5,axis=0,mode='nearest')-B)*np.clip((ag-a0)/.07+(a0>0),0,1)[:,None]; g=[]; u=ag/vie
        for q in range(nb):
            p1,p2,p3,p4=ph[q]; am=.12*W+ond*u**1.35; b=t-ag; X=B+np.stack([am*np.sin(b*7.5+p1)+am*.30*np.sin(b*15+p2),am*np.cos(b*6.4+p3)+am*.26*np.sin(b*13+p4),v*ag*(1-.22*u)],1); R=W*(.20+1.05*u**.8)*(1+.22*np.sin(b*11+p4))*np.clip((a1-ag)/.10,.15,1.)
            al=op*(1-u)**1.05*np.clip((ag-a0)/.10+(a0<=0),0,1)*np.clip((a1-ag)/.10,0,1); al=al*np.clip(1.9*v/np.maximum(np.linalg.norm(np.gradient(X,axis=0),axis=1)/max(1e-6,ag[1]-ag[0]),1e-6),0,1)**.8; _,e1,e2=repere(X); n_=e1[:,None]*np.cos(th)[None,:,None]+e2[:,None]*np.sin(th)[None,:,None]; ln=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(X,axis=0),axis=1))])
            g.append(Mesh((X[:,None]+n_*R[:,None,None]).reshape(-1,3),n_.reshape(-1,3).copy(),np.stack([np.tile(np.cos(th)[None],(m,1)),np.repeat(ln[:,None]+q*3.1+seed*1.7,nv,1)],-1).reshape(-1,2),T_,'filetB',c=np.stack([np.repeat(al[:,None],nv,1),np.repeat((1-.45*u)[:,None],nv,1),np.repeat((np.sin(th)*.5+.5)[None],m,0)],-1).reshape(-1,3)))
        G.append(join(g))
    par_image(nom or 'filet%d_%d'%(seed,int(t0*1000)),G); mat_time(('filetB',),P.n)
def repere(P):
    """repère glissant le long d'une courbe : tangente, e1, e2"""
    tg=np.gradient(P,axis=0); tg/=np.maximum(1e-9,np.linalg.norm(tg,axis=1,keepdims=True)); e=np.cross([0,0,1.],tg[0]); e=e if np.linalg.norm(e)>.05 else np.array([1.,0,0]); E1=[];E2=[]
    for t in tg: e=e-t*(e@t); e/=np.linalg.norm(e); E1.append(e); E2.append(np.cross(t,e))
    return tg,np.array(E1),np.array(E2)
def vortex(axis,R,turns=3.,nr=8,W=.5,mat='feuR',n=140,ph=0.,al=None,heat=1.,jit=.18,seed=0,span=1.,mask=None):
    """rubans en spirale autour d'une courbe (m,3) ; R rayon le long (fonction de u ou liste)"""
    A=smoothpts(axis,n); m=len(A); u=np.linspace(0,1,m); tg,e1,e2=repere(A); r=np.array([R(x) for x in u]) if callable(R) else np.interp(u,np.linspace(0,1,len(R)),R); q=np.random.default_rng(seed); g=[]
    for k in range(nr):
        a0=2*math.pi*k/nr+ph+q.uniform(-.3,.3); rr=r*(1+q.uniform(-jit,jit)); tr=turns*q.uniform(.85,1.15); s0=q.uniform(0,1-span) if span<1 else 0; ka=(u>=s0)&(u<=s0+span); th=a0+2*math.pi*tr*u; P=A+e1*(np.cos(th)*rr)[:,None]+e2*(np.sin(th)*rr)[:,None]; w=W*q.uniform(.6,1.4); uu=(u[ka]-s0)/span; a=np.minimum(1,np.minimum(uu*7,(1-uu)*7)) if al is None else np.array([al(x) for x in u[ka]]); a=a*mask(P[ka]) if mask else a; g.append(bande(P[ka],tg[ka],w*np.sqrt(np.clip(uu*4,0.05,1)),mat,a,heat))
        g[-1].uv[:,1]+=q.uniform(0,40)
    return join(g)
def braises(n,pos,vel,frames,f0=1,seed=0,size=(.008,.028),life=(.5,1.4),mat='braise',grav=-.6,swirl=3.,t0=0.,box_=None,drag=.985):
    """escarbilles : petits éclats lumineux animés (forme absolue par image). pos(r,t)->xyz ; vel(r,p,t)->xyz"""
    mats.M('braise','#ffb347',rough=.5,emi='#ff9a2c',emi_k=9.,hz=False) if 'braise' not in mats.DEF else None; r=random.Random(seed); O=np.array([[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1]],float); T_=np.array([[0,2,4],[2,1,4],[1,3,4],[3,0,4],[2,0,5],[1,2,5],[3,1,5],[0,3,5]]); D=1/FPS; X=np.zeros((frames,n,3)); Sz=np.zeros((frames,n))
    for k in range(n):
        L=r.uniform(*life); b=-r.uniform(0,L)+t0; sz=r.uniform(*size); p=None
        for i in range(frames):
            t=i*D
            while t-b>L or p is None:
                if p is not None: b+=L
                else: pass
                p=np.array(pos(r,b),float); v=np.array(vel(r,p,b),float); a=(t-b) if t>b else 0
                for _ in range(int(max(0,a)/D)): v=v*drag+np.array([swirl*r.uniform(-1,1),swirl*r.uniform(-1,1),-grav+swirl*.5*r.uniform(-1,1)])*D; p=p+v*D
                if t-b<=L: break
            v=v*drag+np.array([swirl*r.uniform(-1,1)*2,swirl*r.uniform(-1,1)*2,-grav+swirl*r.uniform(-1,1)])*D; p=p+v*D; X[i,k]=p; u=np.clip((t-b)/L,0,1); Sz[i,k]=sz*min(1,u*8)*(1-u)**.6
    def geo_(i): return (X[i][:,None]+O[None]*np.maximum(Sz[i],1e-5)[:,None,None]*np.array([1,1,1.5])).reshape(-1,3)
    t=(T_[None]+np.arange(n)[:,None,None]*6).reshape(-1,3); m=Mesh(geo_(0),np.tile(O,(n,1)),np.zeros((n*6,2)),t,mat); o=bl.obj('braises%d'%seed,bl.mesh('braises%d_%d'%(seed,f0),m))
    if frames>1: bl.morph(o,[geo_(i) for i in range(frames)],f0)
    return o

def flamme_heros(name,n,h=.9,r=.19,par=None,M=None,f0=1,seed=0,size=None,vel=None,mat='flameH',nz=22,nt=24,speed=1.):
    """grande flamme vivante : silhouette ondulante, langues, cœur clair ; base en z=0"""
    r0=random.Random(seed); ph=[r0.uniform(0,6.28) for _ in range(8)]; th=np.linspace(0,2*math.pi,nt+1); z=np.linspace(0,1,nz)
    def geo_(i,k=1.,hh=1.,o=0.):
        t=i/FPS*speed; b=np.sin(np.pi*z**.60)**.80*(1-.28*z); b[0]=0; b[-1]=0; Zz,Th=np.meshgrid(z,th,indexing='ij'); d=1+Zz**.9*(.26*np.sin(2*Th+ph[0]+Zz*5-t*9)+.20*np.sin(3*Th+ph[1]-Zz*7+t*12)+.14*np.sin(5*Th+ph[2]+Zz*9-t*15)); R=r*k*b[:,None]*d; ax=.20*r*2*Zz**1.6*np.sin(Zz*5.2-t*8.5+ph[3]); ay=.20*r*2*Zz**1.6*np.sin(Zz*4.6-t*7.7+ph[4]); H=h*hh*(1+.10*math.sin(t*11+ph[5])+.05*math.sin(t*23+ph[6])); lick=Zz**3*.16*np.sin(2*Th+t*6+ph[7]); V=np.stack([R*np.cos(Th)+ax,R*np.sin(Th)+ay,Zz*H*(1+lick*(Zz<.999))+o],-1)
        if vel is not None: V[...,0]-=Zz**1.5*vel[i][0]*h*.10; V[...,1]-=Zz**1.5*vel[i][1]*h*.10
        s=1. if size is None else size[i]; return V.reshape(-1,3)*max(1e-4,s)
    i=np.arange(nz*(nt+1)).reshape(nz,nt+1); a0,a1,a2,a3=i[:-1,:-1].ravel(),i[:-1,1:].ravel(),i[1:,1:].ravel(),i[1:,:-1].ravel(); t=np.concatenate([np.stack([a0,a1,a2],1),np.stack([a0,a2,a3],1)]); L=[]
    for q,(k,hh,o,m) in enumerate(((1.,1.,0.,mat),)):
        V0=geo_(0,k,hh,o); me=Mesh(V0,np.zeros_like(V0),np.zeros((len(V0),2)),t,m).smooth(); ob=bl.obj(name+str(q),bl.mesh('%s%d_%d'%(name,q,f0),me),par,M); L.append(ob)
        if n>1: bl.morph(ob,[geo_(j,k,hh,o) for j in range(n)],f0)
    return L
def par_image(name,geos,f0=1,par=None,M=None):
    """un maillage différent par image (rubans dont l'opacité change) : chacun n'est visible qu'à son image"""
    n=len(geos); L=[]
    for i,g in enumerate(geos):
        if g is None or not len(g.v): continue
        o=bl.obj('%s_%d'%(name,i),bl.mesh('%s_%d_%d'%(name,f0,i),g),par,M); v=np.zeros(n); v[i]=1; bl.A.hide(o,v,f0); L.append(o)
    return L
def degage(cam,tgt,r0=.62,r1=1.25,near=.9,marge=.35):
    """masque d'opacité : garde libre l'axe caméra -> sujet"""
    cam=np.asarray(cam,float); tgt=np.asarray(tgt,float); d=tgt-cam; L=np.linalg.norm(d); d=d/L
    def f(P):
        q=(P-cam)@d; o=np.linalg.norm(P-cam-q[:,None]*d,axis=1); k=np.where(q<L+marge,ss_(r0,r1,o/np.maximum(q/L,.25)),1.); return k*ss_(near,near+1.1,np.linalg.norm(P-cam,axis=1))
    return f
def onde(r,z=.05,h=.5,mat='feuR',c=(0,0,0),n=90,a=1.,seed=0,pench=.35):
    """anneau de feu ou de souffle qui s'étend au sol"""
    th=np.linspace(0,2*math.pi,n); q=np.random.default_rng(seed); w=1+.12*np.sin(th*5+q.uniform(0,6))+.07*np.sin(th*11+q.uniform(0,6)); P=np.stack([c[0]+r*w*np.cos(th),c[1]+r*w*np.sin(th),np.full(n,c[2]+z+h*.5)],1); sd=np.stack([np.cos(th)*pench,np.sin(th)*pench,np.ones(n)],1); sd/=np.linalg.norm(sd,axis=1,keepdims=True); g=bande(P,sd,h,mat,np.full(n,a)); g.uv[:,1]*=1.; return g
def clair(P,c,Ws,e=18.,col='#ffcba4',d=1.25,dx=-.30,dz=.26,taille=.30,joint='head',haut=.28,nom='clair'):
    """lumière de visage : une lampe douce entre la caméra et la tête ; elle n'éclaire que ce personnage et seul son propre corps lui fait de l'ombre (à appeler après P.camk)"""
    rc=bl.bpy.data.collections.new(nom); vus={}
    for o in c.ob.values():
        for w in [o]+list(o.children_recursive): vus[w.name]=w
    [rc.objects.link(w) for w in vus.values()]; l=bl.light('POINT',nom,1.,mats.hx(col),shadow_soft_size=taille); l.light_linking.receiver_collection=rc; l.light_linking.blocker_collection=rc; M=[]
    for i,w in enumerate(Ws): h=(np.asarray(w[joint])@np.array([0,0,haut,1.]))[:3]; m=np.asarray(P.camM[i]); v=m[:3,3]-h; r=np.linalg.norm(v)+1e-6; M.append(T(*(h+v/r*min(d,.7*r)+m[:3,0]*dx+m[:3,1]*dz)))
    bl.A.mats(l,M); lumiere(l,[e(t) if callable(e) else e for t in P.t]); return l
def lumiere(l,vals,f0=1): bl.A.curve(l.data,'energy',vals,f0,typ='LIGHT'); l.data.energy=float(vals[0])
