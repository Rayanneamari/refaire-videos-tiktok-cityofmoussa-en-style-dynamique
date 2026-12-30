"""Matières Blender : couleur + texture + relief + brume + cire. mat(nom) fabrique la matière à la première demande."""
import bpy,numpy as np,os,sys,math
KIT='/home/user/anime/kit/eng'
sys.path.append(KIT)
DEF={}; TXA={}; _img={}; _made={}
def hx(c):
    if not isinstance(c,str): return tuple(c)
    c=c.lstrip('#'); v=[int(c[i:i+2],16)/255 for i in (0,2,4)]; return tuple(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in v)
def M(name,col,**k): DEF[name]=(col,k)
def Tx(name,arr): TXA[name]=arr
class E:                                   # le kit appelle e.M / e.Tx : on enregistre seulement
    M=staticmethod(M); Tx=staticmethod(Tx); tex=TXA
def clear(): _img.clear(); _made.clear()
def image(name):
    if name in _img: return _img[name]
    a=np.asarray(TXA[name]); h,w=a.shape[:2]; col=a.ndim==3
    im=bpy.data.images.new('tx_'+name,w,h,alpha=False); im.colorspace_settings.name='sRGB' if col else 'Non-Color'
    f=np.ones((h,w,4),np.float32); b=a.astype(np.float32)/255.; f[...,:3]=b if col else b[...,None]; im.pixels.foreach_set(f[::-1].ravel()); im.update(); im.pack(); _img[name]=im; return im
# ---------- groupe « brume » partagé ----------
HZ=dict(col=(.7,.75,.9),sun=(1,.8,.55),dir=(0,1,.1),dens=.01,start=6.,top=30.,k=6.,max=.95)
def haze_group():
    g=bpy.data.node_groups.get('Haze')
    if g: return g
    g=bpy.data.node_groups.new('Haze','ShaderNodeTree'); N=g.nodes; L=g.links
    g.interface.new_socket('S',in_out='INPUT',socket_type='NodeSocketShader'); g.interface.new_socket('S',in_out='OUTPUT',socket_type='NodeSocketShader')
    i=N.new('NodeGroupInput'); o=N.new('NodeGroupOutput'); cd=N.new('ShaderNodeCameraData'); ge=N.new('ShaderNodeNewGeometry'); lp=N.new('ShaderNodeLightPath')
    def mt(op,a,b=None,c=None,cl=False):
        n=N.new('ShaderNodeMath'); n.operation=op; n.use_clamp=cl
        for j,x in enumerate((a,b,c)):
            if x is None: continue
            if isinstance(x,(int,float)): n.inputs[j].default_value=x
            else: L.new(x,n.inputs[j])
        return n
    def val(nm,v): n=N.new('ShaderNodeValue'); n.name=nm; n.outputs[0].default_value=v; return n.outputs[0]
    d=mt('MAXIMUM',mt('SUBTRACT',cd.outputs['View Distance'],val('start',HZ['start'])).outputs[0],0.)
    e=mt('SUBTRACT',1.,mt('EXPONENT',mt('MULTIPLY',mt('MULTIPLY',d.outputs[0],val('dens',HZ['dens'])).outputs[0],-1.).outputs[0]).outputs[0])
    sp=N.new('ShaderNodeSeparateXYZ'); L.new(ge.outputs['Position'],sp.inputs[0])
    hh=mt('EXPONENT',mt('MULTIPLY',mt('DIVIDE',mt('MAXIMUM',sp.outputs[2],0.).outputs[0],val('top',HZ['top'])).outputs[0],-1.).outputs[0])
    f=mt('MULTIPLY',mt('MINIMUM',mt('MULTIPLY',e.outputs[0],hh.outputs[0]).outputs[0],val('max',HZ['max'])).outputs[0],lp.outputs['Is Camera Ray'])
    dv=N.new('ShaderNodeCombineXYZ'); dv.name='dir'
    for j in range(3): dv.inputs[j].default_value=HZ['dir'][j]
    dt=N.new('ShaderNodeVectorMath'); dt.operation='DOT_PRODUCT'; L.new(ge.outputs['Incoming'],dt.inputs[0]); L.new(dv.outputs[0],dt.inputs[1])
    s=mt('POWER',mt('MAXIMUM',mt('MULTIPLY',dt.outputs['Value'],-1.).outputs[0],0.).outputs[0],val('k',HZ['k']))
    mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.name='cols'; mx.inputs[6].default_value=(*HZ['col'],1); mx.inputs[7].default_value=(*HZ['sun'],1); L.new(s.outputs[0],mx.inputs[0])
    em=N.new('ShaderNodeEmission'); L.new(mx.outputs[2],em.inputs[0]); ms=N.new('ShaderNodeMixShader'); L.new(f.outputs[0],ms.inputs[0]); L.new(i.outputs[0],ms.inputs[1]); L.new(em.outputs[0],ms.inputs[2]); L.new(ms.outputs[0],o.inputs[0]); return g
def haze(**k):
    HZ.update(k); g=bpy.data.node_groups.get('Haze')
    if g:
        for n in ('start','dens','top','max','k'): g.nodes[n].outputs[0].default_value=HZ[n]
        for j in range(3): g.nodes['dir'].inputs[j].default_value=HZ['dir'][j]
        g.nodes['cols'].inputs[6].default_value=(*HZ['col'],1); g.nodes['cols'].inputs[7].default_value=(*HZ['sun'],1)
class NT:
    """petit confort pour écrire des nœuds"""
    def __init__(s,m): m.use_nodes=True; s.t=m.node_tree; s.N=s.t.nodes; s.L=s.t.links
    def n(s,k,**p):
        q=s.N.new('ShaderNode'+k)
        for a,b in p.items(): setattr(q,a,b)
        return q
    def l(s,a,b): s.L.new(a,b)
    def math(s,op,a,b=None,c=None,cl=False):
        q=s.n('Math',operation=op,use_clamp=cl)
        for j,x in enumerate((a,b,c)):
            if x is None: continue
            if isinstance(x,(int,float)): q.inputs[j].default_value=x
            else: s.l(x,q.inputs[j])
        return q.outputs[0]
    def mix(s,f,a,b,mode='MIX',cl=False):
        q=s.n('Mix',data_type='RGBA',blend_type=mode,clamp_result=cl)
        for j,x in ((0,f),(6,a),(7,b)):
            if isinstance(x,(int,float)): q.inputs[j].default_value=x
            elif isinstance(x,(tuple,list)): q.inputs[j].default_value=(*x[:3],1)
            else: s.l(x,q.inputs[j])
        return q.outputs[2]
    def ramp(s,f,pts,mode='LINEAR'):
        q=s.n('ValToRGB'); q.color_ramp.interpolation=mode; e=q.color_ramp.elements
        while len(e)<len(pts): e.new(.5)
        for x,(p,c) in zip(e,pts): x.position=p; x.color=(*c[:3],1) if not isinstance(c,(int,float)) else (c,c,c,1)
        s.l(f,q.inputs[0]); return q.outputs[0]
def finish(nt,sh,hz=True):
    o=[n for n in nt.N if n.type=='OUTPUT_MATERIAL']; o=o[0] if o else nt.N.new('ShaderNodeOutputMaterial')
    if hz: g=nt.N.new('ShaderNodeGroup'); g.node_tree=haze_group(); nt.l(sh,g.inputs[0]); sh=g.outputs[0]
    nt.l(sh,o.inputs['Surface'])
WAXC=hx('#f1e2c2')
# ---------- cheveux, barbes, moustaches : fines mèches en relief, couchées le long de chaque mèche ----------
POIL=('hair','hairS','beard','hairM','hairMb'); MECHE=dict(on=os.environ.get('MECHE','1')!='0',k=.70,d=.0065,uvs=(4.4,1.25),gain=1.20,lisse=.12)
def meche_tex(n=1024,seed=7):
    """(relief, couleur) raccordables : des touffes, et dans chaque touffe des mèches fines qui ondulent ; u = autour, v = le long"""
    r=np.random.default_rng(seed); a=np.arange(n)/n; V,U=np.meshgrid(a,a,indexing='ij'); s=lambda k,p: np.sin(2*np.pi*(k*V+p))
    def couche(nb,jit,onde,p):
        w=r.uniform(1-jit,1+jit,nb); e=np.concatenate([[0],np.cumsum(w)/w.sum()]); x=(U+onde*(s(1,p)+.45*s(2,p*1.7+.3)+.25*s(3,p*2.3)))%1.; i=np.clip(np.searchsorted(e,x,side='right')-1,0,nb-1); q=(x-e[i])/(e[i+1]-e[i])*2-1
        am=.80+.20*np.sin(2*np.pi*(r.integers(1,4,nb)[i]*V+r.uniform(0,1,nb)[i])); return np.sqrt(np.clip(1-q*q,0,1))*am,r.uniform(0,1,nb)[i]
    g,tg=couche(8,.45,.016,.1); f1,t1=couche(34,.5,.013,.35); f2,t2=couche(27,.5,.022,.8); f=np.maximum(f1,f2*.93); tf=np.where(f1>=f2*.93,t1,t2)
    h=.42*g**.8+.58*f**.9; h=(h-h.min())/(h.max()-h.min()); cr=(1-f)**1.6*.62+(1-g)**2*.38; lum=1-.09*tf-.05*tg
    c=np.stack([lum*(1-.26*cr),lum*(1-.36*cr),lum*(1-.42*cr)],-1); c=np.where(c<=.0031308,c*12.92,1.055*np.maximum(c,1e-6)**(1/2.4)-.055); return (h*255).astype(np.uint8),(np.clip(c,0,1)*255).astype(np.uint8)
def poil(col,k):
    if 'meche' not in TXA: h,c=meche_tex(); Tx('meche',h); Tx('mecheC',c)
    return tuple(min(1.,x*MECHE['gain']) for x in hx(col)),{**k,'rough':max(.30,k.get('rough',.6)-MECHE['lisse']),'bump':'meche','bump_k':MECHE['k'],'bump_d':MECHE['d'],'uvs':MECHE['uvs'],'tex':'mecheC'}
def mat(name):
    if name in _made: return _made[name]
    if name not in DEF: print('MATIÈRE INCONNUE',name); DEF[name]=('#ff00ff',{})
    col,k=DEF[name]
    if MECHE['on'] and (name in POIL or name.startswith('hr_')): col,k=poil(col,k)
    if callable(col): m=col(name,**k); _made[name]=m; return m
    m=bpy.data.materials.new(name); nt=NT(m); b=nt.N['Principled BSDF']; I=b.inputs; g=k.get
    I['Roughness'].default_value=g('rough',.6); I['Metallic'].default_value=g('metal',0.); I['Coat Weight'].default_value=min(1,g('coat',0.)); I['Coat Roughness'].default_value=g('coatr',.12)
    if g('sheen'): I['Sheen Weight'].default_value=g('sheen'); I['Sheen Roughness'].default_value=.45; I['Sheen Tint'].default_value=(*hx(g('sheenc','#ffffff')),1)
    if g('spec') is not None: I['Specular IOR Level'].default_value=g('spec')
    at=nt.n('Attribute',attribute_name='Col').outputs[0]; c=nt.mix(1.,hx(col),at,'MULTIPLY')
    uv=None
    if g('tex') or (g('bump') in TXA if isinstance(g('bump'),str) else False):
        uv=nt.n('Mapping'); u=g('uvs',1.); u=(u,u) if isinstance(u,(int,float)) else u; uv.inputs['Scale'].default_value=(u[0],u[1],1); nt.l(nt.n('UVMap',uv_map='UVMap').outputs[0],uv.inputs[0])
    if g('tex'): t=nt.n('TexImage',image=image(g('tex'))); nt.l(uv.outputs[0],t.inputs[0]); c=nt.mix(1.,c,t.outputs[0],'MULTIPLY')
    ob=nt.n('TexCoord').outputs['Object'] if (g('vary') or g('noise') or g('grime')) else None
    if g('vary'):                          # variations douces de couleur
        no=nt.n('TexNoise'); no.inputs['Scale'].default_value=g('varys',1.3); no.inputs['Detail'].default_value=3; nt.l(ob,no.inputs['Vector']); v=g('vary'); c=nt.mix(1.,c,nt.ramp(no.outputs[0],[(.3,1-v),(.7,1+v*.6)]),'MULTIPLY')
    nrm=None
    if isinstance(g('bump'),str) and g('bump') in TXA:
        t=nt.n('TexImage',image=image(g('bump'))); nt.l(uv.outputs[0],t.inputs[0]); bu=nt.n('Bump'); bu.inputs['Strength'].default_value=min(1,g('bump_k',.5)); bu.inputs['Distance'].default_value=g('bump_d',.02); nt.l(t.outputs[0],bu.inputs['Height']); nrm=bu.outputs[0]
    if g('noise'):
        sc,st=g('noise')[:2]; no=nt.n('TexNoise'); no.inputs['Scale'].default_value=sc; no.inputs['Detail'].default_value=3; nt.l(ob,no.inputs['Vector']); bu=nt.n('Bump'); bu.inputs['Strength'].default_value=st; bu.inputs['Distance'].default_value=.02; nt.l(no.outputs[0],bu.inputs['Height'])
        if nrm: nt.l(nrm,bu.inputs['Normal'])
        nrm=bu.outputs[0]
    if nrm: nt.l(nrm,I['Normal'])
    if g('wax'):                           # la cire gagne de haut en bas : attributs d'objet wax (0..1), waxz (haut), waxh (hauteur)
        ge=nt.n('NewGeometry'); z=nt.n('SeparateXYZ'); nt.l(ge.outputs['Position'],z.inputs[0]); A=lambda n: nt.n('Attribute',attribute_type='OBJECT',attribute_name=n).outputs['Fac']
        w=A('wax'); f=nt.math('DIVIDE',nt.math('SUBTRACT',nt.math('SUBTRACT',A('waxz'),z.outputs[2]),0.),nt.math('MAXIMUM',A('waxh'),.01)); f=nt.math('MULTIPLY',nt.math('MULTIPLY',nt.math('SUBTRACT',nt.math('MULTIPLY',w,1.15),f),9.,cl=True),nt.math('GREATER_THAN',w,.0005))
        c=nt.mix(f,c,WAXC); r=nt.n('Mix'); r.data_type='FLOAT'; nt.l(f,r.inputs[0]); r.inputs[2].default_value=g('rough',.6); r.inputs[3].default_value=.32; nt.l(r.outputs[0],I['Roughness'])
        me=nt.n('Mix'); me.data_type='FLOAT'; nt.l(f,me.inputs[0]); me.inputs[2].default_value=g('metal',0.); me.inputs[3].default_value=0; nt.l(me.outputs[0],I['Metallic'])
    nt.l(c,I['Base Color'])
    if g('trans'): I['Transmission Weight'].default_value=g('trans'); I['IOR'].default_value=g('ior',1.15)
    if g('sss'): I['Subsurface Weight'].default_value=g('sss'); I['Subsurface Radius'].default_value=(1,.35,.18); I['Subsurface Scale'].default_value=g('sssr',.06)
    if g('emi') or g('emi_k'): I['Emission Color'].default_value=(*hx(g('emi',col)),1); I['Emission Strength'].default_value=g('emi_k',1.)
    finish(nt,b.outputs[0],g('hz',True)); m.cycles.emission_sampling='FRONT' if g('light') else 'NONE'; _made[name]=m; return m
class MATS:
    def __getitem__(s,k): return mat(k)
MT=MATS()
