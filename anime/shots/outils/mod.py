"""mod.py : corrections sûres. from mod import fonc ; fonc('acte8.py','o19',[(ancien,nouveau),…]) : chaque ancien texte doit exister une seule fois dans la fonction ; vérifie la syntaxe, écriture atomique"""
import os,ast
S='/home/user/anime/shots/'
def fonc(f,nom,L):
    p=S+f if not f.startswith('/') else f; s=open(p).read(); import re; m=re.search(r'^def %s\('%nom,s,re.M); i=m.start(); j=s.find('\ndef ',i+5); j=len(s) if j<0 else j; q=s[i:j]
    for a,b in L: assert q.count(a)==1,(nom,a[:80],q.count(a)); q=q.replace(a,b)
    s=s[:i]+q+s[j:]; ast.parse(s); open(p+'.t','w').write(s); os.replace(p+'.t',p); print(nom,'ok',len(L))
def fich(f,L):
    p=S+f if not f.startswith('/') else f; s=open(p).read()
    for a,b in L: assert s.count(a)==1,(f,a[:80],s.count(a)); s=s.replace(a,b)
    ast.parse(s) if p.endswith('.py') else None; open(p+'.t','w').write(s); os.replace(p+'.t',p); print(f,'ok',len(L))
