"""carpe.py : une carpe de lumière qui nage dans l'air (corps, nageoires, voiles) — pouvoir de la fille rousse"""
import math,numpy as np,bpy
import mats,fx
from fx import smoothpts
from geo import *
from mats import hx,M
def corps_mat(name):
    """corps lumineux : tête or blanc, dos orange, taches, ventre nacré ; liseré clair au contour"""
    m=bpy.data.materials.new(name); nt=mats.NT(m); nt.N.remove(nt.N['Principled BSDF']); s=nt.n('SeparateXYZ'); nt.l(nt.n('UVMap',uv_map='UVMap').outputs[0],s.inputs[0]); x,y=s.outputs[0],s.outputs[1]          # x : le long (0 tête, 1 queue), y : tour (0..1, .25 dos)
    no=nt.n('TexNoise'); no.inputs['Scale'].default_value=1.; no.inputs['Detail'].default_value=1.5; cb=nt.n('CombineXYZ'); nt.l(nt.math('MULTIPLY',x,5.2),cb.inputs[0]); nt.l(nt.math('MULTIPLY',y,3.),cb.inputs[1]); nt.l(cb.outputs[0],no.inputs['Vector']); t=nt.math('MULTIPLY',nt.math('SUBTRACT',no.outputs[0],.53),9.,cl=True)
    base=nt.ramp(x,[(0.,hx('#ffc060')),(.20,hx('#ff9a2e')),(.6,hx('#ff7212')),(1.,hx('#f03a06'))]); c=nt.mix(t,base,hx('#e82404')); f=nt.n('LayerWeight'); f.inputs['Blend'].default_value=.42; c=nt.mix(nt.math('POWER',f.outputs['Facing'],2.2),c,hx('#ffd488'))
    e=nt.n('Emission'); nt.l(c,e.inputs[0]); nt.l(nt.math('ADD',.48,nt.math('MULTIPLY',nt.math('POWER',f.outputs['Facing'],2.),1.1)),e.inputs[1]); mats.finish(nt,e.outputs[0],False); m.cycles.emission_sampling='NONE'; return m
def matieres():
    if 'carpeC' not in mats.DEF:
        M('carpeC',corps_mat); M('carpeV',fx.ruban_mat,cols=('#a82404','#ff6410','#ffa03a','#ffd890'),k=(.20,.48,.90),scroll=.6,thr=.30,scale=(5.5,2.2),soft=.22); M('oeilC','#1a0f12',rough=.1,coat=1.,hz=False)
def carpe(centre,t,L=.44,phase=0.,k=1.,taille=1.):
    """maillage de la carpe à l'instant t ; centre(s) : point de la trajectoire à s mètres derrière le nez (tableau) ; k 0..1 : apparition"""
    n=36; u=np.linspace(0,1,n); C=centre(u*L*1.0); tg=np.gradient(C,axis=0); tg=-tg/np.linalg.norm(tg,axis=1,keepdims=True)           # vers l'avant
    up=np.array([0,0,1.])-tg*tg[:,2:3]; up/=np.maximum(.25,np.linalg.norm(up,axis=1,keepdims=True)); sd=np.cross(tg,up); sd/=np.linalg.norm(sd,axis=1,keepdims=True); up=np.cross(sd,tg)
    onde=(.006+.052*u**1.6)*np.sin(2*math.pi*(1.15*u)-phase); C=C+sd*onde[:,None]*k; r=np.interp(u,[0,.03,.10,.22,.36,.55,.78,.93,1.],[.004,.026,.046,.060,.063,.050,.026,.013,.010])*taille*max(k,.02)*(L/.44); a=np.linspace(0,2*math.pi,21); V=C[:,None]+sd[:,None]*(np.cos(a)[None,:,None]*r[:,None,None]*.80)+up[:,None]*(np.sin(a)[None,:,None]*r[:,None,None]*1.16)
    m=len(a); I=np.arange(n-1)[:,None]*m+np.arange(m-1)[None]; q=I.ravel(); T_=np.concatenate([np.stack([q,q+m,q+1],1),np.stack([q+1,q+m,q+m+1],1)]); N=V-C[:,None]; N/=np.maximum(1e-9,np.linalg.norm(N,axis=2,keepdims=True)); UV=np.stack([np.repeat(u[:,None],m,1),np.repeat((a/2/math.pi)[None],n,0)],-1); g=[Mesh(V.reshape(-1,3),N.reshape(-1,3),UV.reshape(-1,2),T_,'carpeC').smooth()]
    P=lambda i: C[i]
    for s in (-1,1):                                                                                                                           # yeux, nageoires de côté
        p=C[3]+sd[3]*s*r[3]*.74+up[3]*r[3]*.35; g.append(sphere(.0085*taille*k,10,'oeilC').at(*p)); b0=C[10]+sd[10]*s*r[10]*.7-up[10]*r[10]*.5; w=np.linspace(0,1,12); bat=.55+.45*math.sin(phase*.8+s); F=b0+(sd[10]*s*(.9-.35*bat)-tg[10]*.75-up[10]*(.25+.5*bat))*(w[:,None]*.115*taille*k); g.append(fx.bande(F,tg[10]*.85+up[10]*.3,(.030+.075*np.sin(w*2.3))*taille*k,'carpeV',1-w**4*.7,1.,5))
    d=slice(8,22); w=np.linspace(0,1,14); g.append(fx.bande(C[d]+up[d]*(r[d]*1.1+.022*np.sin(w*math.pi)*taille*k)[:,None],up[d],(.012+.050*np.sin(w*math.pi)**.8)*taille*k,'carpeV',np.full(14,.95),1.,5))                          # dorsale
    for j,(e,lg) in enumerate(((.50,.30),(-.50,.30),(.16,.24),(-.16,.24))):                                                                      # queue en voiles : elle suit la trajectoire
        w=np.linspace(0,1,22); Q=centre(L+w*lg*.95*k); ph=2*math.pi*(1.15+.95*w)-phase-.35*j; tq=-(np.gradient(Q,axis=0)); tq/=np.maximum(1e-9,np.linalg.norm(tq,axis=1,keepdims=True)); uq=np.array([0,0,1.])-tq*tq[:,2:3]; uq/=np.maximum(.25,np.linalg.norm(uq,axis=1,keepdims=True)); sq=np.cross(tq,uq)
        Q=Q+sq*((.058+.030*w)*np.sin(ph)*k)[:,None]+uq*(e*lg*.62*w**.8*k)[:,None]; g.append(fx.bande(Q,uq+sq*.35*np.sin(ph)[:,None],(.018+.085*np.sin(w*2.6))*taille*k,'carpeV',(1-w**3)*.95,1.,5))
    return join(g)
def trajet(pts,n=400):
    """courbe lisse paramétrée en mètres : pt(s)"""
    A=smoothpts([tuple(p) for p in pts],n); A=np.asarray(A,float); l=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(A,axis=0),axis=1))]); return (lambda s: np.stack([np.interp(s,l,A[:,q]) for q in range(3)],-1)),l[-1]
