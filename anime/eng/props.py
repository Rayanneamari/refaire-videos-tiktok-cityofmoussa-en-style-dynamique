"""Accessoires et effets de l'épisode : crêpes, éclairs, fumée, vapeur, café, prison, pigeon, lettre, chaîne..."""
from decor import *
import cast,ville,tex
F32=np.float32
FPS=30
def crepe_mats():
    if 'crepe' not in mats.TXA: Tx('crepe',ville.KT.crepe_tex(512))
    M('crepe','#ffffff',rough=.6,coat=.12,tex='crepe',uvs=1.)
def crepe_geo(r=.31,nr=12,na=96):
    """crêpe fine, maillage régulier (pour onduler)"""
    q=np.linspace(0,1,nr)[1:]; a=np.linspace(0,2*math.pi,na,endpoint=False); V=[[0,0,0]]+[[r*k*(1+.022*math.sin(5*t+1)+.012*math.sin(11*t)+.006*math.sin(23*t+2))*math.cos(t),r*k*(1+.022*math.sin(5*t+1)+.012*math.sin(11*t)+.006*math.sin(23*t+2))*math.sin(t),0] for k in q for t in a]; V=np.array(V); n=len(V); th=.010; t=[]
    for j in range(na): t.append((0,1+j,1+(j+1)%na))
    for i in range(nr-2):
        for j in range(na): a0=1+i*na+j; b0=1+i*na+(j+1)%na; t+=[(a0,a0+na,b0+na),(a0,b0+na,b0)]
    t=np.array(t); VV=np.concatenate([V+[0,0,th/2],V-[0,0,th/2]]); uv=np.concatenate([V[:,:2]/(2*r)+.5]*2); e=1+(nr-2)*na; rim=[]
    for j in range(na): a0=e+j; b0=e+(j+1)%na; rim+=[(a0,a0+n,b0+n),(a0,b0+n,b0)]
    return Mesh(VV,np.zeros_like(VV),uv,np.concatenate([t,t[:,::-1]+n,np.array(rim)]),'crepe').smooth()
def crepe_onde(V,b=(0,0),w=0.,ph=0.,r=.31):
    """courbure b (selon x, y) et ondulation w du bord"""
    x,y=V[:,0]/r,V[:,1]/r; q=np.hypot(x,y); a=np.arctan2(y,x); o=V.copy(); o[:,2]+=r*(b[0]*x*x+b[1]*y*y)+r*w*q**2.2*np.sin(3*a+ph); k=1-.5*(b[0]*x)**2*.6; o[:,0]*=k; o[:,1]*=1-.5*(b[1]*y)**2*.6; return o
def eclair(a,b,seed=0,amp=.16,n=5,r=.02,br=4,mat='eclair'):
    """foudre : ligne brisée et ramifications"""
    if 'eclair' not in mats.DEF: M('eclair','#dfeaff',rough=1.,emi='#a9c8ff',emi_k=12.,hz=False); M('eclair2','#dfeaff',rough=1.,emi='#6f9cff',emi_k=5.,hz=False)
    rd=np.random.default_rng(seed); a,b=np.asarray(a,float),np.asarray(b,float)
    def bolt(a,b,amp,n):
        P=[a,b]; L=np.linalg.norm(b-a)
        for _ in range(n):
            Q=[P[0]]
            for p,q in zip(P[:-1],P[1:]): Q+=[(p+q)/2+rd.normal(0,1,3)*amp*np.linalg.norm(q-p),q]
            P=Q
        return np.array(P)
    P=bolt(a,b,amp,n); m=len(P); g=[tube(P,list(np.linspace(r*1.2,r*.7,m)),5,mat,caps=False)]
    for k in range(br): i=int(rd.uniform(.12,.85)*m); d=(b-a)*rd.uniform(.15,.35)+rd.normal(0,1,3)*np.linalg.norm(b-a)*.16; Q=bolt(P[i],P[i]+d,amp*1.1,n-1); g.append(tube(Q,list(np.linspace(r*.55,r*.12,len(Q))),4,'eclair2',caps=False))
    return join(g)
def fumee_mat(name,teinte='#6a5f5c',a=.85,p=1.5,emi=.0,hz=True):
    """bouffée douce : opaque au centre, fondue au bord, trouée par du bruit"""
    m=bpy.data.materials.new(name); nt=mats.NT(m); b=nt.N['Principled BSDF']; b.inputs['Roughness'].default_value=1.; b.inputs['Specular IOR Level'].default_value=0.; b.inputs['Base Color'].default_value=(*hx(teinte)[:3],1); 
    if emi: b.inputs['Emission Color'].default_value=(*hx(teinte)[:3],1); b.inputs['Emission Strength'].default_value=emi
    lw=nt.n('LayerWeight'); lw.inputs[0].default_value=.5; no=nt.n('TexNoise'); no.inputs['Scale'].default_value=2.4; no.inputs['Detail'].default_value=3.; tc=nt.n('TexCoord'); nt.l(tc.outputs['Object'],no.inputs['Vector']); q=nt.math('POWER',nt.math('SUBTRACT',1.,lw.outputs['Facing'],cl=True),p); at=nt.n('Attribute',attribute_type='OBJECT',attribute_name='op'); q=nt.math('MULTIPLY',nt.math('MULTIPLY',q,nt.math('ADD',.35,nt.math('MULTIPLY',no.outputs[0],1.3)),cl=True),nt.math('MULTIPLY',at.outputs['Fac'],a),cl=True)
    tr=nt.n('BsdfTransparent'); mx=nt.n('MixShader'); nt.l(q,mx.inputs[0]); nt.l(tr.outputs[0],mx.inputs[1]); nt.l(b.outputs[0],mx.inputs[2]); mats.finish(nt,mx.outputs[0],hz); m.cycles.emission_sampling='NONE'; return m
M('fumee',fumee_mat); M('fumeeg',fumee_mat,teinte='#8d8380',a=1.,p=1.1); M('fumeeb',fumee_mat,teinte='#efe9e4',a=.55); M('poussiere',fumee_mat,teinte='#d9b98c',a=.60); M('brume',fumee_mat,teinte='#8fa6e0',a=.35,p=2.2)
def bouffee_m(seed=0):
    r=random.Random(seed); return deform(sphere(1.,28,'x',rings=18),lambda v: v*(1+.16*np.sin(v[:,:1]*3.1+seed)*np.cos(v[:,1:2]*2.7+seed*2)+.10*np.sin(v[:,2:3]*5.3+v[:,:1]*4+seed*3)))
def bouffees(n,pos,vel,frames,f0=1,mat='fumee',seed=0,size=(.25,.6),grow=1.6,life=(.7,1.3),t0=0.,t1=None,drag=.93,up=.6,op=1.,spin=60):
    """bouffées de fumée animées : objets sphériques, chacun avec son opacité (propriété op)"""
    r=random.Random(seed); D_=1/FPS; t1=t0 if t1 is None else t1; L=[]
    for k in range(n):
        b=r.uniform(t0,t1); l=r.uniform(*life); p=np.array(pos(r,b),float); v=np.array(vel(r,p,b),float); s0=r.uniform(*size); a0=r.uniform(0,360); Ms=[]; O=[]; q=p.copy(); w=v.copy()
        for i in range(frames):
            t=i*D_; u=(t-b)/l
            if 0<=u<=1: w=w*drag+np.array([0,0,up])*D_; q=q+w*D_; s=s0*(.35+grow*u**.5); O.append(op*min(1,u*9)*(1-u)**1.3)
            else: s=1e-3; O.append(0.)
            Ms.append(T(*q)@RZ(a0+spin*max(0,min(1,u)))@S(s,s,s*.92))
        g=bouffee_m(k%5); g.mats=[mat]; o=bl.obj('bf%s%d_%d'%(mat,seed,k),bl.mesh('bouf_%s_%d'%(mat,k%5),g)); o.visible_shadow=False; bl.A.mats(o,Ms,f0); bl.A.prop(o,'op',O,f0); bl.A.hide(o,[1. if x>.004 else 0. for x in O],f0); L.append(o)
    return L
def vapeur(P0,h=.5,n=3,seed=0,t=0.,W=.09,mat='vapeur'):
    """filets de vapeur : rubans verticaux ondulants (un maillage par image)"""
    if 'vapeur' not in mats.DEF: M('vapeur',fx.ruban_mat,cols=('#d8d2cc','#efeae6','#ffffff','#ffffff'),k=(.25,.4,.55),scroll=.55,thr=.40,scale=(1.2,2.2),op=.42)
    q=np.random.default_rng(seed); g=[]; m=26; u=np.linspace(0,1,m)
    for k in range(n):
        a,f1=q.uniform(0,6.3),q.uniform(4,7); x=P0[0]+q.uniform(-.06,.06); y=P0[1]+q.uniform(-.05,.05); P=np.stack([x+.10*h*2*u*np.sin(u*f1+a-t*2.6),y+.05*h*2*u*np.cos(u*f1*1.2+a-t*2.1),P0[2]+u*h*q.uniform(.8,1.2)],1); g.append(fx.bande(P,np.array([1,.2,0.]),W*(.5+.9*u),mat,np.minimum(1,u*6)*(1-u)**1.1,nw=5))
    return join(g)
def cafetiere():
    """moka italienne"""
    M('alu','#c9ced6',rough=.24,metal=1.); M('baki','#2a1d1b',rough=.35,coat=.4)
    f=lambda pr,seg=8: lathe(pr,seg,'alu')
    return join([f([(0,0),(.105,0,.01),(.080,.115,.01),(.076,.125)]),f([(.076,.125),(.086,.13,.004),(.086,.150,.004),(.076,.155)],24),f([(.076,.155),(.072,.17,.01),(.108,.30,.008),(.100,.305),(0,.300)]),f([(.110,.305),(.104,.330,.02),(.02,.365,.01),(0,.366)]),sphere(.022,12,'baki').at(0,0,.385),extrude(Polygon([(-.105,.29),(-.165,.315),(-.105,.22)]),.05,.008,'alu',back=True).at(0,.025,0),tube(smoothpts([(.095,0,.30),(.175,0,.30),(.185,0,.25),(.170,0,.17)],16),.016,10,'baki')])
def tasse(m='frame',cafe=True): M('cafe','#2a140c',rough=.12,coat=.8); return join([lathe([(0,0),(.034,0,.006),(.050,.03,.02),(.056,.085,.004),(.050,.086,.003),(.044,.03,.02),(0,.014)],24,'shirt'),torus(.026,.0075,18,8,'shirt').rx(90).at(.066,0,.046)]+([cyl(.049,.002,.0,20,'cafe').at(0,0,.070)] if cafe else []))
def pigeon():
    M('pig','#7d8497',rough=.8,sheen=.3); M('pigv','#4d7a6c',rough=.4,coat=.3); M('pigl','#c9ccd6',rough=.8); M('piga','#d9793f',rough=.5); M('pigo','#171219',rough=.2,coat=.8)
    b=soft(.20,.32,.20,.075,'pig',12,(.01,.02,.02)).rx(-14).at(0,.02,.17); h=soft(.125,.125,.13,.045,'pigv',10,(.01,.01,.01)).at(0,-.135,.335); n=soft(.115,.115,.17,.045,'pigv',10).rx(16).at(0,-.105,.255)
    return join([b,h,n]+[soft(.035,.24,.13,.016,'pigl',8).rx(-10).at(s*.108,.05,.185) for s in (-1,1)]+[soft(.13,.20,.035,.015,'pig',8).rx(14).at(0,.24,.17),box(.09,.02,.022,.004,1,'pigo').at(0,.335,.145),extrude(Polygon([(-.016,-.014),(.016,-.014),(0,.018)]),.06,.004,'piga',back=True).at(0,-.19,.325)]+[sphere(.017,10,'pigo').at(s*.058,-.165,.355) for s in (-1,1)]+[tube([(s*.045,.02,.09),(s*.045,.0,.012)],.009,6,'piga') for s in (-1,1)]+[box(.05,.075,.012,.004,1,'piga').at(s*.045,-.018,.006) for s in (-1,1)])
def maillons(P,r=.05,t=.013,mat='fonte'):
    """chaîne le long de P"""
    P=np.asarray(P,float); d=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]); L=d[-1]; n=max(2,int(L/(r*1.55))); g=[]; m=torus(r,t,18,7,mat).sc(1.35,1,1)
    for i in range(n):
        s=(i+.5)/n*L; p=np.array([np.interp(s,d,P[:,k]) for k in range(3)]); q=np.array([np.interp(min(L,s+.02),d,P[:,k]) for k in range(3)])-np.array([np.interp(max(0,s-.02),d,P[:,k]) for k in range(3)]); q/=np.linalg.norm(q)+1e-9; up=np.array([0,0,1.]) if abs(q[2])<.9 else np.array([1.,0,0]); y=np.cross(up,q); y/=np.linalg.norm(y); z=np.cross(q,y); R=np.eye(4); R[:3,0]=q; R[:3,1]=y; R[:3,2]=z; R[:3,3]=p; g.append(m.xf(R@RX(90*(i%2)+12)))
    return join(g)
def cadenas(): return join([soft(.24,.11,.20,.03,'brass',8).at(0,0,0),tube(smoothpts([(-.07,0,.09),(-.07,0,.19),(0,0,.25),(.07,0,.19),(.07,0,.09)],24),.017,10,'steel'),cyl(.022,.01,.002,14,'baki' if 'baki' in mats.DEF else 'fonte').rx(90).at(0,-.056,.01),box(.012,.01,.05,.002,1,'fonte').at(0,-.058,-.02)])
def flute(): M('fltb','#8a4a2a',rough=.35,coat=.5); return join([tube([(0,0,-.34),(0,0,.34)],.022,14,'fltb'),*[cyl(.006,.004,.001,10,'fonte').rx(90).at(0,-.021,-.24+.05*i) for i in range(7)],*[torus(.0225,.006,18,8,'brass').at(0,0,z) for z in (-.33,.20,.33)]])
def fig_txt(key,lines,w,h,bg,fg,font='LilitaOne.ttf',px=700,**k):
    if key not in mats.TXA: Tx(key,tex.label(lines,int(px),int(px*h/w),bg,fg,font=font,**k))
    M(key,'#ffffff',rough=.7,tex=key,uvs=(1/w,1/h)); q=box(w,.012,h,0,1,key,faces=['-y']); q.uv=np.stack([q.v[:,0]+w/2,q.v[:,2]+h/2],1).astype(F); return q
def lettre(px=1024):
    """le mot de Maman, écrit à la main, parchemin"""
    import cairo
    if 'lettre' not in mats.TXA:
        W,H=px,int(px*.72); s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s); r=np.random.default_rng(3); c.set_source_rgb(.93,.85,.68); c.paint()
        for _ in range(900): x,y,q=r.uniform(0,W),r.uniform(0,H),r.uniform(4,60); c.set_source_rgba(.55,.38,.18,.012+.02*r.random()); c.arc(x,y,q,0,7); c.fill()
        for k in range(26): g=cairo.LinearGradient(0,0,0,0); 
        for x0,y0,x1,y1 in ((0,0,70,0),(W,0,W-70,0),(0,0,0,60),(0,H,0,H-60)): g=cairo.LinearGradient(x0,y0,x1,y1); g.add_color_stop_rgba(0,.40,.24,.10,.55); g.add_color_stop_rgba(1,.40,.24,.10,0); c.set_source(g); c.paint()
        from PIL import Image,ImageDraw,ImageFont
        s.flush(); a=np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4)[...,[2,1,0]].copy(); im=Image.fromarray(a); d=ImageDraw.Draw(im); f=ImageFont.truetype('/home/user/anime/fonts/Caveat.ttf',int(W*.135)); 
        try: f.set_variation_by_axes([700])
        except Exception: pass
        for i,(l,y) in enumerate((('Ne retourne',.10),('JAMAIS',.30),('cette bougie.',.50))): w=d.textlength(l,font=f); d.text(((W-w)/2+(-8,4,0)[i],H*y),l,font=f,fill=(58,28,24))
        w=d.textlength('JAMAIS',font=f); d.line([((W-w)/2-6,H*.505),((W+w)/2+10,H*.497)],fill=(176,40,34),width=int(W*.010)); d.line([((W-w)/2+4,H*.525),((W+w)/2-4,H*.518)],fill=(176,40,34),width=int(W*.007)); f2=f.font_variant(size=int(W*.115)); 
        try: f2.set_variation_by_axes([700])
        except Exception: pass
        d.text((W*.60,H*.75),'Maman',font=f2,fill=(58,28,24)); Tx('lettre',np.array(im))
    M('lettre','#ffffff',rough=.75,tex='lettre',uvs=1.); M('lettred','#d9c296',rough=.85)
def lettre_geo(L=.30,H=.216,ouv=1.,nx=30,ny=12):
    """feuille plus ou moins déroulée (ouv 0..1), face vers -y"""
    u=np.linspace(-1,1,nx+1); v=np.linspace(0,1,ny+1); w=L/2*ouv; V=[];U=[]
    for a in u:
        s=abs(a)*L/2
        if s<=w: x=s; y=-.010*math.cos(a*2.4)-.004*math.sin(a*7)
        else: r=.020; t=(s-w)/r; x=w+r*math.sin(min(t,9)); y=-.010*math.cos(a*2.4)-r*(1-math.cos(min(t,9)))
        for b in v: V.append((math.copysign(x,a),y,(b-.5)*H)); U.append(((a+1)/2,b))
    i=np.arange((nx+1)*(ny+1)).reshape(nx+1,ny+1); a0,a1,a2,a3=i[:-1,:-1].ravel(),i[1:,:-1].ravel(),i[1:,1:].ravel(),i[:-1,1:].ravel(); t=np.concatenate([np.stack([a0,a1,a2],1),np.stack([a0,a2,a3],1)]); V=np.array(V); m=Mesh(V,np.zeros_like(V),np.array(U),t,'lettre').smooth(); b=Mesh(V+[0,.0022,0],np.zeros_like(V),np.array(U),t[:,::-1],'lettred').smooth(); return join([m,b])
def lettre2(px=900):
    """le mot de Maman en hauteur (parchemin, écrit à la main, petit croquis de la bougie barrée)"""
    if 'lettre2' not in mats.TXA:
        from PIL import Image,ImageDraw,ImageFont,ImageFilter
        W,H=px,int(px*1.32); r=np.random.default_rng(3); n=cv2_flou(r.normal(0,1,(H,W)),38)*.55+cv2_flou(r.normal(0,1,(H,W)),7)*.25+r.normal(0,1,(H,W))*.10; x=np.linspace(-1,1,W)[None]; z=np.linspace(-1,1,H)[:,None]; bord=np.clip((np.maximum(np.abs(x),np.abs(z))-.86)/.14,0,1)**1.6
        a=np.array([.945,.865,.69])[None,None]*(1+.055*n[...,None])*(1-bord[...,None]*np.array([.22,.36,.52])[None,None]); im=Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8)); d=ImageDraw.Draw(im); enc=(52,24,22); rg=(182,34,30)
        def F_(k):
            f=ImageFont.truetype('/home/user/anime/fonts/Caveat.ttf',int(W*k))
            try: f.set_variation_by_axes([700])
            except Exception: pass
            return f
        def ecrit(t,y,k,c=enc,dx=0,al='c'):
            f=F_(k); w=d.textlength(t,font=f); x0=(W-w)/2+dx if al=='c' else W*.90-w; d.text((x0,H*y),t,font=f,fill=c,stroke_width=max(1,int(W*.0022)),stroke_fill=c); return x0,w
        ecrit('Ne retourne',.045,.205,dx=-6); x0,w=ecrit('JAMAIS',.180,.275,rg)
        for q,(e,g_) in enumerate(((.012,0),(.008,.020))): d.line([(x0-8+q*14,H*(.372+g_)),(x0+w+10-q*18,H*(.366+g_))],fill=rg,width=int(W*e))
        ecrit('cette bougie.',.385,.195,dx=4)
        cx,cy=W*.21,H*.735; k=W*.052                                              # croquis : la bougie, sa flèche, la croix
        d.rounded_rectangle([cx-k,cy-k*2.6,cx+k,cy+k*1.7],radius=int(k*.25),outline=enc,width=int(W*.009)); [d.line([(cx-k,cy-k*(1.6-.62*i)),(cx+k,cy-k*(1.6-.62*i)+3)],fill=enc,width=int(W*.006)) for i in range(5)]; d.arc([cx-k*2.6,cy-k*3.4,cx+k*2.6,cy+k*2.6],300,60,fill=enc,width=int(W*.010)); e=(cx+k*1.3,cy+k*2.2); d.line([e,(e[0]+k*.95,e[1]-k*.15)],fill=enc,width=int(W*.010)); d.line([e,(e[0]+k*.35,e[1]-k*.95)],fill=enc,width=int(W*.010))
        for u,v,p_,q in ((-1.9,-3.0,1.9,2.2),(1.8,-3.1,-1.8,2.3)): d.line([(cx+k*u,cy+k*v),(cx+k*p_,cy+k*q)],fill=rg,width=int(W*.017))
        x0,w=ecrit('Maman',.665,.205,al='d',dx=0); hx_,hy=x0+w*.55,H*.885; h=W*.030; P_=[(hx_+h*16*math.sin(t)**3/14,hy-h*(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))/14) for t in np.linspace(0,6.283,60)]; d.polygon(P_,fill=rg)
        Tx('lettre2',im.filter(ImageFilter.GaussianBlur(.6)))
    M('lettre2','#ffffff',rough=.75,tex='lettre2',uvs=1.); M('lettred','#d9c296',rough=.85); M('parch','#ecdcb4',rough=.8); M('parchd','#c4a873',rough=.85); M('rub','#c2282c',rough=.45,coat=.25)
def cv2_flou(a,s):
    import cv2
    b=cv2.GaussianBlur(a.astype(np.float32),(0,0),s,borderType=cv2.BORDER_REFLECT); return b/max(1e-6,b.std())
def lettre2_geo(W=.33,H=.436,ouv=1.,nx=14,ny=44,r=.017):
    """parchemin déroulé en hauteur (ouv 0..1), rouleaux en haut et en bas, face vers -y"""
    u=np.linspace(-1,1,ny+1); v=np.linspace(0,1,nx+1); w=H/2*ouv; V=[];U=[]
    for a in u:
        s=abs(a)*H/2
        if s<=w: z=s; y=-.008*math.cos(a*2.2)-.003*math.sin(a*8)
        else: t=(s-w)/r; q=min(t,11.); z=w+r*(1-.02*q)*math.sin(q); y=-.008*math.cos(a*2.2)-r*(1-math.cos(q))
        for b in v: V.append(((b-.5)*W,y-.010*(2*b-1)**2,math.copysign(z,a))); U.append((b,(a+1)/2))
    i=np.arange((ny+1)*(nx+1)).reshape(ny+1,nx+1); a0,a1,a2,a3=i[:-1,:-1].ravel(),i[1:,:-1].ravel(),i[1:,1:].ravel(),i[:-1,1:].ravel(); t=np.concatenate([np.stack([a0,a2,a1],1),np.stack([a0,a3,a2],1)]); V=np.array(V); m=Mesh(V,np.zeros_like(V),np.array(U),t,'lettre2').smooth(); b=Mesh(V+[0,.0022,0],np.zeros_like(V),np.array(U),t[:,::-1],'lettred').smooth(); return join([m,b])
def parchemin(L=.22,r=.033):
    """le mot roulé : axe x, ruban rouge et cachet de cire vers -y"""
    g=[]
    for ra,rb,dx in ((1.,.90,0.),(.80,.70,.003),(.60,.50,.006),(.40,.0,.009)): l=L-2*dx; g.append(lathe([(r*rb,0),(r*ra,0,.0012),(r*ra,l,.0012),(r*rb,l)] if rb else [(0,0),(r*ra,0,.0012),(r*ra,l,.0012),(0,l)],30,'parch' if ra==1. else 'parchd').at(0,0,-l/2))
    g+=[box(.0035,.010,L,.001,1,'parchd').at(r+.0008,.004,0),lathe([(r*.9,0),(r+.0030,0,.0015),(r+.0030,.026,.0015),(r*.9,.026)],30,'rub').at(0,0,-.013)]; g=[join(g).ry(90)]
    g+=[extrude(Polygon([(-.003*k,.004),(-.016*k,-.030),(-.034*k,-.066),(-.022*k,-.064),(-.018*k,-.074),(-.004*k,-.034),(.007*k,.004)]),.003,.001,'rub',back=True).at(0,-(r+.004),0) for k in (1,-1)]+[lathe([(0,0),(.0235,0,.004),(.021,.009,.004),(.013,.0085,.001),(.012,.0065,.001),(0,.0065)],28,'seal').rx(90).at(0,-(r+.0035),0)]
    return join(g)
def bougie_retournee(meche=True,n=10):
    """la bougie de Plume vue dans le bon sens : lisse en bas, dix anneaux, mèche en haut (origine au pied)"""
    m=cast.candle_plume(n).rx(180).at(0,0,.40); return join([m]+([tube([(0,0,.39),(.003,0,.43),(.012,0,.462)],.0075,8,'wick')] if meche else []))
def lum_bougie(c,e=4.,col='#ffb45e',n=1,seed=0,r=.05,par=None,z=None,vals=None):
    """petite lumière chaude attachée à la bougie"""
    l=bl.light('POINT','lb_'+c.name,e,hx(col),shadow_soft_size=r); l.parent=par or c.ex['cand']; l.matrix_local=bl.MX(T(0,-.03,(c.ex['ch']+.12) if z is None else z)); 
    if vals is not None: fx.lumiere(l,vals)
    elif n>1: fx.lumiere(l,[e*(1+.14*fx.noise1(i/FPS*9,seed)) for i in range(n)])
    return l
def feub_mat(name,k=3.4,cols=('#3a0a05','#d0300a','#ff8a1a','#ffd45a','#fff4cf')):
    """boule de feu douce : cœur clair, bords rouges qui se déchirent ; propriétés d'objet op (opacité) et age (0 neuf, 1 fini)"""
    m=bpy.data.materials.new(name); nt=mats.NT(m); nt.N.remove(nt.N['Principled BSDF']); lw=nt.n('LayerWeight'); lw.inputs[0].default_value=.5; no=nt.n('TexNoise'); no.inputs['Scale'].default_value=1.9; no.inputs['Detail'].default_value=4.; no.inputs['Distortion'].default_value=.9; tc=nt.n('TexCoord'); nt.l(tc.outputs['Object'],no.inputs['Vector']); A=lambda n: nt.n('Attribute',attribute_type='OBJECT',attribute_name=n).outputs['Fac']
    h=nt.math('SUBTRACT',nt.math('ADD',nt.math('MULTIPLY',nt.math('SUBTRACT',1.,lw.outputs['Facing'],cl=True),.95),nt.math('MULTIPLY',nt.math('SUBTRACT',no.outputs[0],.42),1.5)),nt.math('MULTIPLY',A('age'),.80)); a=nt.math('MULTIPLY',nt.math('DIVIDE',nt.math('SUBTRACT',h,.12),.26,cl=True),A('op'),cl=True); c=nt.ramp(nt.math('MULTIPLY',h,1.,cl=True),[(p,hx(x)) for p,x in zip((.10,.30,.52,.74,1.),cols)]); s=nt.ramp(nt.math('MULTIPLY',h,1.,cl=True),[(.1,.05),(.35,.35),(.7,.8),(1.,1.)])
    e=nt.n('Emission'); nt.l(c,e.inputs[0]); nt.l(nt.math('MULTIPLY',s,k),e.inputs[1]); tr=nt.n('BsdfTransparent'); mx=nt.n('MixShader'); nt.l(a,mx.inputs[0]); nt.l(tr.outputs[0],mx.inputs[1]); nt.l(e.outputs[0],mx.inputs[2]); mats.finish(nt,mx.outputs[0],False); m.cycles.emission_sampling='NONE'; return m
M('feub',feub_mat); M('feubn',feub_mat,k=2.2)
def feu_bouffees(n,pos,vel,frames,f0=1,seed=0,size=(.12,.2),grow=3.,life=(.30,.5),t0=0.,t1=1.,drag=.90,up=1.2,mat='feub',cache=None,spin=160):
    """flammes en boules : n bouffées émises entre t0 et t1 ; cache(i, xyz) -> 0..1 pour dégager un visage"""
    r=random.Random(seed); D_=1/FPS; L=[]
    for k in range(n):
        b=t0+(t1-t0)*(k+r.random())/n; l=r.uniform(*life); q=np.array(pos(r,b),float); w=np.array(vel(r,q,b),float); s0=r.uniform(*size); a0,a1=r.uniform(0,360),r.uniform(0,360); Ms=[];O=[];Ag=[]
        for i in range(frames):
            t=i*D_; u=(t-b)/l
            if 0<=u<=1:
                w=w*drag+np.array([0,0,up])*D_; q=q+w*D_; s=s0*(1+(grow-1)*u**.6); O.append(min(1,u*8+.25)*(1. if cache is None else float(cache(i,q)))); Ag.append(u)
            else: s=1e-3; O.append(0.); Ag.append(1.)
            Ms.append(T(*q)@RZ(a0)@RX(a1+spin*max(0,min(1,u)))@S(s,s*1.05,s*.95))
        if max(O)<=0: continue
        g=bouffee_m(k%5); g.mats=[mat]; o=bl.obj('fb%d_%d'%(seed,k),bl.mesh('bouf_%s_%d'%(mat,k%5),g)); o.visible_shadow=False; bl.A.mats(o,Ms,f0); bl.A.prop(o,'op',O,f0); bl.A.prop(o,'age',Ag,f0); bl.A.hide(o,[1. if x>.004 else 0. for x in O],f0); L.append(o)
    return L

# ------------------------------------------------------------------ panneaux d'interdiction : une icône par bêtise
def icone_tex(kind):
    key='ic_'+kind
    if key in mats.TXA: return key
    import cairo; n=512; s=cairo.ImageSurface(cairo.FORMAT_ARGB32,n,n); c=cairo.Context(s); c.scale(n,n); c.set_source_rgb(.97,.94,.86); c.paint(); c.set_line_cap(1); c.set_line_join(1); INK='#2a1d22'
    C=lambda h,a=1.: c.set_source_rgba(*[int(h[i:i+2],16)/255 for i in (1,3,5)],a)
    def F_(h,lw=.016,a=1.): C(h,a); c.fill_preserve(); C(INK); c.set_line_width(lw); c.stroke()
    def rd(x,y,r,h,**k): c.new_path(); c.arc(x,y,r,0,7); F_(h,**k)
    def el(x,y,a,b,h,rot=0,**k): c.new_path(); c.save(); c.translate(x,y); c.rotate(rot); c.scale(a,b); c.arc(0,0,1,0,7); c.restore(); F_(h,**k)
    def rr(x,y,w,h_,r,h,**k): c.new_path(); c.arc(x+w-r,y+r,r,-1.571,0); c.arc(x+w-r,y+h_-r,r,0,1.571); c.arc(x+r,y+h_-r,r,1.571,3.1416); c.arc(x+r,y+r,r,3.1416,4.712); c.close_path(); F_(h,**k)
    def pl(P,h,**k): c.new_path(); [c.line_to(*p) for p in P]; c.close_path(); F_(h,**k)
    def ln(P,h,w): c.new_path(); [c.line_to(*p) for p in P]; C(h); c.set_line_width(w); c.stroke()
    if kind=='gateau':
        rr(.25,.56,.50,.19,.03,'#e9b87c'); rr(.32,.42,.36,.15,.03,'#f3cf9a'); rr(.24,.54,.52,.055,.025,'#f58fb0'); rr(.31,.40,.38,.055,.025,'#f58fb0')
        for x,h in ((.40,'#5aa0e0'),(.50,'#f0b13c'),(.60,'#6cc06a')): rr(x-.014,.29,.028,.115,.008,h,lw=.010); el(x,.250,.018,.034,'#ff8a1e',lw=.010)
    if kind=='ballon': ln([(.50,.62),(.47,.68),(.53,.74),(.50,.80)],INK,.014); pl([(.50,.585),(.465,.635),(.535,.635)],'#c9362c'); el(.50,.41,.150,.180,'#e5483c'); el(.445,.345,.028,.045,'#ffd9d0',.5,lw=.001)
    if kind=='bulles':
        ln([(.36,.66),(.24,.80)],'#c4261f',.034); c.new_path(); c.arc(.40,.60,.075,0,7); C('#c4261f'); c.set_line_width(.030); c.stroke()
        for x,y,r in ((.55,.44,.095),(.68,.29,.060),(.71,.52,.048),(.52,.25,.038)): rd(x,y,r,'#a8dcf5',lw=.012); rd(x-r*.35,y-r*.35,r*.20,'#ffffff',lw=.001)
    if kind=='trompette':
        c.new_path(); c.arc(.42,.545,.075,1.571,4.712); c.arc(.56,.545,.075,-1.571,1.571); c.close_path(); C(INK); c.set_line_width(.066); c.stroke_preserve(); C('#e8b13a'); c.set_line_width(.038); c.stroke(); ln([(.20,.47),(.64,.47)],INK,.070); ln([(.20,.47),(.64,.47)],'#e8b13a',.040); pl([(.62,.440),(.79,.31),(.79,.63),(.62,.50)],'#f0c14e'); rr(.175,.435,.04,.07,.012,'#e8b13a')
        for x in (.41,.475,.54): rr(x-.018,.355,.036,.10,.010,'#f6d77a',lw=.012)
    if kind=='ventilo':
        ln([(.50,.62),(.50,.78)],INK,.050); rr(.37,.755,.26,.05,.02,'#5a6a8a'); rd(.50,.42,.225,'#dbe8f2')
        for k in range(4): a=.4+k*1.571; el(.50+.105*math.cos(a),.42+.105*math.sin(a),.098,.050,'#5aa0e0',a+.35,lw=.012)
        rd(.50,.42,.035,'#e5483c')
    if kind=='pissenlit':
        ln([(.48,.82),(.47,.66),(.47,.44)],'#5a8a3a',.028)
        for k in range(30): a=k*.2094; u,v=.45+.155*math.cos(a),.40+.155*math.sin(a); ln([(.45,.40),(u,v)],'#8a8478',.006); rd(u,v,.016,'#ffffff',lw=.007)
        rd(.45,.40,.030,'#b58a4a')
        for x,y in ((.70,.30),(.77,.42),(.68,.50)): ln([(x,y),(x+.045,y-.035)],INK,.008); rd(x+.05,y-.04,.018,'#ffffff',lw=.007)
    if kind=='moulin':
        ln([(.50,.44),(.50,.82)],INK,.038); ln([(.50,.44),(.50,.82)],'#b58a4a',.018)
        for k,h in enumerate(('#e5483c','#f0b13c','#5aa0e0','#6cc06a')): a=k*1.571; q=lambda r,b: (.50+r*math.cos(a+b),.41+r*math.sin(a+b)); pl([(.50,.41),q(.24,.0),q(.19,.75)],h,lw=.012)
        rd(.50,.41,.028,'#fff1cf')
    if kind=='sifflet': pl([(.42,.385),(.78,.385),(.78,.505),(.56,.505)],'#c9ced8'); rd(.42,.52,.135,'#c9ced8'); rd(.42,.52,.060,'#4a5266'); rr(.55,.365,.07,.04,.006,'#4a5266',lw=.01); [ln([(x,.31),(x+dx,.22)],'#5a86b8',.020) for x,dx in ((.46,-.03),(.56,0),(.66,.03))]
    C('#c4261f'); c.set_line_width(.085); c.new_path(); c.arc(.5,.5,.42,0,7); c.stroke(); c.move_to(.21,.79); c.line_to(.79,.21); c.stroke(); s.flush(); Tx(key,np.frombuffer(s.get_data(),np.uint8).reshape(n,n,4)[...,[2,1,0]].copy()); return key
def panneau_ic(kind,txt):
    """panneau d'interdiction complet (pied, disque, étiquette)"""
    k=icone_tex(kind); lb='lb_'+kind
    if lb not in mats.TXA: Tx(lb,tex.label([txt] if isinstance(txt,str) else list(txt),512,190,'#c4261f','#fff4dc',font='LilitaOne.ttf',bw=8,border='#fff4dc'))
    M(k,'#ffffff',rough=.35,coat=.4,tex=k,uvs=(1/.80,1/.80)); M(lb,'#ffffff',rough=.4,coat=.3,tex=lb,uvs=(1/.86,1/.32)); d=flatpoly(ell(0,0,.40,.40,64),k); d.uv=(d.v[:,[0,2]]+.40).astype(F); q=box(.86,.02,.32,0,1,lb,faces=['-y']); q.uv=np.stack([q.v[:,0]+.43,q.v[:,2]+.16],1).astype(F)
    return join([cyl(.045,2.55,.01,12,'boisf').at(0,.06,0),lathe([(0,0),(.41,0,.008),(.41,.035,.008),(0,.035)],48,'silver').rx(90).at(0,.045,2.45),d.at(0,.005,2.45),torus(.405,.014,48,8,'silver').rx(90).at(0,.01,2.45),box(.92,.045,.38,.02,2,'boisf').at(0,.035,1.82),q.at(0,.008,1.82),lathe([(0,.0),(.10,0,.02),(.05,.10,.02),(0,.12)],14,'silver').at(0,.06,2.90)])
def mur(w,h,d=.18,seed=0,bw=.52,bh=.27,mat='pierre9'):
    """mur en pierres de taille, face vers -y, origine au milieu du bas"""
    M('pierre9','#8d8797',rough=.85,noise=(9,.45),vary=.22,varys=.8,bump='weave' if False else None) if mat=='pierre9' else None; r=random.Random(seed); g=[box(w,d*.6,h,0,1,'joint').at(0,d*.45,h/2)]; z=0; k=0
    while z<h-.02:
        x=-w/2-(bw/2 if k%2 else 0)
        while x<w/2:
            q=bw*r.uniform(.8,1.2); a,b=max(-w/2,x),min(w/2,x+q)
            if b-a>.05: g.append(soft(b-a-.018,d,bh-.018,.028,mat,4).rz(r.uniform(-.8,.8)).at((a+b)/2,r.uniform(-.012,.012),z+bh/2))
            x+=q
        z+=bh; k+=1
    return join(g)
def tourelle(h=3.4,r=1.05):
    """petite tour d'angle, toit pointu : la girouette se plante au sommet (z = h+2.05)"""
    M('pierre8','#d9c6a2',rough=.85,noise=(8,.35),vary=.15,varys=1.2); g=[lathe([(0,0),(r,0,.02),(r*.94,h-.25,.05),(r*1.08,h-.10,.03),(r*1.10,h,.02),(0,h)],36,'pierre8'),lathe([(r*1.32,h-.06),(r*1.34,h,.01),(r*.70,h+.95,.4),(.07,h+2.05,.02),(0,h+2.08)],36,'roof_b')]+[torus(r*(1.33-.62*(k/7)**.8)-.0,.020,40,6,'roof_c').at(0,0,h+.02+.95*k/7) for k in range(0,8)]
    for a in (-90,-20,-160,60): g.append(join([box(.34,.10,.62,.05,2,'boisf'),box(.24,.12,.52,.04,2,'glassw').at(0,-.02,0),box(.025,.14,.52,0,1,'boisf').at(0,-.02,0),box(.24,.14,.025,0,1,'boisf').at(0,-.02,.02)]).at(0,-r*.965,h*.60).rz(a+90))
    return join(g)
def helice(c,rx,rz,x0,x1,tours,n=160):
    """points d'une chaîne enroulée autour d'un corps allongé en x"""
    u=np.linspace(0,1,n); a=2*math.pi*tours*u; return np.stack([c[0]+x0+(x1-x0)*u,c[1]+rx*np.cos(a),c[2]+rz*np.sin(a)],1)
def chaine_casse(pts,M0,n,t0,f0=1,seed=0,force=1.,sol=-9.):
    """maillons qui volent à partir de t0 (avant : cachés)"""
    r=random.Random(seed); g=bl.mesh('maillon',torus(.05,.013,18,7,'fonte').sc(1.35,1,1)); L=[]
    for k in range(0,len(pts),max(1,len(pts)//34)):
        p=(M0@np.array([*pts[k],1]))[:3]; o=bl.obj('mail',g); d=np.array([r.uniform(-1,1),r.uniform(-1.6,.2),r.uniform(-.1,1.2)])*force*2.4; ax=[r.uniform(-900,900) for _ in range(3)]; Ms=[]
        for i in range(n): t=max(0,i/FPS-t0); q=p+d*t+np.array([0,0,-4.6*t*t]); Ms.append(T(q[0],q[1],max(sol,q[2]))@RZ(ax[0]*t)@RX(ax[1]*t)@RY(ax[2]*t))
        bl.A.mats(o,Ms,f0); bl.A.hide(o,[1. if i/FPS>=t0 else 0. for i in range(n)],f0); L.append(o)
    return L

def feuilles(n,pos,vel,frames,f0=1,seed=0,size=(.05,.09),t0=0.,t1=1.,life=(.8,1.6),cols=('#c9702a','#d99a34','#8f3b22','#6f7a35')):
    """feuilles mortes emportées par le vent"""
    r=random.Random(seed); D_=1/FPS; L=[]
    for k,co in enumerate(cols): M('feu_%d'%k,co,rough=.7,coat=.1)
    P_=Polygon(smoothpts([(0,-.5),(.26,-.22),(.30,.08),(.12,.36),(0,.56),(-.12,.36),(-.30,.08),(-.26,-.22),(0,-.5)],40)).buffer(0)
    gs=[bl.mesh('feuille%d'%k,deform(extrude(P_,.02,.004,'feu_%d'%k,back=True),lambda v: np.stack([v[:,0],v[:,1]+.35*v[:,2]**2+.5*np.abs(v[:,0]),v[:,2]],1))) for k in range(len(cols))]
    for k in range(n):
        b=r.uniform(t0,t1); l=r.uniform(*life); q=np.array(pos(r,b),float); w=np.array(vel(r,q,b),float); s=r.uniform(*size); a=[r.uniform(0,360) for _ in range(3)]; sp=[r.uniform(-700,700) for _ in range(3)]; ph=r.uniform(0,6.3); Ms=[];O=[]
        for i in range(frames):
            t=i*D_; u=t-b; on=0<=u<=l; O.append(1. if on else 0.); v=min(max(u,-2*D_),l+2*D_); p=q+w*v+np.array([.10*math.sin(v*9+ph),.08*math.cos(v*7+ph),.16*math.sin(v*6+ph*2)]); Ms.append(T(*p)@RZ(a[0]+sp[0]*u)@RX(a[1]+sp[1]*u)@RY(a[2]+sp[2]*u)@S(s))
        o=bl.obj('feuille',gs[k%len(gs)]); bl.A.mats(o,Ms,f0); bl.A.hide(o,O,f0); L.append(o)
    return L

# ------------------------------------------------------------------ la nuit du Souffleur
def tient(P,Ws,o,d='R',axe=(0,0,1),cote=(1,0,0),off=(0,-.03,-.10),gl=0.):
    """objet long tenu dans la main d : son axe z suit `axe`, son axe x penche vers `cote` (vecteurs ou fonctions du temps)"""
    Ms=[]
    for i,w in enumerate(Ws):
        t=P.t[i]; q=(w['hand'+d]@np.array([*off,1.]))[:3]; u=np.asarray(axe(t) if callable(axe) else axe,float); u=u/np.linalg.norm(u); x=np.asarray(cote(t) if callable(cote) else cote,float); x=x-u*(x@u); x/=np.linalg.norm(x); m=np.eye(4); m[:3,0]=x; m[:3,1]=np.cross(u,x); m[:3,2]=u; m[:3,3]=q+u*gl; Ms.append(m)
    bl.A.mats(o,Ms); return Ms
def lanterne(P,c,niv=1.,n=5,e=22.):
    """flammes volées dans la lanterne du Souffleur (niv : fonction du temps 0..1 ou nombre)"""
    f=niv if callable(niv) else (lambda t: niv); r=random.Random(5); g=P.D.fm if hasattr(P,'D') else bl.mesh('flame',flame_mesh())
    for k in range(n):
        a=k*2.4; q=(0 if k==0 else .13)*1.; B=T(q*math.cos(a),q*math.sin(a),.12+.10*(k%3)); o=bl.obj('lf%d'%k,g,c.ob['lant'],B); fx.flicker(o,P.n,B@S(1.5+.5*(k==0)),seed=k+9,size=[max(1e-3,min(1,max(0,f(t)*n-k))) for t in P.t])
    l=bl.light('POINT','lant',e,hx('#ffa24a'),shadow_soft_size=.12); l.parent=c.ob['lant']; l.matrix_local=bl.MX(T(0,.02,.42)); fx.lumiere(l,[e*f(t)*(1+.14*fx.noise1(t*10,3)) for t in P.t]); return l
def comete(P,p0,p1,t0,t1,size=1.,arc=.8,tour=0.,mesh_=None,lum=0.,ph=0.,ez=1.,cote=(0,0,1)):
    """une flamme quitte p0 et file vers p1 (points ou fonctions du temps) en arc ; étirée dans le sens du vol"""
    g=mesh_ or P.D.fm; o=bl.obj('com',g); ev=lambda q,t: np.asarray(q(t) if callable(q) else q,float); co=np.asarray(cote,float)
    def X(t):
        u=min(1,max(0,(t-t0)/(t1-t0))); u=u**ez if ez!=1 else u; a,b=ev(p0,t),ev(p1,t); q=a+(b-a)*(u*u*(3-2*u)*.5+u*.5)+co*arc*math.sin(math.pi*u); 
        if tour: w=2*math.pi*tour*u+ph; q=q+np.array([math.cos(w),math.sin(w),0])*.35*math.sin(math.pi*u)
        return q
    Ms=[]
    for t in P.t:
        on=t0<=t<=t1; q=X(t); v=(X(min(t1,t+.02))-X(max(t0,t-.02)))/.04; s=np.linalg.norm(v)
        if s>.4 and on: z=-v/s; x=np.cross([0,-1.,0],z); x/=np.linalg.norm(x)+1e-9; m=np.eye(4); m[:3,0]=x; m[:3,1]=np.cross(z,x); m[:3,2]=z; m[:3,3]=q; st=min(2.4,1+.16*s); m=m@S(size*.95,size*.95,size*st)
        else: m=T(*q)@S(size)
        Ms.append(m@T(0,0,-.03))
    bl.A.mats(o,Ms); bl.A.hide(o,[1. if t0<=t<=t1 else 0. for t in P.t])
    if lum: l=bl.light('POINT','comL',0,hx('#ffa84a'),shadow_soft_size=.08); bl.A.mats(l,[T(*X(t)) for t in P.t]); fx.lumiere(l,[lum*(t0<=t<=t1)*(1+.1*fx.noise1(t*12)) for t in P.t])
    return X
def souffle_jet(P,A,B,t0,t1,r0=.03,r1=.35,nr=6,W=.22,seed=0,tours=1.6,vit=2.,mats_=('soufR','soufD'),mask=None,k=1.,mil=None,nom='sj'):
    """souffle : cône de rubans bleus de A (bouche) vers B ; A, B points ou fonctions du temps"""
    G=[]; ev=lambda q,t: np.asarray(q(t) if callable(q) else q,float)
    for i,t in enumerate(P.t):
        if not(t0<=t<=t1+.30): G.append(None); continue
        a=ease(t,t0,t0+.10)*(1-ease(t,t1,t1+.30))*k; g=eout(t,t0,t0+.26,2)*1.2; al=lambda u,g=g,a=a: float(ss(0,.05,u)*(1-ss(g-.25,g,u))*(1-ss(.62,1,u))*a); p,q=ev(A,t),ev(B,t); m=(p+q)/2 if mil is None else ev(mil,t); ax=[p,p*.55+m*.45,m,m*.45+q*.55,q]; w=2*math.pi*vit*(t-t0); mk=mask(i) if mask else None
        G.append(join([fx.vortex(ax,[r0,lerp(r0,r1,.35),lerp(r0,r1,.6),lerp(r0,r1,.82),r1],tours,nr,W,mats_[0],80,-w,al,seed=seed,mask=mk,jit=.5),fx.vortex(ax,[r0*1.4,lerp(r0,r1,.45),lerp(r0,r1,.8),r1,r1*1.4],tours*.8,max(3,nr-2),W*1.6,mats_[1],80,-w*.8+1,al,seed=seed+1,mask=mk,jit=.5)]))
    fx.par_image('%s%d'%(nom,seed),G); fx.mat_time(mats_,P.n)
def eteint_monde(P,seuil,noms=('glassw','lamp'),axe='Y',doux=1.2):
    """fenêtres et lampes : ne brillent que là où position < seuil(t) (le noir avance)"""
    for nm in noms:
        m=bpy.data.materials.get(nm)
        if m is None: continue
        N,L=m.node_tree.nodes,m.node_tree.links; b=N.get('Principled BSDF')
        if b is None: continue
        e0=b.inputs['Emission Strength'].default_value; g=N.new('ShaderNodeNewGeometry'); s=N.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Position'],s.inputs[0]); v=N.new('ShaderNodeValue'); v.name='seuil'; a=N.new('ShaderNodeMath'); a.operation='SUBTRACT'; L.new(v.outputs[0],a.inputs[0]); L.new(s.outputs[axe],a.inputs[1]); d=N.new('ShaderNodeMath'); d.operation='MULTIPLY_ADD'; d.use_clamp=True; d.inputs[1].default_value=1/doux; d.inputs[2].default_value=.5; L.new(a.outputs[0],d.inputs[0]); k=N.new('ShaderNodeMath'); k.operation='MULTIPLY'; k.inputs[1].default_value=e0; L.new(d.outputs[0],k.inputs[0]); L.new(k.outputs[0],b.inputs['Emission Strength'])
        bl.A.curve(m.node_tree,'nodes["seuil"].outputs[0].default_value',[seuil(t) for t in P.t],typ='NODETREE')
def cire_fixe(P,o,t0,d=.35,h=1.95):
    """habitant figé (un seul maillage) qui devient de cire à partir de t0"""
    o['waxz']=float(h); o['waxh']=float(h); bl.A.prop(o,'wax',[1.12*ease(t,t0,t0+d) for t in P.t])
def objets_volants():
    """petites choses que le vent emporte : feuille, chapeau, crêpe, linge, tuile, papier"""
    crepe_mats(); M('linge1','#f3efe6',rough=.9,sheen=.3); M('linge2','#8fb7d8',rough=.9,sheen=.3); M('tuile9','#b4472f',rough=.8,noise=(14,.4)); M('feu_0','#c9702a',rough=.7,coat=.1); M('chap9','#3b3346',rough=.8,sheen=.3); M('ruban9','#c4261f',rough=.7)
    P_=Polygon(smoothpts([(0,-.5),(.26,-.22),(.30,.08),(.12,.36),(0,.56),(-.12,.36),(-.30,.08),(-.26,-.22),(0,-.5)],40)).buffer(0); on=lambda v: np.stack([v[:,0],v[:,1]+.05*np.sin(v[:,0]*14+v[:,2]*6),v[:,2]],1); ch=Polygon([(-.13,.24),(-.30,.16),(-.36,-.02),(-.25,-.06),(-.19,.04),(-.19,-.30),(.19,-.30),(.19,.04),(.25,-.06),(.36,-.02),(.30,.16),(.13,.24),(.05,.19),(-.05,.19)]).buffer(.012)
    return [('feuille',deform(extrude(P_,.02,.004,'feu_0',back=True),lambda v: np.stack([v[:,0],v[:,1]+.5*np.abs(v[:,0]),v[:,2]],1)).sc(.14)),('chapeau',join([lathe([(.30,.0),(.31,.012,.01),(.19,.02,.02),(.175,.15,.05),(0,.17)],30,'chap9'),lathe([(.192,.022),(.196,.035,.004),(.184,.065,.004),(.18,.065)],30,'ruban9')])),('crepe',crepe_geo(.24)),('linge',deform(extrude(ch,.02,.006,'linge1',back=True),on)),('tuile',soft(.20,.035,.30,.012,'tuile9',6)),('linge2',deform(extrude(ch,.02,.006,'linge2',back=True),on).sc(.85)),('papier',box(.16,.004,.22,.001,1,'linge1'))]
def vols(P,n,A,B,t0,t1,vie=(.5,.9),seed=0,ez=2.2,tour=.6,rt=.6,ech=(1.,.15),noms=None,sp=700):
    """objets lancés de A(r) vers B(t) : trajectoire en spirale, accélérée (ez>1) ou freinée (ez<1) ; ech = échelle départ -> arrivée"""
    G=[(k,bl.mesh('vol_'+k,g)) for k,g in objets_volants() if noms is None or k in noms]; r=random.Random(seed); L=[]
    for k in range(n):
        b=t0+(t1-t0)*(k+r.random())/n; l=r.uniform(*vie); a0=np.array(A(r,b),float); o=bl.obj('vol',G[r.randrange(len(G)) if k>=len(G) else k][1]); a=[r.uniform(0,360) for _ in range(3)]; s=[r.uniform(-sp,sp) for _ in range(3)]; ph=r.uniform(0,6.3); sg=1 if r.random()<.5 else -1; e0,e1=ech; f=r.uniform(.8,1.25); Ms=[];O=[]; of=np.array([r.gauss(0,1) for _ in range(3)])
        for t in P.t:
            u=(t-b)/l; on=0<=u<=1; O.append(1. if on else 0.); u=min(1,max(0,u)); w=u**ez; p1=np.asarray(B(r,b,of) if B.__code__.co_argcount==3 else B(t),float); q=a0+(p1-a0)*w; th=ph+sg*2*math.pi*tour*u; q=q+rt*math.sin(math.pi*u)*np.array([math.cos(th),.3*math.sin(th*1.3),math.sin(th)]); e=f*(e0+(e1-e0)*w); Ms.append(T(*q)@RZ(a[0]+s[0]*(t-b))@RX(a[1]+s[1]*(t-b))@RY(a[2]+s[2]*(t-b))@S(max(1e-3,e)))
        bl.A.mats(o,Ms); bl.A.hide(o,O); L.append(o)
    return L
