"""t_suie.py SORTIE largeur hauteur vues... : images fixes de Suie sous deux lumières (cuivre de la crêperie / nuit bleue)"""
import sys,time; sys.path.insert(0,'/home/user/anime/eng'); t0=time.time()
from cast2 import *; import bl,post,cv2
S_='/home/user/anime/brouillon/'; W,H=int(sys.argv[2]),int(sys.argv[3]); I=[]
V=dict(face=((.38,-1.75,1.42),(0,0,1.36),34),qui=((1.05,-3.05,1.30),(0,0,1.02),41),dos=((-1.35,2.75,1.75),(0,0,1.02),42),cote=((3.0,-.5,1.3),(0,0,1.02),41),devant=((0,-3.2,1.2),(0,0,1.02),41),bougie=((.25,-1.15,1.98),(0,0,1.90),36),tete=((-.55,-1.55,1.62),(0,0,1.50),40))
for a in sys.argv[4:]:
    v,l,po=(a.split(':')+['nuit','A'])[:3] if a.count(':')<2 else a.split(':'); sc=bl.reset(); base_mats(); town_=None; import mats
    mats.haze(col=hx('#223468') if l=='nuit' else hx('#b9785a'),sun=hx('#7f9fe6') if l=='nuit' else hx('#ffc37a'),dens=.02,start=5,dir=(.3,.9,.2)); c=Char('suie',suie); head_suie(c)
    P0_=dict(A=pose(sR=14,oR=12,eR=34,sL=-10,oL=14,eL=24,nz=-6,ny=4),B=pose(yaw=18,tx=16,tz=-14,sR=-46,oR=34,eR=58,sL=62,oL=28,eL=66,gR=-30,kR=52,gL=46,kL=58,nx=-10,nz=10,hz=-.06),C=pose(sR=8,oR=30,eR=108,sL=6,oL=34,eL=112,ny=9,nz=-8,tx=-4,gR=-4,gL=8,qR=5,qL=6))[po]; c.set(P0_)
    F_=dict(A=dict(gx=-.25,mouth='line',sm=.9,mw=.18),B=dict(gx=.2,ba=16,brow=-.03,mouth='open',mo=.7,sm=.8,mw=.24),C=dict(gx=-.1,gy=.05,mouth='open',mo=.55,sm=1.,mw=.26,ba=6,bl=dict(z=.07)))[po]; c.face(**F_)
    M('sol','#40466a' if l=='nuit' else '#b07a4c',rough=.45 if l=='nuit' else .7,noise=(6,.3)); bl.obj('sol',box(40,40,.1,0,1,'sol').at(0,0,-.05)); w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; b=w.node_tree.nodes['Background']
    if l=='nuit':
        b.inputs[0].default_value=(.030,.050,.150,1); b.inputs[1].default_value=1.; Wk=c.world(P0_); he=(Wk['head']@np.array([0,0,.3,1]))[:3]
        for q in ((200,'#7f9ff5',(-2.2,2.4,3.2),.6),(180,'#8fb0ff',(2.4,2.0,2.6),.6),(26,'#a9c2ff',(-1.6,-2.2,2.4),.4),(34,'#ffb066',(.9,-1.7,2.3),.25)): bl.light('AREA','l%d'%q[0],q[0],hx(q[1]),bl.look(np.array(q[2],float),he),size=q[3])
        bl.light('POINT','fl',16,hx('#ffa648'),T(0,-.18,2.05),shadow_soft_size=.08)
    else:
        b.inputs[0].default_value=(.20,.12,.08,1); b.inputs[1].default_value=1.
        for q in ((130,'#ffb066',(1.6,-2.4,2.6),.5),(120,'#ff8a3c',(-2.2,1.6,2.0),.6),(60,'#6f9ae8',(2.2,2.0,2.6),.6),(18,'#ffd9b0',(-1.4,-2.2,1.3),.6)): bl.light('AREA','l%d'%q[0],q[0],hx(q[1]),bl.look(np.array(q[2],float),np.array([0,0,1.2])),size=q[3])
        bl.light('POINT','fl',14,hx('#ffa648'),T(0,-.18,2.05),shadow_soft_size=.08)
    c.ex['boug'].matrix_local=bl.MX((c.world(P0_)['head']@T(.0,.03,c.ex['top']-c.off['torso'][2]-c.off['head'][2]+c.ex['gap']))@RZ(-14)) if po!='B' else bl.MX(T(*((c.world(P0_)['head']@np.array([0,.03,.80,1]))[:3]))@RZ(30))
    cam=bl.camera(); q=V[v]; cam.matrix_world=bl.MX(bl.look(q[0],q[1])); cam.data.lens=bl.lens(q[2]); cam.data.dof.use_dof=False; bl.setup(W,H,6,blur=False); bl.render(S_+'ts.exr',1); im=post.grade(post.read(S_+'ts.exr'),out=None,grain=0,bl=.07,th=1.3,sat=1.2,exp=1.05); I.append(im[...,::-1]); print(a,'%.1f s'%(time.time()-t0),flush=True)
cv2.imwrite(S_+sys.argv[1]+'.jpg',np.concatenate(I,1),[1,93])
