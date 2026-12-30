"""Voix d'un épisode (ElevenLabs eleven_v4), sans aucune retouche de hauteur ni de vitesse.
  voix.py EP prises [N] [s1,s2]   N prises de chaque passage (ou des passages cités) -> tts/prises/EP/<passage>_<n>.mp3 + .json
  voix.py EP construire           assemble les prises choisies -> audio/EP/voice.wav + audio/EP/timeline.json (chaque mot daté)
  voix.py EP credits              crédits utilisés
L'épisode est décrit dans episodes/EP.py (TEXTE, JEU, AUTRES, CHOIX, PAUSES, NIVEAU, RYTHME) : voir episodes/demo.py."""
import sys,os,json,base64,time,subprocess,concurrent.futures as cf,numpy as np,soundfile as sf
ICI=os.path.dirname(os.path.abspath(__file__)); RAC=os.path.dirname(ICI); sys.path[:0]=[ICI,RAC+'/scripts']; from elapi import call; import story
SR=48000; STAB=[.5,.35,.5,.35,.5,.35]
VOIX=dict(hugo='3Tp5mYhT9wrfnry9pzvV',                                                    # « Hugo - Punchy French Creator » : le narrateur validé
 david='fEtpdogpDkBrq53KdupV',gaspard='33ritDQDbehrbmfcJgxF',olivier='GFj5Qf6cNQ3Lgp8VKBwc',martin='a5n9pJUnAhX4fn7lx3uo',mathieu='ckgFqgT4MZNQ3bggyZiF',barbu='z7CsRcSt1mjWPk2rlNTR',gronk='Pu9MMuPx0BqjFaVxHf8W',arnaud='C4TrIysi6hK6vchin9Os',thunder='4TfTGcPwoefWe878B0rm',gregoire='6tFn0TWkv3WjwG4KPmEk',   # hommes (david : pompeux ; olivier : âgé ; gronk : grave ; thunder : annonceur)
 clo='EMuO6fFLrXKOryHzij6K',valy='JgQlYGzpXIS8wtMbmdFv',camille='hFgOzpmS0CMtL2to8sAl',emilie='i6ke7jvmGEVUyV4zjSaT',juliette='tD8cnNbusTVrDGetYMSl',jeunot='R89ZQJowZAEgiPNyC3dQ')            # femmes et enfants (clo : mamie ; emilie : enfant)
REFS={}                                                                                   # sons de référence d'autres séries : retirés de cette copie
def split(al,lines):
    """instants de chaque caractère -> par ligne (début, fin, mots) ; les indications entre crochets sont ignorées"""
    ch,ts,te=al['characters'],al['character_start_times_seconds'],al['character_end_times_seconds']; out=[]; pos=0; full=''.join(ch)
    for i,tx in lines:
        st=full.find(tx,pos); assert st>=0,(i,full[pos:pos+80]); en=st+len(tx); pos=en; W=[]; cur=None; dep=0
        for k in range(st,en):
            c=ch[k]
            if c=='[': dep+=1
            if dep:
                if c==']': dep-=1
                cur=None; continue
            if c.isspace():
                if c==' ' and k+1<en and ch[k+1] in '?!:;' and W: W[-1][0]+='\u00a0'; continue
                cur=None; continue
            if cur is None and not(c in '?!:;' and W): W.append([c,ts[k],te[k]]); cur=1
            else: W[-1][0]+=c; W[-1][2]=te[k] if c.isalnum() or c in "'’-" else W[-1][2]
        if W: out.append(dict(line=i,a=W[0][1],b=W[-1][2],words=W))
    return out
def prise(a):
    EP,n,vid,L,k,stab=a; D='%s/prises/%s'%(ICI,EP); os.makedirs(D,exist_ok=True); f='%s/%s_%d'%(D,n,k)
    if not os.path.exists(f+'.json'):
        b=dict(text='\n\n'.join(t for _,t in L),model_id='eleven_v4',language_code='fr')
        if stab: b['voice_settings']=dict(stability=STAB[k%6])
        for w in (3,6,12,20,0):                                                           # 5 demandes à la fois au plus ; sinon 429 : on attend
            s,j=call('/v1/text-to-speech/%s/with-timestamps?output_format=mp3_44100_192'%vid,b)
            if s!=429: break
            time.sleep(w)
        if s!=200: return n,k,'ERREUR',s,str(j)[:200]
        open(f+'.mp3','wb').write(base64.b64decode(j['audio_base64'])); json.dump(dict(al=j['alignment'],lines=L),open(f+'.json','w'),ensure_ascii=False)
    d=json.load(open(f+'.json')); r=split(d['al'],[tuple(x) for x in d['lines']]); return n,k,'ok %.1f s'%d['al']['character_end_times_seconds'][-1],' '.join('%s:%.1f'%(q['line'],q['b']-q['a']) for q in r)
RAW={}
def raw(f):
    if f not in RAW: RAW[f]=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f+'.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(np.float64)
    return RAW[f]
def rms(a,n): c=np.concatenate([[0.],np.cumsum(a**2)]); h=n//2; i=np.arange(len(a)); p=np.clip(i-h,0,len(a)); q=np.clip(i+h,0,len(a)); return np.sqrt((c[q]-c[p])/np.maximum(q-p,1))
def lignes(f):
    """vraies limites de la parole pour chaque ligne d'une prise (énergie), et coupes au plus silencieux"""
    d=json.load(open(f+'.json')); a=raw(f); Q=split(d['al'],[tuple(x) for x in d['lines']]); e=20*np.log10(rms(a,int(.012*SR))+1e-7); pk=np.percentile(e[e>-70],92); on=e>pk-33; out=[]
    for k,q in enumerate(Q):
        hi=Q[k+1]['a']+.10 if k+1<len(Q) else len(a)/SR; s0=max(0,int((q['a']-(.06 if k else .10))*SR)); i=s0+np.argmax(on[s0:int((q['a']+.45)*SR)]); j1=int(hi*SR); seg=on[int(q['words'][-1][1]*SR):j1]; idx=np.where(seg)[0]
        if k+1<len(Q):
            z=int(q['words'][-1][1]*SR); g=~on[z:int((Q[k+1]['a']+.12)*SR)]; r=np.flatnonzero(np.diff(np.concatenate([[0],g.astype(int),[0]])))
            if len(r): b=max(range(0,len(r),2),key=lambda m:r[m+1]-r[m]); j=z+r[b]; ns=z+r[b+1]
            else: j=ns=int(Q[k+1]['a']*SR)
        else: j=int(q['words'][-1][1]*SR)+(idx[-1] if len(idx) else 0); ns=len(a)
        out.append(dict(line=q['line'],words=q['words'],sa=i/SR,sb=j/SR,ns=ns/SR))
    for k in range(1,len(out)): out[k]['sa']=out[k-1]['ns']
    return a,out,pk
def gain(a,l): n=int(.05*SR); e=np.array([np.sqrt(np.mean(a[i:i+n]**2)) for i in range(0,max(1,len(a)-n),n//2)]); return 10**(l/20)/max(np.sqrt(np.mean(np.sort(e)[-max(1,int(len(e)*.5)):]**2)),1e-6)
def fondu(a,i=.005,o=.012): n=min(len(a)//2,int(i*SR)); m=min(len(a)//2,int(o*SR)); a=a.copy(); a[:n]*=np.linspace(0,1,n); a[-m:]*=np.linspace(1,0,m); return a
def construire(EP):
    P=story.MOD[EP]; TX=P.TEXTE; C_=getattr(P,'CHOIX',{}); PA=getattr(P,'PAUSES',{}); NV=getattr(P,'NIVEAU',{}); KP=getattr(P,'RYTHME',.80); D='%s/prises/%s/'%(ICI,EP); HS={i:n for n,L in P.JEU for i,_ in L}; OS={i:n for n,_,L in getattr(P,'AUTRES',[]) for i,_ in L}; HL={}; G={}; txt={i:x for i,_,x,_ in TX}
    for n,_ in P.JEU: a,o,pk=lignes('%s%s_%d'%(D,n,C_.get(n,0))); G[n]=gain(a,-16.); HL[n]=(a,o)
    L={}; seg=[]; t=.10; rep=[]; prev=None
    for i,qui,tx,pa in TX:
        pause=PA.get(i,pa*(KP if pa<.8 else .92))
        if qui.startswith('ref'):
            a,sr=sf.read('%s/audio/ref/%s.wav'%(RAC,qui)); a=a if a.ndim==1 else a.mean(1); W,br=REFS.get(qui,([('C\u2019est',.02,.22),('vrai\u00a0?',.22,len(a)/SR-.06)],None)); a=a*gain(a,-15.5 if 'brrr' in qui else -16.); L[i]=dict(t0=t,t1=t+len(a)/SR,words=[[w,round(t+x,3),round(t+y,3)] for w,x,y in W],sp=qui,text=tx)
            if br: L[i]['brr']=[t+br[0],t+br[1]]
            seg.append((t,a)); t+=len(a)/SR+pause; prev=None; continue
        if i in HS:
            n=HS[i]; a,o=HL[n]; k=[q['line'] for q in o].index(i); q=o[k]
            if prev and prev[0]==n and prev[1]==k-1: t=prev[2]+max(q['sa']-o[k-1]['sb'],prev[3])          # même souffle que la ligne d'avant : son silence naturel, sauf si l'histoire en veut plus
            c0=(o[k-1]['sb']+.62*(q['sa']-o[k-1]['sb'])) if k else max(0.,q['sa']-.05); nx=o[k+1]['sa'] if k+1<len(o) else len(a)/SR; c1=q['sb']+.62*(nx-q['sb']) if k+1<len(o) else min(len(a)/SR,q['sb']+.20)
            gl=float(np.clip(gain(a[int(q['sa']*SR):int(q['sb']*SR)]*G[n],-16.)**.72,.75,2.4)); seg.append((t-(q['sa']-c0),fondu(a[int(c0*SR):int(c1*SR)]*G[n]*gl,.004,.02))); d=q['sb']-q['sa']
            L[i]=dict(t0=t,t1=t+d,words=[[w,round(t+max(0,u-q['sa']),3),round(t+min(d,max(.05,v-q['sa'])),3)] for w,u,v in q['words']],sp=qui,text=tx); rep.append('%s %.2fs %.0f car/s'%(i,d,len(tx)/d)); prev=(n,k,t+d,pause); t+=d+pause; continue
        n=OS[i]; a,o,pk=lignes('%s%s_%d'%(D,n,C_.get(n,0))); k=[q['line'] for q in o].index(i); q=o[k]; lo=o[k-1]['ns']-.03 if k else 0.; hi=o[k+1]['sa'] if k+1<len(o) else len(a)/SR; x0=max(lo,q['sa']-.03); x1=min(hi,q['sb']+.16); s=a[int(x0*SR):int(x1*SR)]; s=fondu(s*gain(s,-16.+NV.get(qui,0)),.006,.05); d=q['sb']-q['sa']; seg.append((t-(q['sa']-x0),s)); L[i]=dict(t0=t,t1=t+d,words=[[w,round(t+max(0,u-q['sa']),3),round(t+min(d,max(.05,v-q['sa'])),3)] for w,u,v in q['words']],sp=qui,text=tx); rep.append('%s (%s) %.2fs'%(i,qui,d)); t+=d+pause; prev=None
    total=t; x=np.zeros(int((total+1.5)*SR))
    for s,a in seg:
        j=int(round(s*SR))
        if j<0: a=a[-j:]; j=0
        a=a[:max(0,len(x)-j)]; x[j:j+len(a)]+=a
    n=SR//100; e=np.sqrt(np.convolve(x**2,np.ones(n*3)/(n*3),'same'))[::n]; e=np.clip(e/(10**(-16/20)*1.15),0,1); O='%s/audio/%s/'%(RAC,EP); os.makedirs(O,exist_ok=True); sf.write(O+'voice.wav',x.astype(np.float32),SR,subtype='FLOAT'); json.dump(dict(lines=L,total=total,env=[round(float(v),3) for v in e]),open(O+'timeline.json','w'),ensure_ascii=False)
    print(' | '.join(rep)); print('%s : %.2f s%s'%(EP,total,'  ATTENTION : plus de 1 min 28, raccourcir le texte' if total>88 else '')); bad=[(i,a,b) for i in L for a,b in zip(L[i]['words'],L[i]['words'][1:]) if b[1]<a[1]]; print('ordre des mots :',bad or 'OK'); al=lambda s: ''.join(c for c in s.lower() if c.isalnum())
    for i in L:
        if al(''.join(z[0] for z in L[i]['words']))!=al(txt[i]): print('  texte affiché et texte joué différents :',i)
if __name__=='__main__':
    if len(sys.argv)<3: sys.exit(__doc__)
    EP,mode=sys.argv[1:3]
    if mode=='prises':
        P=story.MOD[EP]; N=int(sys.argv[3]) if len(sys.argv)>3 else 3; only=sys.argv[4].split(',') if len(sys.argv)>4 else None; J=[(EP,n,VOIX[getattr(P,'VOIX_NARRATEUR','hugo')],L,k,True) for n,L in P.JEU if not only or n in only for k in range(N)]+[(EP,n,VOIX.get(v,v),L,k,False) for n,v,L in getattr(P,'AUTRES',[]) if not only or n in only for k in range(N)]
        with cf.ThreadPoolExecutor(4) as ex:
            for r in ex.map(prise,J): print(*r,flush=True)
    elif mode=='construire': construire(EP)
    if mode in('prises','credits'): s,j=call('/v1/user/subscription'); print('crédits utilisés',j.get('character_count') if s==200 else s)
