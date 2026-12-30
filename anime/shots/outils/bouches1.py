"""bouches1.py p4 : bouches ouvertes sur UNE seule image isolée (mot trop court), plan par plan"""
import os,sys; os.environ['PARTIE']=sys.argv[1]; sys.path[:0]=['/home/user/anime/shots','/home/user/anime/eng']; os.chdir('/home/user/anime/shots')
part=sys.argv[1]; sys.argv=['x','rien']
import json,re,ast
src=open('/home/user/anime/eng/jeu.py').read()
import importlib.util,math
# seulement syllabes et Voix, sans Blender
ns={'math':math,'re':re}
import textwrap
i=src.index('class Voix:'); j=src.index('def mots_auto'); 
k=src.index('def syllabes'); 
head=src[k:i]
exec('import numpy as np,math,re\n'+src[max(0,src.rfind('\nVOY',0,k)):k] if False else 'import numpy as np,math,re',ns)
pre=src[:i]; pre='\n'.join(l for l in pre.split('\n') if not re.match(r'\s*(import|from|sys\.path)',l))
exec(pre,ns); exec(src[i:j],ns)
from montage import decoupage
T,PL=decoupage(part); FPS=30
L=T['lines'] if isinstance(T,dict) else json.load(open('/home/user/anime/audio/timeline_%s.json'%part))['lines']
n=0
for cle,q in (L.items() if isinstance(L,dict) else enumerate(L)):
    W=[tuple(x) for x in q['words']]
    v=ns['Voix'](W)
    for nom,s,e in PL:
        N=round((e-s)*FPS); et=[]
        for f in range(N):
            m=v(s+f/FPS); et.append(None if m is None else (m['mouth'],m.get('mo',0)))
        for f in range(1,N-1):
            if et[f] and et[f][0]!='line' and (et[f][1] or 0)>=.3 and et[f-1] is None and et[f+1] is None:
                t=s+f/FPS+.035; w=[x for x in W if x[1]<=t<x[2]]; n+=1; print(part,nom,'image',f,'t=%.2f'%(s+f/FPS),et[f],w,cle,q.get('who') or q.get('perso') or '')
print(n,'bouches d\'une seule image')
