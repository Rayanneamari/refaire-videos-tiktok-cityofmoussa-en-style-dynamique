import sys,ast,builtins,importlib; sys.path[:0]=['/home/user/anime/eng','/home/user/anime/shots']
mod=sys.argv[1]; m=importlib.import_module(mod); T=ast.parse(open('/home/user/anime/shots/%s.py'%mod).read())
for f in [x for x in T.body if isinstance(x,ast.FunctionDef)]:
    loc={n.id for n in ast.walk(f) if isinstance(n,ast.Name) and isinstance(n.ctx,ast.Store)}
    for n in ast.walk(f):
        if isinstance(n,(ast.FunctionDef,ast.Lambda)): a=n.args; loc|={x.arg for x in a.args+a.kwonlyargs+([a.vararg] if a.vararg else [])+([a.kwarg] if a.kwarg else [])}
        if isinstance(n,ast.FunctionDef): loc.add(n.name)
    u=sorted({n.id for n in ast.walk(f) if isinstance(n,ast.Name) and isinstance(n.ctx,ast.Load)}-loc-set(dir(m))-set(dir(builtins)))
    if u: print(mod,f.name,'noms inconnus :',u)
print(mod,'relu')
