"""Vraie voix (ElevenLabs eleven_v4) : UNE prise par passage, puis assemblage calé sur le découpage.
  voix_reelle.py apercu            passages, nombre de caractères, coût estimé (aucun appel)
  voix_reelle.py prises --ok       enregistre les passages qui manquent (une seule prise chacun) ; à lancer après l'accord de l'utilisateur
  voix_reelle.py importer DOSSIER  range et contrôle des prises enregistrées ailleurs
  voix_reelle.py construire        -> audio/voix_p1.wav, voix_p2.wav + timeline_p1.json, timeline_p2.json
La clé n'est jamais affichée ni écrite : elapi.py la lit dans l'environnement ou dans le .env joint."""
import sys,os,re,json,base64,time,numpy as np,soundfile as sf
sys.path[:0]=['/home/user/anime/kit/tts','/home/user/anime/kit/scripts','/home/user/anime/shots']
import montage as M, voix as K
from elapi import call
SR=48000; D='/home/user/anime/audio/prises'+os.environ.get('ESSAI','')+'/'; SORTIE='/home/user/anime/audio'+('/essai' if os.environ.get('ESSAI') else '')+'/'
F='[excited, talking fast to a friend] '
PASSAGES=[
('p1','hugo',[('a01',F+"Dans ce monde, chacun naît avec une bougie."),('a02',"Tant qu'elle brûle, t'as un pouvoir."),('a03',"Lui, il soulève des maisons."),('a04',"[amused, talking fast] Elle, c'est la foudre. Elle s'en sert pour le café."),('a05',"[amazed, talking fast] Et lui, c'est Yvon. Il retourne les crêpes. Toutes les crêpes.")]),
('p2','hugo',[('a06',F+"Moi, c'est Plume. Et ma bougie… elle a pas de mèche."),('a07',"[talking fast] J'ai essayé au lance-flammes. Elle a rien senti. [deadpan] Mes sourcils, si."),('a08',"[sincere, talking fast] Personne voulait de moi. Sauf Yvon."),('a09',"[amused] Il parlait des crêpes. Enfin… je croyais.")]),
('p3','hugo',[('b01',F+"Et ici, y a une seule règle. On souffle pas. Jamais."),('b02',"Même sur sa soupe."),('b03',"[deadpan] Le prof de flûte est en prison."),('b04',"[tense, talking fast] Parce que si ta bougie s'éteint… tu deviens une statue de cire."),('b05',"Alors on a tout interdit. Même le vent."),('b06',"[tense, suspenseful] Et ce soir… la girouette a tourné.")]),
('p4','hugo',[('c01',F+"[tense] Un Souffleur. Il éteignait les gens… comme on éteint un couloir."),('k01',"[amazed, talking fast] Le costaud lui a jeté une maison. [deadpan] Il a fait… un pas."),('k02',"[excited, talking fast] Mamie a envoyé toute la foudre du quartier. [stunned] Il a même pas ouvert les yeux."),('c02',"[defiant] Elle est déjà éteinte, monsieur.")]),
('p5','hugo',[('k03',F+"[amazed] Un crêpier contre un Souffleur. Et… il gagnait."),('c03',"[amazed, emotional] Quinze ans… que je la regardais à l'envers."),('c04',"[cheeky] Ben… vous."),('c05',"[confident, provoking] Allez-y. Soufflez."),('c06',"[shouting, triumphant] Retour… de flamme !")]),
('p6','hugo',[('d01',F+"[relieved, warm] Et chaque flamme est rentrée chez elle."),('d02',"[curious, talking fast] Ma bougie avait dix anneaux. Il en reste neuf."),('d03',"Et en dessous… y avait un mot."),('d04',"[reading aloud] Ne retourne jamais cette bougie. Signé, Maman."),('d05',"[embarrassed] Oups.")]),
('yv',os.environ.get('YVON','barbu'),[('y01',"[warm, gruff, fatherly] Quand ça marche pas d'un côté, petit… tu retournes."),('y02',"[shouting, furious] Hé ! Touche pas à mon apprenti !"),('y03',"[tender, out of breath] Petit… tu retournes."),('y04',"[proud, satisfied] Voilà. Cuite des deux côtés.")]),
('so',os.environ.get('SOUFFLEUR','olivier'),[('v01',"[soft, polite, chilling, slow] Bonsoir. … Bonne nuit."),('v02',"[soft, polite, slow] Bonne nuit. … Bonne nuit, madame."),('v03',"[cold, disappointed] Une bougie sans mèche… ça ne sert à rien."),('v04',"[soft, chilling] Bonne nuit."),('v05',"[shocked, trembling] Qui… qui l'a allumée ?")])]
TOUT=M.LIG1+M.LIG2; TXT={i:t for i,_,t,_ in TOUT}; QUI={i:q for i,q,_,_ in TOUT}
nu=lambda t: re.sub(r'\[[^\]]*\]\s*','',t)
for _,_,L in PASSAGES:
    for i,t in L: assert re.sub(r'\W','',nu(t))==re.sub(r'\W','',TXT[i]),(i,nu(t),TXT[i])
assert sorted(i for _,_,L in PASSAGES for i,_ in L)==sorted(TXT)
def apercu():
    n=sum(len('\n\n'.join(t for _,t in L)) for _,_,L in PASSAGES); [print('%s %-9s %4d car.  %s'%(p,v,len('\n\n'.join(t for _,t in L)),' / '.join(i for i,_ in L))) for p,v,L in PASSAGES]; print('total %d caractères envoyés, environ %d crédits (0,44 par caractère)'%(n,round(n*.44)))
def prises():
    os.makedirs(D,exist_ok=True); s,j=call('/v1/user/subscription')
    if s!=200: sys.exit('connexion refusée (%s) : pas de clé valable'%s)
    c0=j['character_count']; print('crédits avant : %d / %d'%(c0,j['character_limit']))
    for n,v,L in PASSAGES:
        f=D+n
        if os.path.exists(f+'.json'): print(n,'déjà fait'); continue
        b=dict(text='\n\n'.join(t for _,t in L),model_id='eleven_v4',language_code='fr')
        if v=='hugo': b['voice_settings']=dict(stability=.5)
        s,j=call('/v1/text-to-speech/%s/with-timestamps?output_format=mp3_44100_192'%K.VOIX.get(v,v),b)
        if s!=200: print(n,'ERREUR',s,str(j)[:200]); break                       # pas de relance automatique : une prise = un paiement
        open(f+'.mp3','wb').write(base64.b64decode(j['audio_base64'])); json.dump(dict(al=j['alignment'],lines=L),open(f+'.json','w'),ensure_ascii=False); print(n,'ok %.1f s'%j['alignment']['character_end_times_seconds'][-1],flush=True)
    s,j=call('/v1/user/subscription'); print('crédits utilisés pour cette prise : %d'%(j['character_count']-c0) if s==200 else '')
def importer(src):
    """range les prises enregistrées ailleurs (src/NOM.mp3 + NOM.json) après contrôle : texte identique, durées cohérentes"""
    import shutil,subprocess; os.makedirs(D,exist_ok=True); bon=True
    for n,v,L in PASSAGES:
        f=src.rstrip('/')+'/'+n
        if not (os.path.exists(f+'.mp3') and os.path.exists(f+'.json')): print(n,'MANQUE'); bon=False; continue
        j=json.load(open(f+'.json')); al=j.get('al') or j.get('alignment') or j; t=''.join(al['characters']); att='\n\n'.join(x for _,x in L); du=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f+'.mp3'],capture_output=True,text=True).stdout or 0); fin=al['character_end_times_seconds'][-1]; nz=lambda x: re.sub(r'\s+',' ',x).strip(); ok=nz(t)==nz(att) and abs(du-fin)<1.5; bon&=ok
        print('%s %-9s %s  %.1f s de son, dernier mot à %.1f s'%(n,v,'ok' if ok else 'DIFFÉRENT DU TEXTE VALIDÉ',du,fin)); shutil.copy(f+'.mp3',D+n+'.mp3'); json.dump(dict(al={k:al[k] for k in ('characters','character_start_times_seconds','character_end_times_seconds')},lines=L),open(D+n+'.json','w'),ensure_ascii=False)
    print('toutes les prises sont bonnes' if bon else 'À VÉRIFIER'); return bon
ECART={('k01','un'):.32,('k01','Il'):.16,('k02','Il'):.16,('k03','Et'):2.86,('k03','il'):.52,('v01','Bonne'):.80,('v02','Bonne'):.55,('c01','Il'):.22,('b06','la'):.40,('c06','de'):.30}   # silence minimal avant un mot, dans une ligne
def construire():
    Q={}
    for n,v,L in PASSAGES:
        a,o,pk=K.lignes(D+n); g=K.gain(a,-16.)
        for k,q in enumerate(o):
            nx=o[k+1]['sa'] if k+1<len(o) else len(a)/SR; c0=max(0.,q['sa']-.05,(o[k-1]['sb'] if k else 0.)); c1=min(nx-.005,q['sb']+.16) if k+1<len(o) else min(len(a)/SR,q['sb']+.20); x=a[int(c0*SR):int(c1*SR)]*g; gl=float(np.clip(K.gain(a[int(q['sa']*SR):int(q['sb']*SR)]*g,-16.)**(.72 if v=='hugo' else .9),.6,2.6)); W=[[w,u-c0,z-c0] for w,u,z in q['words'] if re.sub(r'\W','',w)]
            for j in range(1,len(W)):                                              # silences voulus à l'intérieur d'une ligne
                m=ECART.get((q['line'],re.sub(r'\W','',W[j][0])))
                if m and W[j][1]-W[j-1][2]<m:
                    e=K.rms(x,int(.012*SR)); i0,i1=int(W[j-1][2]*SR),max(int(W[j-1][2]*SR)+2,int(W[j][1]*SR)); c=i0+int(np.argmin(e[i0:i1])); d=m-(W[j][1]-W[j-1][2]); x=np.concatenate([K.fondu(x[:c],.001,.01),np.zeros(int(d*SR)),K.fondu(x[c:],.01,.001)]); W[j:]=[[w,u+d,z+d] for w,u,z in W[j:]]; ECART.pop((q['line'],re.sub(r'\W','',W[j][0])))
            Q[q['line']]=(K.fondu(x*gl,.004,.03),W,q['sa']-c0)
    for part in ('p1','p2'): part_(part,Q)
def part_(part,Q):
    """la voix et la ligne de temps d'une vidéo"""
    t=0; L={}; S=[]; r=float(os.environ.get('PAUSES','1'))
    for i,qui,tx,p in M.PARTIES[part]:
        x,W,a0=Q[i]; t+=p*r; s=t-a0; W=[[w,round(max(t,s+u),3),round(max(t+.04,s+z),3)] for w,u,z in W]; T=[w for w in tx.split() if re.sub(r'\W','',w)]; assert len(T)==len(W),(i,T,W); W=[[w,b,c] for w,(_,b,c) in zip(T,W)]; S.append((s,x)); L[i]=dict(t0=W[0][1],t1=W[-1][2],words=W,sp=qui,text=tx); t=W[-1][2]
    T=t+M.FINS[part]; y=np.zeros(int(T*SR))
    for s,x in S: j=max(0,int(s*SR)); y[j:j+len(x)]+=x[:len(y)-j]
    os.makedirs(SORTIE,exist_ok=True); sf.write(SORTIE+'voix_%s.wav'%part,np.clip(y,-1,1),SR); json.dump(dict(lines=L,total=T),open(SORTIE+'timeline_%s.json'%part,'w'),ensure_ascii=False,indent=0); print('%s : total %.1f s'%(part,T),'(trop court : moins de 61 s)' if T<61 else '')
    for i in L: print('  ',i,'%.2f -> %.2f'%(L[i]['t0'],L[i]['t1']),'%.0f car/s'%(len(re.sub(r'\W','',L[i]['text']))/max(.1,L[i]['t1']-L[i]['t0'])))
if __name__=='__main__':
    m=sys.argv[1] if len(sys.argv)>1 else ''
    if m=='apercu': apercu()
    elif m=='prises': prises() if '--ok' in sys.argv else sys.exit('ajouter --ok, après l\'accord de l\'utilisateur')
    elif m=='construire': construire()
    elif m=='importer': importer(sys.argv[2])
    else: sys.exit(__doc__)
