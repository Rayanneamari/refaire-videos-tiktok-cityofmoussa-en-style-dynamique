"""ou.py PLAN image[,image…] motif[,motif…] : construit la scène, donne la position monde des objets dont le nom contient un motif et où ils tombent dans l'image (x,y de 0 à 1, y vers le bas), sans rien calculer"""
import sys,os; nom=sys.argv[1]; ks=[int(x) for x in sys.argv[2].split(',')]; mo=sys.argv[3].split(','); sys.argv=['run.py',nom,'rien']; sys.path[:0]=['/home/user/anime/eng','/home/user/anime/shots']
import run,bpy,numpy as np
from bpy_extras.object_utils import world_to_camera_view as wc
P=run.fn(run.contexte(nom)); sc=bpy.context.scene; sc.render.resolution_x=720; sc.render.resolution_y=1280; f0=sc.frame_start
for k in ks:
    sc.frame_set(f0+k); dg=bpy.context.evaluated_depsgraph_get(); cam=sc.camera.evaluated_get(dg); print('image %d (repère %d) caméra %s'%(k,f0+k,np.round(cam.matrix_world.translation,2)))
    for o in sorted(bpy.data.objects,key=lambda o:o.name):
        if any(m in o.name for m in mo) and o.type in('MESH','EMPTY'):
            e=o.evaluated_get(dg); p=e.matrix_world.translation; q=wc(sc,cam,p); b=[e.matrix_world@__import__('mathutils').Vector(c) for c in o.bound_box] if o.type=='MESH' else [p]; Q=[wc(sc,cam,c) for c in b]; print('  %-22s monde %6.2f %6.2f %5.2f | image %.2f %.2f prof %.2f | boîte x %.2f–%.2f y %.2f–%.2f'%(o.name[:22],*p,q[0],1-q[1],q[2],min(a[0] for a in Q),max(a[0] for a in Q),1-max(a[1] for a in Q),1-min(a[1] for a in Q)))
sys.stdout.flush(); os._exit(0)
