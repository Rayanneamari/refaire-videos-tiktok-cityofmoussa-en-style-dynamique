import sys,time,math,random; sys.path.insert(0,'/home/user/anime/eng')
import numpy as np,bpy; import geo as G; from geo import *; import bl
W,H,SPP=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]); random.seed(3)
sc=bl.reset(); t=time.time()
def mat(n,c,r=.6,m=0,coat=0,bump=0,sc_=30):
    M=bpy.data.materials.new(n); M.use_nodes=True; b=M.node_tree.nodes['Principled BSDF']; nt=M.node_tree
    b.inputs['Roughness'].default_value=r; b.inputs['Metallic'].default_value=m; b.inputs['Coat Weight'].default_value=coat
    at=nt.nodes.new('ShaderNodeAttribute'); at.attribute_name='Col'; mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1; mx.inputs[6].default_value=(*c,1); nt.links.new(at.outputs[0],mx.inputs[7]); nt.links.new(mx.outputs[2],b.inputs['Base Color'])
    if bump:
        no=nt.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=sc_; bu=nt.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=bump; tc=nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Object'],no.inputs['Vector']); nt.links.new(no.outputs[0],bu.inputs['Height']); nt.links.new(bu.outputs[0],b.inputs['Normal'])
    return M
MT={}
for i,c in enumerate([(.8,.45,.2),(.2,.5,.42),(.75,.2,.18),(.85,.7,.45),(.3,.35,.6)]): MT['w%d'%i]=mat('w%d'%i,c,.7,bump=.2)
MT.update(wood=mat('wood',(.25,.12,.05),.5,coat=.3,bump=.4),win=mat('win',(.9,.8,.5),.1),stone=mat('stone',(.45,.42,.38),.8,bump=.5),red=mat('red',(.5,.02,.03),.45,coat=.2),skin=mat('skin',(.75,.42,.25),.45),gold=mat('gold',(1,.65,.2),.25,1),hair=mat('hair',(.05,.03,.02),.5))
def house(w):
    P=[box(4,4,9,.06,3,w).at(0,0,4.5)]
    for f in range(3):
        for x in (-1.1,1.1): P+=[box(.9,.2,1.4,.04,2,'wood').at(x,-2.05,1.9+f*2.6),box(.7,.1,1.2,.02,2,'win').at(x,-2.12,1.9+f*2.6),box(1.1,.4,.1,.02,2,'stone').at(x,-2.2,1.1+f*2.6)]
    for i in range(16):
        for j in range(12): c=random.uniform(.8,1.15); P.append(box(.36,.4,.07,.02,2,'w2').col((c,c,c)).rx(-50).at(-2+j*.37,-2.2+i*.14,9.1+i*.2))
    return join(P)
ME=[bl.to_mesh(house('w%d'%i),'house%d'%i,MT) for i in range(5)]
for i in range(60):
    s=-1 if i%2 else 1; bl.obj('h%d'%i,ME[i%5],M=T(s*6,i*2.2,0)@RZ(90*s)@S(1,1,random.uniform(.8,1.3)))
cob=box(.43,.43,.2,.08,3,'stone'); C=[]
for i in range(4000): c=random.uniform(.75,1.2); C.append(cob.col((c,c,c)).xf(T((i%20-10)*.45+random.uniform(-.03,.03),(i//20)*.45-6,random.uniform(-.03,.02))@RZ(random.uniform(-5,5))))
g=join(C); print('pavés',len(g.v)); bl.obj('cob',bl.to_mesh(g,'cob',MT))
H_=[box(1,.5,1,.06,3,'red').at(0,0,1.5),box(.62,.6,.6,.08,3,'skin').at(0,0,2.35)]+[box(.45,.5,1,.06,3,'red').at(x,0,1.5) for x in (-.75,.75)]+[box(.47,.5,1,.05,3,'wood').at(x,0,.5) for x in (-.25,.25)]+[box(.07,.05,.07,.02,2,'gold').at((-1)**i*.12,-.27,1.2+.14*(i//2)) for i in range(10)]
for i in range(160):
    a=random.uniform(0,6.28); u=random.uniform(.1,1); H_.append(sphere(.09,16,'hair').at(.33*math.cos(a)*math.sqrt(1-u*u*.6),.32*math.sin(a)*math.sqrt(1-u*u*.6),2.55+.22*u))
bl.obj('hero',bl.to_mesh(join(H_),'hero',MT))
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; bg=w.node_tree.nodes['Background']; bg.inputs[0].default_value=(.35,.55,.95,1); bg.inputs[1].default_value=.9
s=bpy.data.lights.new('sun','SUN'); s.energy=4; s.angle=.03; s.color=(1,.85,.65); so=bpy.data.objects.new('sun',s); so.rotation_euler=(math.radians(50),0,math.radians(35)); sc.collection.objects.link(so)
c=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',c); sc.collection.objects.link(co); sc.camera=co; c.sensor_fit='VERTICAL'; c.sensor_height=36; c.lens=30
co.location=(.6,-5.5,1.4); co.rotation_euler=(math.radians(92),0,math.radians(6)); c.dof.use_dof=True; c.dof.focus_distance=5.4; c.dof.aperture_fstop=1.8
co.keyframe_insert('location',frame=1); co.location=(-.6,-4.5,1.6); co.keyframe_insert('location',frame=20)
print('build',round(time.time()-t,1),flush=True)
sc.render.engine='CYCLES'; cy=sc.cycles; cy.device='CPU'; cy.samples=SPP; cy.use_adaptive_sampling=False; cy.use_denoising=True; cy.denoiser='OPENIMAGEDENOISE'
cy.max_bounces=4; cy.diffuse_bounces=2; cy.glossy_bounces=2; cy.transmission_bounces=2; cy.caustics_reflective=False; cy.caustics_refractive=False; cy.sample_clamp_indirect=4
cy.denoising_prefilter='FAST'; cy.denoising_quality='BALANCED'
sc.render.use_persistent_data=True; sc.render.use_motion_blur=True; sc.render.motion_blur_shutter=.5
sc.render.resolution_x=W; sc.render.resolution_y=H; sc.render.resolution_percentage=100; sc.view_settings.view_transform='AgX'
sc.render.image_settings.file_format='PNG'
for f in (5,6):
    t=time.time(); sc.frame_set(f); sc.render.filepath='/home/user/anime/tests/b_%d_%d_%d.png'%(W,SPP,f); bpy.ops.render.render(write_still=True); print('frame',f,'%.1f s'%(time.time()-t),flush=True)
