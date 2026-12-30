"""Voix de l'épisode 2 (parties p3 et p4) : une seule prise par passage.
  voix_ep2.py apercu            passages, caractères, crédits estimés
  voix_ep2.py demande           écrit retour_de_flamme/voix_a_enregistrer_ep2.json (la liste des passages à enregistrer)
  voix_ep2.py verifie_textes    compare le découpage et le texte enregistré
  voix_ep2.py importer DOSSIER  range et contrôle les prises (NOM.mp3 + NOM.json)
  voix_ep2.py construire        -> voix_p3.wav, voix_p4.wav, timeline_p3.json, timeline_p4.json, extra/*.wav"""
import sys,re,json,hashlib
V=dict(hugo='3Tp5mYhT9wrfnry9pzvV',barbu='z7CsRcSt1mjWPk2rlNTR',olivier='GFj5Qf6cNQ3Lgp8VKBwc',philippine='Yx2a8qp2EqI9c5i8MzBo',natasha='2oMnSKxLeHBxE0KdeHJD',gronk='Pu9MMuPx0BqjFaVxHf8W')   # Suie : Philippine (actrice de dessin animé) ; la dixième : Natasha (douce, brisée) ; bâillement et éternuements : Gronk
F='[excited, talking fast to a friend] '
PASSAGES=[
('q1','hugo',[('e01',F+"Maman m'avait écrit : ne retourne jamais cette bougie."),('e02',"[guilty] Je l'ai retournée."),('e03',"[nervous, hurried] Je l'ai vite remise à l'envers."),('e04',"[deadpan] Trop tard."),('e05',"[tense, fast] Dix Souffleurs. S'ils éteignent ta bougie, t'es une statue.")]),
('q2','hugo',[('e06',F+"Deux cents personnes. Douze chaises."),('e07',"[amazed, fast] Elle, c'est Suie. Elle brûle sa bougie par les deux bouts."),('e08',"[tense, fast] Un bâillement, ça s'attrape. Et bâiller… c'est souffler."),('e09',"[yawning] J'ai bâillé aussi. [cheeky, fast] Mais une bougie à l'envers, ça s'éteint pas."),('e10',"[panicked] Pardon !")]),
('q3','hugo',[('e11',"[serious, talking fast] Chaque retour de flamme me coûte un anneau. À zéro, la statue, c'est moi."),('e12',"[confident] Neuf anneaux. Neuf Souffleurs. Ça tombe juste."),('e13',"[shouting] Huit ! Sept ! Six ! Cinq ! Quatre ! Trois ! Deux ! Un !"),('e14',"[out of breath, smug] Un anneau. Un Souffleur. J'adore les maths."),('e15',"[horrified] Ils se regonflent.")]),
('q4','hugo',[('g01',"[shouting, worried] Tu vas t'éteindre !"),('g02',"[sad, low voice] Un par un, ils se regonflent. Il me les fallait tous, d'un coup."),('g03',"[determined] On retourne toute la ville."),('g04',"[calm, brave] Une bougie, c'est pas fait pour durer."),('g05',"[excited, talking fast] On s'est passé le mot. À l'envers, une bougie, ça s'éteint pas."),('g06',"[amused, fast] Mille personnes, de la cire chaude sur la tête. Et interdit de crier.")]),
('q5','hugo',[('g07',"[calm, cheeky] Bonsoir."),('g08',"[shouting] Maintenant !"),('g09',"[shouting, triumphant] Retour de flamme !"),('g10',"[relieved, fast] Neuf Souffleurs sur la lune. Et plus personne pour les regonfler."),('g11',"[stunned] Il a éteint la lune."),('g12',"[weak, scared] Zéro."),('g13',"[trembling] Maman ?"),('g14',"[emotional, soft] C'est toi… qui m'as soufflé la réponse."),('g16',"[fighting] Ha ! Hop ! Yaah !")]),
('t1','philippine',[('u01',"[cheeky, playful, fast] Bravo pour la porte. Et la cheminée ?"),('u02',"[proud, very fast] Je vais deux fois plus vite. Je dure deux fois moins."),('u03',"[whispering, tense] Lui, s'il éternue, y a plus de quartier."),('u04',"Et l'autre… le regardez surtout pas."),('u05',"[yawns] [smug] Raté. J'en ai deux."),('u06',"[shouting] Ferme les yeux. Et tape !"),('u07',"Aïe !")]),
('t2','philippine',[('u08',"[urgent, brave] Cours. Je les occupe."),('u09',"[warm, smiling] Une bougie, c'est pas fait pour durer. C'est fait pour éclairer."),('u14',"[fighting] Ha ! Hop ! Yaah !"),('u10',"[cocky, shouting] Raté ! J'en ai…"),('u11',"[triumphant] Retour de flamme !"),('u12',"[confused] Deux ! … J'ai raté quoi ?"),('u13',"[uneasy] Attends… ils étaient pas dix ?")]),
('yv2','barbu',[('y05',"[shouting] Tout le monde dedans !"),('y06',"[warm, gruff, fatherly] Quand ça marche pas d'un côté, petit…"),('y07',"[worried] Et toi ? Il te reste qu'un anneau."),('y09',"[whispering] Retourne ta bougie."),('y08',"[shouting] Retour de flamme !")]),
('so2','olivier',[('v06',"[soft, polite, chilling] Re-bonsoir."),('v07',"[soft, polite, slow] Vous avez un anneau. Nous avons toute la nuit."),('v08',"[soft, chilling] Bonne nuit, petit.")]),
('ma','natasha',[('z01',"[whispering] Retourne-les. Tous."),('z02',"[whispering, tender] Je t'avais écrit… de ne jamais la retourner."),('z03',"[whispering, trembling] Bonne nuit, mon cœur.")]),
('br','gronk',[('x02',"[long loud yawn] Haaaaah…"),('x01',"[about to sneeze] Ah… ah… ah…"),('x04',"Ah… ah… [huge sneeze] Atchoum !")])]
nu=lambda t: re.sub(r'\[[^\]]*\]\s*','',t)
def corps(v,L):
    b=dict(text='\n\n'.join(t for _,t in L),model_id='eleven_v4',language_code='fr')
    if v=='hugo': b['voice_settings']=dict(stability=.5)
    return b
def apercu():
    n=0
    for p,v,L in PASSAGES: c=len(corps(v,L)['text']); n+=c; print('%-4s %-8s %4d car. (%d parlés)  %s'%(p,v,c,sum(len(nu(t)) for _,t in L),' '.join(i for i,_ in L)))
    print('total %d caractères, environ %d crédits'%(n,round(n*.44))); return n
def demande():
    R=[dict(nom=p,voix=V[v],corps=corps(v,L)) for p,v,L in PASSAGES]; f='/home/user/retour_de_flamme/voix_a_enregistrer_ep2.json'; json.dump(R,open(f,'w'),ensure_ascii=False,indent=1); print(f,[len(r['corps']['text']) for r in R],hashlib.sha256('|'.join(r['corps']['text'] for r in R).encode()).hexdigest()[:16])
# ------------------------------------------------------------------ rangement des prises, puis assemblage sur la ligne de temps
D='/home/user/anime/audio/prises_ep2/'; SORTIE='/home/user/anime/audio/'
def outils():
    import os,numpy as np,soundfile as sf
    sys.path[:0]=['/home/user/anime/kit/tts','/home/user/anime/kit/scripts','/home/user/anime/shots']
    import montage as M, voix as K; return os,np,sf,M,K
def coupees(L):
    """le compte à rebours et les cris du combat sont enregistrés d'un trait, puis coupés mot par mot"""
    R=[]
    for i,t in L:
        if i=='e13': R+=[('e13%d'%k,x) for k,x in enumerate(('[shouting] Huit !','Sept !','Six !','Cinq !','Quatre !','Trois !','Deux !','Un !'))]
        elif i=='u14': R+=[('u140','[fighting] Ha !'),('u141','Hop !'),('u142','Yaah !')]
        else: R.append((i,t))
    return R
def verifie_textes():
    """chaque ligne du découpage a exactement le texte enregistré (indications de jeu mises à part)"""
    os,np,sf,M,K=outils(); T={i:t for i,_,t,_ in M.LIG3+M.LIG4}; E={i:t for _,_,L in PASSAGES for i,t in coupees(L)}; z=lambda x: re.sub(r'\W','',x); mal=[i for i in T if i not in E or z(nu(E[i]))!=z(T[i])]; sup=[i for i in E if i not in T]; print('lignes du découpage : %d, différentes : %s, enregistrées en plus : %s'%(len(T),mal,sup)); return not mal
def importer(src):
    """range NOM.mp3 + NOM.json après contrôle : texte identique, durée cohérente"""
    import shutil,subprocess; os,np,sf,M,K=outils(); os.makedirs(D,exist_ok=True); bon=True
    for n,v,L in PASSAGES:
        f=src.rstrip('/')+'/'+n
        if not (os.path.exists(f+'.mp3') and os.path.exists(f+'.json')): print(n,'MANQUE'); bon=False; continue
        j=json.load(open(f+'.json')); al=j.get('al') or j.get('alignment') or j; t=''.join(al['characters']); att=corps(v,L)['text']; du=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f+'.mp3'],capture_output=True,text=True).stdout or 0); fin=al['character_end_times_seconds'][-1]; nz=lambda x: re.sub(r'\s+',' ',x).strip(); ok=nz(t)==nz(att) and abs(du-fin)<2.; bon&=ok
        print('%s %-10s %s  %.1f s de son, dernier signe à %.1f s'%(n,v,'ok' if ok else 'DIFFÉRENT DU TEXTE VALIDÉ',du,fin)); shutil.copy(f+'.mp3',D+n+'.mp3'); json.dump(dict(al={k:al[k] for k in ('characters','character_start_times_seconds','character_end_times_seconds')},lines=coupees(L)),open(D+n+'.json','w'),ensure_ascii=False)
    print('toutes les prises sont bonnes' if bon else 'À VÉRIFIER'); return bon
ECART={('e02','lai'):0.,('e05','Sils'):.16,('e06','Douze'):.18,('u01','Et'):.20,('e07','Elle'):.16,('u02','Je'):.16,('e08','Et'):.20,('e08','cest'):.22,('e09','Mais'):.22,('u05','Jen'):.16,('e11','À'):.20,('e12','Neuf'):.0,('e14','Jadore'):.20,('v07','Nous'):.34,('u09','Cest'):.22,('g02','Il'):.18,('z01','Tous'):.30,('y07','Il'):.18,('g05','À'):.18,('g06','Et'):.18,('u12','Jai'):.62,('g10','Et'):.20,('u13','ils'):.42,('z02','de'):.45,('g14','qui'):.42,('z03','mon'):.18}   # silence minimal avant un mot, dans une ligne
def transcrits(n,o):
    """début de chaque mot d'après la transcription automatique (prises_ep2/NOM_mots.json) : {(ligne, rang du mot): début}"""
    import os,difflib,unicodedata; f=D+n+'_mots.json'
    if not os.path.exists(f): return {}
    nz=lambda w: ''.join(c for c in unicodedata.normalize('NFD',w.lower()) if c.isalnum()); A=[]; C=[]
    for q in o:
        for k,(w,_,_) in enumerate([w for w in q['words'] if re.sub(r'\W','',w[0])]): A.append((nz(w),(q['line'],k)))
    for w,u,z in json.load(open(f)):
        if w[:1] in "'-" and C: C[-1][0]+=nz(w)
        elif nz(w): C.append([nz(w),u])
    R={}
    for i,j,k in difflib.SequenceMatcher(None,[a[0] for a in A],[c[0] for c in C],autojunk=False).get_matching_blocks():
        for t in range(k): R[A[i+t][1]]=C[j+t][1]
    return R
def recale(q,e,pk,SR,tr={}):
    """pose les mots sur le son : la ligne est coupée en souffles (entre deux silences) ; dans chaque souffle, les mots sont décalés puis serrés pour tenir entre le vrai début et la vraie fin. Rend (mots, premier son, dernier son)"""
    import numpy as np
    W=[[w,u,z] for w,u,z in q['words'] if re.sub(r'\W','',w)]; i0,i1=int(q['sa']*SR),min(len(e),int((q['sb']+.02)*SR)); h=int(.005*SR); E=e[i0:i1:h]; on=E>pk-30; T_=lambda i: q['sa']+i*h/SR
    r=np.flatnonzero(np.diff(np.concatenate([[1],on.astype(int),[1]]))); G=[(T_(r[k]),T_(r[k+1])) for k in range(0,len(r)-1,2)]; ix=np.flatnonzero(on); fd,fe=T_(ix[0]),T_(ix[-1]+1); G=[g for g in G if g[1]-g[0]>=.06 and g[0]>fd and g[1]<fe]
    U=[w[1] for w in W]; B={}                                                      # B[j] = silence juste avant le mot j
    for g in G:
        j=min(range(len(W)),key=lambda j: abs(U[j]-.07-g[1])); d=abs(U[j]-.07-g[1]); l=g[1]-g[0]
        if j==0 and (g[1]>U[0]+.05 or g[0]-fd<.12): continue                       # silence à l'intérieur du premier mot
        if (l>=.11 and d<=.30) or d<=.09:
            if j not in B or l>B[j][1]-B[j][0]: B[j]=g
    s0=B.pop(0)[1] if 0 in B else fd if U[0]-fd<.25 or len(W)==1 else None
    if s0 is None: k0,k1=int((U[0]-.16-q['sa'])*SR/h),int((U[0]+.02-q['sa'])*SR/h); s0=T_(k0+int(np.argmin(E[k0:k1])))
    J=[0]+sorted(B)+[len(W)]
    for i,j in zip(J[:-1],J[1:]):
        S0=s0 if i==0 else B[i][1]; F0=B[j][0] if j in B else fe; dec=S0-U[i]; N=[U[k]+dec for k in range(i,j)]; d=min(.45,max(.12,len(re.sub(r'\W','',W[j-1][0]))/16.))
        lim=F0-.8*d
        if j-i>1 and N[-1]>lim: c=max(.4,(lim-S0)/(N[-1]-S0)); N=[S0+(x-S0)*c for x in N]
        for k in range(i,j): W[k][1]=N[k-i]
        for k in range(i,j): W[k][2]=max(W[k][1]+.04,min(W[k][2]+dec,W[k+1][1])) if k<j-1 else max(W[k][1]+.06,F0)
    for k in range(1,len(W)):                                                      # mot en pleine phrase : l'avis du milieu entre le son, le repère et la transcription
        if k in B and abs(W[k][1]-U[k])<.2: continue
        if (q['line'],k) in tr: W[k][1]=float(np.median([W[k][1],U[k]-.07,tr[(q['line'],k)]+.06]))
    for k in range(1,len(W)): W[k][1]=min(max(W[k][1],W[k-1][1]+.05),fe-.06); W[k-1][2]=max(W[k-1][1]+.04,min(W[k-1][2],W[k][1]))
    W[-1][2]=max(W[-1][1]+.06,fe); return W,fd,fe
# les bruits de la prise « br » : l'essai d'éternuement avant « Ah… ah… ah… » et le second « Atchoum » sont coupés ; (début, fin, place) dans la prise, puis les mots
BRUITS=dict(x02=([(.07,1.74,0.)],[('Haaaaah…',.04,1.56)]),x01=([(2.975,3.33,0.),(3.335,3.70,.53),(3.712,4.16,1.09)],[('Ah…',.025,.245),('ah…',.555,.755),('ah…',1.118,1.34)]),
 x04=([(4.33,4.74,0.),(4.80,5.16,.68),(5.17,5.395,1.06),(5.395,6.14,1.58)],[('Ah…',.03,.29),('ah…',.72,.96),('Atchoum !',1.595,2.18)]))
def bruits(a,o,SR,K):
    import numpy as np; R=[]; O=[]; t=0.
    for q in o:
        P_,M_=BRUITS[q['line']]; d=max(z-u+p for u,z,p in P_)+.12; y=np.zeros(int(d*SR),a.dtype)
        for u,z,p in P_: x=K.fondu(a[int(u*SR):int(z*SR)].copy(),.004,.03); j=int(p*SR); y[j:j+len(x)]+=x[:len(y)-j]
        O.append(dict(line=q['line'],words=[[w,t+u,t+z] for w,u,z in M_],sa=t+M_[0][1],sb=t+max(z-u+p for u,z,p in P_)-.03,ns=t+d,ok=1)); R.append(y); t+=len(y)/SR
    return np.concatenate(R),O
def construire(parts=('p3','p4')):
    os,np,sf,M,K=outils(); SR=K.SR; Q={}; EC=dict(ECART)
    for n,v,L in PASSAGES:
        a,o,pk=K.lignes(D+n); g=K.gain(a,-16.)
        if n=='br': a,o=bruits(a,o,SR,K)
        en=20*np.log10(K.rms(a,int(.012*SR))+1e-7); TR=transcrits(n,o) if n!='br' else {}
        for k,q in enumerate(o):
            nx=o[k+1]['sa'] if k+1<len(o) else len(a)/SR; c0=max(0.,q['sa']-.05,(o[k-1]['sb'] if k else 0.)); c1=min(nx-.005,q['sb']+.16) if k+1<len(o) else min(len(a)/SR,q['sb']+.24); x=a[int(c0*SR):int(c1*SR)]*g; gl=float(np.clip(K.gain(a[int(q['sa']*SR):max(int(q['sa']*SR)+2400,int(q['sb']*SR))]*g,-16.)**(.72 if v=='hugo' else .9),.5,3.2)); W0,fd,fe=(q['words'],q['sa'],q['sb']) if q.get('ok') else recale(q,en,pk,SR,TR); W=[[w,u-c0,z-c0] for w,u,z in W0]
            for j in range(1,len(W)):
                m=EC.get((q['line'],re.sub(r'\W','',W[j][0])))
                if m and W[j][1]-W[j-1][2]<m:
                    e=K.rms(x,int(.012*SR)); i0,i1=int(W[j-1][2]*SR),max(int(W[j-1][2]*SR)+2,int(W[j][1]*SR)); c=i0+int(np.argmin(e[i0:i1])); d=m-(W[j][1]-W[j-1][2]); x=np.concatenate([K.fondu(x[:c],.001,.01),np.zeros(int(d*SR)),K.fondu(x[c:],.01,.001)]); W[j:]=[[w,u+d,z+d] for w,u,z in W[j:]]; EC.pop((q['line'],re.sub(r'\W','',W[j][0])))
            Q[q['line']]=(K.fondu(x*gl,.004,.03),W,fd-c0)
    vus={i for p in parts for i,_,_,_ in M.PARTIES[p]}; os.makedirs(SORTIE+'extra',exist_ok=True)
    for i,(x,W,a0) in Q.items():
        if i not in vus: sf.write(SORTIE+'extra/%s.wav'%i,np.clip(x,-1,1),SR); json.dump(W,open(SORTIE+'extra/%s.json'%i,'w'),ensure_ascii=False)
    for part in parts:
        t=0; L={}; S=[]
        for i,qui,tx,p in M.PARTIES[part]:
            x,W,a0=Q[i]; t=L[p[1]]['t1']+p[2] if isinstance(p,tuple) else t+p; s=t-a0; W=[[w,round(max(t,s+u),3),round(max(t+.04,s+z),3)] for w,u,z in W]; T=[w for w in tx.split() if re.sub(r'\W','',w)]; assert len(T)==len(W),(i,T,W); W=[[w,b,c] for w,(_,b,c) in zip(T,W)]; S.append((s,x)); L[i]=dict(t0=W[0][1],t1=W[-1][2],words=W,sp=qui,text=tx); t=W[-1][2]
        T=max(q['t1'] for q in L.values())+M.FINS[part]; y=np.zeros(int(T*SR)+SR)
        for s,x in S: j=max(0,int(s*SR)); y[j:j+len(x)]+=x[:len(y)-j]
        sf.write(SORTIE+'voix_%s.wav'%part,np.clip(y[:int(T*SR)],-1,1),SR); json.dump(dict(lines=L,total=T),open(SORTIE+'timeline_%s.json'%part,'w'),ensure_ascii=False,indent=0); print('%s : total %.1f s'%(part,T),'(trop court : moins de 61 s)' if T<61 else '')
        for i in L: print('  ',i,'%.2f -> %.2f'%(L[i]['t0'],L[i]['t1']),'%.0f car/s'%(len(re.sub(r'\W','',L[i]['text']))/max(.1,L[i]['t1']-L[i]['t0'])))
if __name__=='__main__':
    m=sys.argv[1] if len(sys.argv)>1 else ''
    if m=='importer': importer(sys.argv[2])
    elif m in('apercu','demande','construire','verifie_textes'): globals()[m]()
    else: sys.exit(__doc__)
