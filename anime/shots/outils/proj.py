"""proj.py : projette des points du décor dans l'image (0..1) pour une caméra donnée. from proj import proj ; proj(pos,cible,fov,points)"""
import numpy as np,math
def proj(pos,cib,fov,pts,roll=0.):
    p,c=np.asarray(pos,float),np.asarray(cib,float); f=c-p; f/=np.linalg.norm(f); r=np.cross(f,[0,0,1.]); r/=np.linalg.norm(r); u=np.cross(r,f); a=math.radians(roll); r,u=r*math.cos(a)+u*math.sin(a),u*math.cos(a)-r*math.sin(a); k=1/math.tan(math.radians(fov)/2); o=[]
    for q in pts:
        d=np.asarray(q,float)-p; z=d@f; o.append((round(.5+.5*k*(d@r)/z*16/9,3),round(.5-.5*k*(d@u)/z,3),round(z,2)))
    return o
