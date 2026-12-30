import bpy,math,random,time,sys
from mathutils import Vector
W,H,SPP=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3])
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene; random.seed(3)
def mat(n,c,r=.6,m=0,coat=0,bump=0):
    M=bpy.data.materials.new(n); M.use_nodes=True; b=M.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=r; b.inputs['Metallic'].default_value=m; b.inputs['Coat Weight'].default_value=coat
    if bump:
        nt=M.node_tree; no=nt.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=30; bu=nt.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=bump; nt.links.new(no.outputs[0],bu.inputs['Height']); nt.links.new(bu.outputs[0],b.inputs['Normal'])
    return M
def box(n,s,p,m,bev=.03,par=None):
    bpy.ops.mesh.primitive_cube_add(size=1,location=p); o=bpy.context.object; o.name=n; o.scale=s; bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    if bev: b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=3
    o.data.materials.append(m)
    for f in o.data.polygons: f.use_smooth=True
    return o
cols=[mat('w%d'%i,c,.7,bump=.2) for i,c in enumerate([(.8,.45,.2),(.2,.5,.42),(.75,.2,.18),(.85,.7,.45),(.3,.35,.6)])]
wood=mat('wood',(.25,.12,.05),.5,coat=.3,bump=.4); win=mat('win',(.9,.8,.5),.1); stone=mat('stone',(.45,.42,.38),.8,bump=.5); red=mat('red',(.5,.02,.03),.45,coat=.2); skin=mat('skin',(.75,.42,.25),.45); gold=mat('gold',(1,.65,.2),.25,1)
t=time.time()
# maison
col=bpy.data.collections.new('house'); 
parts=[]
parts.append(box('body',(4,4,9),(0,0,4.5),cols[0],.05))
for f in range(3):
    for x in (-1.1,1.1):
        parts.append(box('fr',(.9,.2,1.4),(x,-2.05,1.9+f*2.6),wood,.03)); parts.append(box('gl',(.7,.1,1.2),(x,-2.12,1.9+f*2.6),win,.01)); parts.append(box('sill',(1.1,.4,.1),(x,-2.2,1.1+f*2.6),stone,.02))
for i in range(12):
    parts.append(box('tile',(4.6,.5,.1),(0,-2.2+i*.2,9.1+i*.28),cols[2],.03))
for o in parts:
    for c in o.users_collection: c.objects.unlink(o)
    col.objects.link(o)
for i in range(60):
    e=bpy.data.objects.new('h%d'%i,None); e.instance_type='COLLECTION'; e.instance_collection=col; sc.collection.objects.link(e)
    s=-1 if i%2 else 1; e.location=(s*6,i*2.2,0); e.rotation_euler=(0,0,s*math.pi/2); e.scale=(1,1,random.uniform(.8,1.3))
cob=box('cob',(.42,.42,.2),(0,-500,0),stone,.08)
for i in range(4000):
    o=bpy.data.objects.new('c%d'%i,cob.data); sc.collection.objects.link(o); m=o.modifiers
    o.location=((i%20-10)*.45+random.uniform(-.03,.03),(i//20)*.45-6,random.uniform(-.03,.02)); o.rotation_euler=(0,0,random.uniform(-.1,.1))
# heros
hero=[box('torso',(1,.5,1),(0,0,1.5),red,.06),box('head',(.62,.6,.6),(0,0,2.35),skin,.08),box('armL',(.45,.5,1),(-.75,0,1.5),red,.06),box('armR',(.45,.5,1),(.75,0,1.5),red,.06),box('legL',(.47,.5,1),(-.25,0,.5),wood,.05),box('legR',(.47,.5,1),(.25,0,.5),wood,.05)]
for i in range(10): hero.append(box('btn',(.07,.05,.07),((-1)**i*.12,-.27,1.2+.14*(i//2)),gold,.02))
for i in range(160):
    a=random.uniform(0,6.28); u=random.uniform(.1,1); bpy.ops.mesh.primitive_uv_sphere_add(segments=16,ring_count=8,radius=.09,location=(.33*math.cos(a)*math.sqrt(1-u*u*.6),.32*math.sin(a)*math.sqrt(1-u*u*.6),2.55+.22*u)); o=bpy.context.object; o.data.materials.append(wood); [setattr(p,'use_smooth',True) for p in o.data.polygons]
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; bg=w.node_tree.nodes['Background']; bg.inputs[0].default_value=(.35,.55,.95,1); bg.inputs[1].default_value=.9
s=bpy.data.lights.new('sun','SUN'); s.energy=4; s.angle=.03; s.color=(1,.85,.65); so=bpy.data.objects.new('sun',s); so.rotation_euler=(math.radians(50),0,math.radians(35)); sc.collection.objects.link(so)
c=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',c); sc.collection.objects.link(co); sc.camera=co; c.lens=28; c.sensor_fit='VERTICAL'; c.sensor_height=36
co.location=(.6,-5.5,1.4); co.rotation_euler=(math.radians(92),0,math.radians(6)); c.dof.use_dof=True; c.dof.focus_distance=5.4; c.dof.aperture_fstop=1.8
co.keyframe_insert('location',frame=1); co.location=(-.6,-4.5,1.6); co.keyframe_insert('location',frame=20)
print('build',round(time.time()-t,1))
sc.render.engine='CYCLES'; cy=sc.cycles; cy.device='CPU'; cy.samples=SPP; cy.use_adaptive_sampling=False; cy.use_denoising=True; cy.denoiser='OPENIMAGEDENOISE'
cy.max_bounces=4; cy.diffuse_bounces=2; cy.glossy_bounces=2; cy.transmission_bounces=2; cy.caustics_reflective=False; cy.caustics_refractive=False; cy.sample_clamp_indirect=4
try: cy.denoising_prefilter='FAST'; cy.denoising_quality='BALANCED'
except Exception as x: print(x)
sc.render.use_persistent_data=True; sc.render.use_motion_blur=True; sc.render.motion_blur_shutter=.5
sc.render.resolution_x=W; sc.render.resolution_y=H; sc.render.resolution_percentage=100; sc.view_settings.view_transform='AgX'
sc.render.image_settings.file_format='PNG'
for f in (5,6,7,8):
    t=time.time(); sc.frame_set(f); sc.render.filepath='/home/user/anime/tests/b_%d_%d_%d.png'%(W,SPP,f); bpy.ops.render.render(write_still=True); print('frame',f,'%.1f s'%(time.time()-t),flush=True)
