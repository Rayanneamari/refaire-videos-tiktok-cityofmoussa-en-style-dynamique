"""Pont geo.py (maillages numpy) -> Blender Cycles : objets, animation image par image, rendu."""
import bpy,numpy as np,math,random,os,time
from mathutils import Matrix,Quaternion
import geo as G
from mats import MT,mat
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True); import mats; mats.clear(); _me.clear(); A.new(); return bpy.context.scene
_me={}
def mesh(name,m=None):
    """geo.Mesh -> bpy Mesh (gardé en mémoire sous ce nom)"""
    if name in _me: return _me[name]
    if callable(m): m=m()
    me=bpy.data.meshes.new(name); nv,nt=len(m.v),len(m.t)
    me.vertices.add(nv); me.vertices.foreach_set('co',np.asarray(m.v,np.float32).ravel())
    me.loops.add(nt*3); me.loops.foreach_set('vertex_index',m.t.astype(np.int32).ravel())
    me.polygons.add(nt); me.polygons.foreach_set('loop_start',np.arange(0,nt*3,3,dtype=np.int32))
    me.polygons.foreach_set('material_index',m.s.astype(np.int32)); me.polygons.foreach_set('use_smooth',np.ones(nt,bool))
    uv=me.uv_layers.new(name='UVMap'); uv.data.foreach_set('uv',m.uv[m.t.ravel()].astype(np.float32).ravel())
    ca=me.color_attributes.new('Col','FLOAT_COLOR','POINT'); ca.data.foreach_set('color',np.concatenate([m.c,np.ones((nv,1),np.float32)],1).astype(np.float32).ravel())
    for k in m.mats: me.materials.append(mat(k))
    me.update(); me.normals_split_custom_set_from_vertices(m.n.astype(np.float64)); _me[name]=me; return me
def MX(M): return Matrix(np.asarray(M,float).tolist())
def obj(name,me=None,par=None,M=None,col=None):
    if isinstance(me,G.Mesh): me=mesh(name,me)
    o=bpy.data.objects.new(name,me); (col or bpy.context.scene.collection).objects.link(o)
    if par: o.parent=par
    if M is not None: o.matrix_local=MX(M)
    return o
class Anim:
    """toutes les courbes d'un plan dans une seule action (API 5.x : couches, bandes, sacs de canaux)"""
    def new(s): s.act=None
    def bag(s,idb,typ='OBJECT'):
        if s.act is None: s.act=bpy.data.actions.new('plan'); s.strip=s.act.layers.new('L').strips.new(type='KEYFRAME')
        if not idb.animation_data: idb.animation_data_create()
        ad=idb.animation_data
        if ad.action is None: sl=s.act.slots.new(id_type=typ,name=idb.name); ad.action=s.act; ad.action_slot=sl
        return s.strip.channelbag(ad.action_slot,ensure=True)
    def curve(s,idb,path,vals,f0=1,index=0,typ='OBJECT',step=1,const=False):
        v=np.asarray(vals,np.float32); n=len(v); fs=s.bag(idb,typ).fcurves; old=fs.find(path,index=index); fs.remove(old) if old else None; fc=fs.new(path,index=index); fc.keyframe_points.add(n); co=np.empty(2*n,np.float32); co[0::2]=f0+np.arange(n)*step; co[1::2]=v
        fc.keyframe_points.foreach_set('co',co); fc.keyframe_points.foreach_set('interpolation',np.full(n,0 if const else 1,np.int32)); fc.update(); return fc
    def mats(s,o,Ms,f0=1,scale=True):
        """suite de matrices locales 4x4 (une par image)"""
        Ms=np.asarray(Ms,float); L=[];Q=[];Sc=[]; q0=None
        for M in Ms:
            l,q,sc=MX(M).decompose()
            if q0 is not None and q.dot(q0)<0: q.negate()
            q0=q; L.append(tuple(l)); Q.append(tuple(q)); Sc.append(tuple(sc))
        L,Q,Sc=np.array(L),np.array(Q),np.array(Sc); o.rotation_mode='QUATERNION'
        o.location=L[0]; o.rotation_quaternion=Q[0]; o.scale=Sc[0]
        for path,V in (('location',L),('rotation_quaternion',Q),('scale',Sc)):
            if np.ptp(V,axis=0).max()<1e-6:
                if o.animation_data and o.animation_data.action:
                    fs=s.bag(o).fcurves; [fs.remove(q) for q in [fs.find(path,index=i) for i in range(V.shape[1])] if q]
                continue
            for i in range(V.shape[1]): s.curve(o,path,V[:,i],f0,i)
    def hide(s,o,vis,f0=1):
        v=1.-np.asarray(vis,float); s.curve(o,'hide_render',v,f0,const=True); o.hide_render=bool(v[0])
    def prop(s,o,name,vals,f0=1): o[name]=float(vals[0]); s.curve(o,'["%s"]'%name,vals,f0)
A=Anim(); A.new()
def morph(o,Vs,f0=1):
    """maillage déformé image par image : clés de forme absolues, une par image (flou de mouvement compris)"""
    n=len(Vs); o.shape_key_add(name='b',from_mix=False); sk=o.data.shape_keys; sk.use_relative=False
    for i in range(n):
        kb=o.shape_key_add(name='f%d'%i,from_mix=False); kb.interpolation='KEY_LINEAR'; kb.data.foreach_set('co',np.asarray(Vs[i],np.float32).ravel())
    fr=np.array([k.frame for k in sk.key_blocks][1:],float); A.curve(sk,'eval_time',fr,f0,typ='KEY')
def look(p,t,roll=0.):
    """matrice caméra : à p, regarde t, roulis en degrés"""
    p=np.asarray(p,float); f=np.asarray(t,float)-p; f/=np.linalg.norm(f); up=np.array([0,0,1.]); 
    if abs(f@up)>.9995: up=np.array([0,1.,0])
    r=np.cross(f,up); r/=np.linalg.norm(r); u=np.cross(r,f); a=math.radians(roll); r2=r*math.cos(a)+u*math.sin(a); u2=-r*math.sin(a)+u*math.cos(a); m=np.eye(4); m[:3,0]=r2;m[:3,1]=u2;m[:3,2]=-f;m[:3,3]=p; return m
def camera(name='cam'):
    c=bpy.data.cameras.new(name); o=bpy.data.objects.new(name,c); sc=bpy.context.scene; sc.collection.objects.link(o); sc.camera=o; c.sensor_fit='VERTICAL'; c.sensor_height=36; c.clip_start=.02; c.clip_end=6000; c.dof.aperture_blades=0; return o
def lens(fov): return 18/math.tan(math.radians(fov)/2)
def light(kind,name,energy,color=(1,1,1),M=None,**k):
    l=bpy.data.lights.new(name,kind); l.energy=energy; l.color=color[:3]
    for a,b in k.items(): setattr(l,a,b)
    return obj(name,l,M=M)
def setup(W=864,H=1536,spp=5,blur=True,persist=True,threads=0):
    """à la qualité finale (W>=700), chaque image repart de zéro : les données gardées d'une image à l'autre abîment parfois des objets pendant 1 à 3 images (jambes noires, n18 images 7-8) ; coût : +0,5 s par image"""
    sc=bpy.context.scene; r=sc.render; r.engine='CYCLES'; c=sc.cycles; c.device='CPU'; c.samples=spp; c.use_adaptive_sampling=False; c.use_denoising=spp<200; c.denoiser='OPENIMAGEDENOISE'; c.denoising_prefilter='ACCURATE' if W>=700 else 'FAST'; c.denoising_quality='HIGH' if W>=700 else 'BALANCED'; c.denoising_input_passes='RGB_ALBEDO_NORMAL'
    c.max_bounces=5; c.diffuse_bounces=2; c.glossy_bounces=2; c.transmission_bounces=3; c.transparent_max_bounces=16; c.min_transparent_bounces=int(__import__('os').environ.get('TMIN','0')); c.volume_bounces=0; c.caustics_reflective=False; c.caustics_refractive=False; c.sample_clamp_indirect=3; c.sample_clamp_direct=0; c.blur_glossy=.5; c.use_light_tree=False; c.debug_bvh_time_steps=2; c.pixel_filter_type='BLACKMAN_HARRIS'; c.filter_width=1.5
    r.use_persistent_data=persist and W<700; r.use_motion_blur=blur; r.motion_blur_shutter=.5; r.resolution_x=W; r.resolution_y=H; r.resolution_percentage=100; r.fps=30; r.film_transparent=False
    if threads: r.threads_mode='FIXED'; r.threads=threads
    r.image_settings.file_format='OPEN_EXR'; r.image_settings.color_mode='RGB'; r.image_settings.color_depth='16'; r.image_settings.exr_codec='ZIP'; r.use_compositing=False; r.use_sequencer=False; sc.view_settings.view_transform='Raw'; return sc
def render(path,f=None):
    sc=bpy.context.scene
    if f is not None: sc.frame_set(f)
    t=time.time(); sc.render.filepath=path; bpy.ops.render.render(write_still=True); return time.time()-t
