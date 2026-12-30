"""ecoute.py MODELE prises... : transcrit les prises, avec l'heure de chaque mot"""
import sys,json,os
os.environ['HF_HUB_OFFLINE']='1'
from faster_whisper import WhisperModel
m=WhisperModel(sys.argv[1],device='cpu',compute_type='int8',cpu_threads=int(os.environ.get('TH','2')))
import subprocess,numpy as np
D=os.environ.get('PRISES','/home/user/anime/audio/prises_ep2/'); os.makedirs('/home/user/anime/brouillon/voix',exist_ok=True)
lire=lambda f: np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
for n in sys.argv[2:]:
    seg,_=m.transcribe(lire(D+n+'.mp3'),language='fr',word_timestamps=True,beam_size=5,condition_on_previous_text=False)
    W=[(w.word.strip(),round(w.start,2),round(w.end,2)) for s in seg for w in s.words]
    json.dump(W,open('/home/user/anime/brouillon/voix/ecoute_%s_%s.json'%(sys.argv[1].split('/')[-1],n),'w'),ensure_ascii=False)
    print(n,':',' '.join(w for w,_,_ in W),flush=True)
