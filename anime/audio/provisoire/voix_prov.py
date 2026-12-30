"""Voix provisoire locale (Piper) : une prise par bout de phrase, calée sur le débit prévu ; écrit audio/voix.wav et audio/timeline.json (prov)."""
import sys,re,json,math,numpy as np,soundfile as sf
sys.path.insert(0,'/home/user/anime/shots')
from piper import PiperVoice,SynthesisConfig
from scipy.signal import resample_poly,butter,sosfilt
import montage as M
SR=48000; D='/home/user/piper/'; V=dict(tom=PiperVoice.load(D+'fr_FR-tom-medium.onnx'),upmc=PiperVoice.load(D+'fr_FR-upmc-medium.onnx'))
CAD=dict(plume=18.2,yvon=14.,souffleur=10.5); ROLE=dict(plume=('tom',None,0.,1.),yvon=('upmc',1,-2.,1.),souffleur=('upmc',1,-4.,.9)); PAUSE={',':.08,'.':.13,'!':.16,'?':.16,'…':.40,':':.15}
def dire(role,txt,ls):
    v,sp,semi,g=ROLE[role]; a=[]; sr=0
    for c in V[v].synthesize(txt,SynthesisConfig(length_scale=ls,speaker_id=sp,noise_scale=.6,noise_w_scale=.6)): a.append(c.audio_int16_array.astype(np.float32)/32768); sr=c.sample_rate
    x=np.concatenate(a); k=2**(semi/12); up,dn=SR,int(round(sr*k)); q=math.gcd(up,dn); x=resample_poly(x,up//q,dn//q); e=np.convolve(np.abs(x),np.ones(480)/480,'same'); i=np.where(e>.012)[0]; x=x[max(0,i[0]-240):i[-1]+480]; x=x/np.sqrt((x[np.abs(x)>.02]**2).mean())*.13*g; n=240; x[:n]*=np.linspace(0,1,n); x[-n:]*=np.linspace(1,0,n); return x
lt=lambda w: len(re.sub(r'\W','',w))
def bouts(txt):
    """[(mots, ponctuation finale)]"""
    out=[]; cur=[]
    for w in txt.split():
        if not re.sub(r'\W','',w):
            if w in '!?' and (cur or out): 
                if cur: out.append((cur,w)); cur=[]
                else: out[-1]=(out[-1][0],w)
            elif w=='…' and out: out[-1]=(out[-1][0],'……')
            continue
        cur.append(w)
        if w[-1] in '.!?…:' or (w[-1]==',' and sum(lt(x) for x in cur)>=6): out.append((cur,w[-1])); cur=[]
    if cur: out.append((cur,'.'))
    return out
def fabrique(part):
  L={}; t=0.; S=[]
  for i,role,txt,p in M.PARTIES[part]:
      t+=p; W=[]; B=bouts(txt)
      for k,(ws,pc) in enumerate(B):
          s=' '.join(ws); s=re.sub(r'…$','...',s); s=s if s[-1] in '.!?,' else s+('.' if pc not in '!?' else ' '+pc); n=sum(lt(x) for x in ws); cible=max(.22,n/CAD[role]+.02*len(ws)); x=dire(role,s,1.); r=cible/(len(x)/SR); r=min(1.5,max(.55,r)); x=dire(role,s,r); d=len(x)/SR; S.append((t,x)); q=[lt(w)+.8 for w in ws]; q=np.cumsum([0]+q)/sum(q)
          for w,a,b in zip(ws,q,q[1:]): W.append([w,round(t+a*d,3),round(t+b*d-.01,3)])
          t+=d+(0 if k==len(B)-1 else (.70 if pc=='……' else PAUSE.get(pc,.1)))
      L[i]=dict(t0=W[0][1],t1=W[-1][2],words=W,sp=role,text=txt)
  T=t+M.FINS[part]; y=np.zeros(int(T*SR))
  for a,x in S: j=int(a*SR); y[j:j+len(x)]+=x[:len(y)-j]
  return L,T,y
import os; A='/home/user/anime/audio/'
if __name__=='__main__':
    for part in ('p1','p2'):
        f=A+'timeline_%s.json'%part
        if os.path.exists(f) and not json.load(open(f)).get('prov'): print(part,': la vraie voix est en place, rien écrit'); continue
        L,T,y=fabrique(part); sf.write(A+'voix_%s.wav'%part,np.clip(y,-1,1),SR); json.dump(dict(lines=L,total=T,prov=True),open(f,'w'),ensure_ascii=False,indent=0); print(part,'total %.1f s'%T)
