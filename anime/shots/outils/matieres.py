"""matieres.py PLAN… : construit chaque plan et liste les objets visibles dont une face utilise une matière absente (rendue en magenta) ; résultat ajouté à out/final/matieres.log"""
import sys,os; L=sys.argv[1:]; sys.path[:0]=['/home/user/anime/eng','/home/user/anime/shots']
if len(L)>1:
    import subprocess
    for p in L: subprocess.run([sys.executable,__file__,p])
    sys.exit()
pl=L[0]; sys.argv=['x',pl,'rien']
import numpy as np, bpy, run, bl
X=run.contexte(pl); P=run.fn(X); bad=[]; tot=0
for o in bpy.data.objects:
    if o.type!='MESH' or not len(o.data.polygons): continue
    tot+=1; S=[s.material for s in o.material_slots]; k=np.zeros(len(o.data.polygons),np.int32); o.data.polygons.foreach_get('material_index',k); u=np.unique(k)
    for j in u:
        m=S[j] if j<len(S) else None
        if m is None: bad.append('%s (case %d vide, %d faces)'%(o.name,j,int((k==j).sum())))
        elif not m.use_nodes or m.node_tree is None or not any(n.type=='OUTPUT_MATERIAL' and n.inputs[0].is_linked for n in m.node_tree.nodes): bad.append('%s (matière %s sans sortie)'%(o.name,m.name))
        else:
            for n in m.node_tree.nodes:
                if n.type=='TEX_IMAGE' and (n.image is None or not (n.image.has_data or os.path.exists(bpy.path.abspath(n.image.filepath)))): bad.append('%s (%s : image absente)'%(o.name,m.name))
r='%s : %d objets ; %s'%(pl,tot,' ; '.join(bad[:12]) or 'rien'); print(r); open('/home/user/anime/out/final/matieres.log','a').write(r+'\n')
