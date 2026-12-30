"""Client ElevenLabs. La clé n'est jamais affichée, copiée ni enregistrée.
Ordre de recherche : variable d'environnement ELEVENLABS_API_KEY, puis fichier .env joint à la conversation ou posé dans le kit,
sinon une valeur factice : si l'environnement a un secret réseau pour api.elevenlabs.io, le proxy met la vraie clé à sa place."""
import os,re,json,glob,urllib.request,urllib.error
RAC=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def _k():
    k=os.environ.get('ELEVENLABS_API_KEY')
    if k: return k
    for f in [RAC+'/.env']+sorted(glob.glob('/root/.claude/uploads/**/*.env',recursive=True)+glob.glob('/root/.claude/uploads/**/.env',recursive=True)):
        if os.path.isfile(f):
            for l in open(f,encoding='utf-8',errors='replace'):
                m=re.match(r'\s*(?:export\s+)?ELEVENLABS_API_KEY\s*=\s*(\S+)',l)
                if m: return m.group(1).strip('"\'')
    return 'cle-ajoutee-par-le-proxy'
def call(path,body=None,timeout=90,raw=False):
    """-> (statut, json ou octets)"""
    d=None if body is None else json.dumps(body).encode(); r=urllib.request.Request(os.environ.get('ELEVENLABS_BASE','https://api.us.elevenlabs.io')+path,data=d,method='GET' if d is None else 'POST'); r.add_unredirected_header('xi-api-key',_k())
    if d: r.add_header('Content-Type','application/json')
    try:
        with urllib.request.urlopen(r,timeout=timeout) as f: b=f.read(); return f.status,(b if raw else json.loads(b))
    except urllib.error.HTTPError as e:
        b=e.read()[:600].decode('utf-8','replace'); return e.code,re.sub(r'sk_[A-Za-z0-9]+','sk_***',b)
if __name__=='__main__':
    s,j=call('/v1/user/subscription'); print('connexion',s,'credits utilises %s / %s'%(j.get('character_count'),j.get('character_limit')) if s==200 else '-> pas de cle valable (voir LISEZ_MOI.md, « La voix »)')
