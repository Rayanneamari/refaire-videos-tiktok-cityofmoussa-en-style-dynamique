"""Fausses prises au format ElevenLabs (mp3 + instants de chaque caractère), pour essayer tout le montage de la voix sans dépenser un crédit."""
import sys,os,re,json,subprocess,warnings; warnings.filterwarnings('ignore'); os.environ['ESSAI']='_essai'
import numpy as np,soundfile as sf; sys.path[:0]=['/home/user/anime/audio','/home/user/anime/audio/provisoire']
import voix_reelle as R
A='/home/user/anime/audio/'; LT={}; YT={}
for q in ('p1','p2'):
    j=json.load(open(A+'timeline_%s.json'%q)); assert j.get('prov'),'la voix provisoire a déjà été remplacée'; w,_=sf.read(A+'voix_%s.wav'%q)
    for i,x in j['lines'].items(): LT[i]=x; YT[i]=w
D=R.D; os.makedirs(D,exist_ok=True); SR=48000
for n,v,L in R.PASSAGES:
    ch=[];ts=[];te=[]; y=[]; t=.2; y.append(np.zeros(int(.2*SR)))
    for k,(i,tx) in enumerate(L):
        if k: [(ch.append('\n'),ts.append(t),te.append(t)) for _ in range(2)]; y.append(np.zeros(int(.3*SR))); t+=.3
        role=R.QUI[i]; W=LT[i]['words']; t0=W[0][1]; j=0; seg=YT[i][int((t0-.03)*SR):int((W[-1][2]+.06)*SR)]; pos=0; cur=0.
        for m in re.finditer(r'\[[^\]]*\]\s*|\S+|\s+',tx):
            s=m.group(0)
            if s[0]=='[' or s.isspace(): [(ch.append(c),ts.append(t+cur),te.append(t+cur)) for c in s]; continue
            if re.sub(r'\W','',s): _,a,b=W[j]; j+=1; a=a-t0+.03; b=b-t0+.03; cur=b
            else: a=b=cur
            for q,c in enumerate(s): ch.append(c); ts.append(t+a+(b-a)*q/len(s)); te.append(t+a+(b-a)*(q+1)/len(s))
        y.append(seg); t+=len(seg)/SR
    y=np.concatenate(y); sf.write(D+n+'.wav',y,SR); subprocess.run(['ffmpeg','-v','error','-y','-i',D+n+'.wav','-b:a','192k',D+n+'.mp3']); os.remove(D+n+'.wav'); json.dump(dict(al=dict(characters=ch,character_start_times_seconds=[round(float(x),4) for x in ts],character_end_times_seconds=[round(float(x),4) for x in te]),lines=L),open(D+n+'.json','w'),ensure_ascii=False); print(n,'%.1f s'%t)
