"""controle.py PLAN... : bras dans une tête, objet devant un visage (vu par la caméra), visage hors cadre. Une image sur 2."""
import sys,importlib,math,time,json,os; sys.path[:0]=['/home/user/anime/eng','/home/user/anime/shots']
import numpy as np,bpy
from mathutils import Vector
from montage import Ctx
FLOU=('lgA','lgB','lgC','sil','ann','eb','ti','tj','go','cl','et','eclat','etoile','sj','vb','onde','ray','trait','coupe','vort','tor','asp','souf','orv','br','fum','feu','ecl','pf','voile','par_','fumet','arcM','arcS','arcB','arc','air','go','gp','es','ep','eo','e2','e3','g1','g2','cr','pz','reflet','ecl','halo','pan_v','tr','larme','vf','ting')          # effets transparents : signalés à part
def plan(nom):
    import duel
    if nom in dict(duel.DM): return getattr(duel,nom)(duel.XD(nom))
    for m in (('acte4','acte5','acte6','combat3','combat4','acte7','combat5','acte8','combat6','acte9') if nom[0] in 'no' and nom[1:3].isdigit() else ('combat2',) if nom in ('s30','m1','m2','m3','m4','m5') else ('nuit2',) if nom in ['s%d'%k for k in range(31,45)] else ('combat1','nuit1','acte1','acte2','acte3')):   # même table que run.py
        f=getattr(importlib.import_module(m),nom,None)
        if f: return f(Ctx(nom))
def controle(nom,pas=2,P=None):
    P=P if P is not None else plan(nom); sc=bpy.context.scene; B={}; V={}; C=[]; Z={}
    for c,_ in P.faces:
        if c not in C: C.append(c)
    for i in range(0,P.n,pas):
        sc.frame_set(i+1); dg=bpy.context.evaluated_depsgraph_get(); cm=np.array(sc.camera.evaluated_get(dg).matrix_world); cp=cm[:3,3]; lens=sc.camera.data.lens; hv=math.atan(sc.camera.data.sensor_height/2/lens) if sc.camera.data.sensor_fit=='VERTICAL' else math.atan(18/lens)
        for c in C:
            H=np.array(c.ob['head'].evaluated_get(dg).matrix_world); Hi=np.linalg.inv(H); fb=c.facebox; w_,d_,h_,cz=c.facebox
            K=np.linalg.inv(cm); b=[]                                                # cadre du visage à l'écran (pour placer les sous-titres)
            for x in (-.5,.5):
                for z in (-.5,.36):
                    q=K@H@np.array([x*w_,-d_/2,cz+z*h_,1.]); b.append((.5+q[0]/-q[2]/math.tan(hv)/2*16/9,.5-q[1]/-q[2]/math.tan(hv)/2) if q[2]<-.05 else None)
            nn=-H[:3,1]/np.linalg.norm(H[:3,1]); vv=cp-H[:3,3]
            if None not in b and nn@(vv/np.linalg.norm(vv))>.10: b=np.array(b); r=[*b.min(0),*b.max(0)]; (r[3]-r[1]>.05 and r[2]>0 and r[0]<1 and r[3]>0 and r[1]<1) and Z.setdefault(i,[]).append([round(float(q),3) for q in r])
            for d in 'RL':                                                          # bras dans la tête
                F=np.array(c.ob['fore'+d].evaluated_get(dg).matrix_world); G=np.array(c.ob['hand'+d].evaluated_get(dg).matrix_world); pts=[F[:3,3]*(1-u)+G[:3,3]*u for u in (.3,.6,.9)]+[(G@np.array([0,-.01,-.06,1]))[:3],(G@np.array([0,-.01,-.11,1]))[:3]]
                for k,p in enumerate(pts):
                    q=(Hi@np.array([*p,1.]))[:3]
                    if abs(q[0])<w_/2-.01 and abs(q[1])<d_/2-.01 and cz-h_/2+.015<q[2]<cz+h_/2: B.setdefault((c.name,d),set()).add(i)
            n=-H[:3,1]/np.linalg.norm(H[:3,1]); f0=(H@np.array([0,-d_/2,cz,1]))[:3]; v=cp-f0; L=np.linalg.norm(v)
            if n@(v/L)<.30 or L>9: continue
            q=np.linalg.inv(cm)@np.array([*f0,1.]); 
            if q[2]>=0: continue
            ax,ay=math.atan(q[0]/-q[2]),math.atan(q[1]/-q[2])
            if abs(ay)>hv*1.05 or abs(ax)>math.atan(math.tan(hv)*9/16)*1.05: V.setdefault((c.name,'hors cadre'),set()).add(i); continue
            for lab,x,z in (('oeil g',-.22,.02),('oeil d',.22,.02),('bouche',0,-.27)):
                p=(H@np.array([x*w_,-d_/2-.006,cz+z*h_,1]))[:3]; w=p-cp; l=np.linalg.norm(w); w=w/l; o=cp.copy(); rest=l-.035
                for _ in range(8):
                    ok,loc,nr,idx,ob,mx=sc.ray_cast(dg,Vector(o),Vector(w),distance=max(.001,rest))
                    if not ok: break
                    nm=ob.name.split('.')[0]; st=np.linalg.norm(np.array(loc)-o)+.002
                    if nm.startswith(FLOU) or not ob.visible_camera or ob.hide_render: o=o+w*st; rest-=st; continue
                    V.setdefault((c.name,lab+' <- '+nm),set()).add(i); break
    os.makedirs('/home/user/anime/out/visages',exist_ok=True); json.dump(Z,open('/home/user/anime/out/visages/%s.json'%nom,'w')); f=lambda s: ','.join(map(str,sorted(s)))[:150]
    print('== %s (%d images)'%(nom,P.n)); [print('   BRAS DANS LA TÊTE %s %s : %s'%(*k,f(v))) for k,v in B.items()]; [print('   %s %s : %d im. (%s)'%(*k,len(v),f(v))) for k,v in sorted(V.items(),key=lambda x: str(x[0]))]; print('   rien' if not B and not V else '',flush=True)
if __name__=='__main__':
    for s in sys.argv[1:]: t=time.time(); controle(s); print('   %.0f s'%(time.time()-t),flush=True)
