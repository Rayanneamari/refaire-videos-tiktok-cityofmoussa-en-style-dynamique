"""assemble_e2.py SORTIE.mp4 [essai] : scène d'essai de l'épisode 2 (n10 à n14), sous-titres, son -> MP4 1080x1920 30 i/s, puis contrôles"""
import sys,os,glob,json,re,subprocess; sys.path[:0]=['/home/user/anime/eng','/home/user/anime/shots']
import numpy as np,cv2
from essai2 import *
from stt import groupes,pose_txt,lignes as lignes_
OUT=sys.argv[1]; ESSAI='essai' in sys.argv[2:]; O='/home/user/anime/out'; FPS=30; SON=O+'/e2.wav'
COUL=dict(plume=(255,255,255),suie=(255,196,150)); PL=[]; t=0.
for n,_ in E2: d=XE(n).dur; k=int(round(d*FPS)); PL.append((n,t,t+k/FPS,k)); t+=k/FPS
FIN=t
def fichier(n,k):
    p='%s/%s/%04d.jpg'%(O,n,k)
    if os.path.exists(p): return p
    if not ESSAI: raise SystemExit('image manquante : '+p)
    F=sorted(glob.glob('%s/%s_essai/*.jpg'%(O,n))); return min(F,key=lambda f: abs(int(os.path.basename(f)[:4])-k)) if F else None
def aff(tx,W):
    """la ponctuation isolée se colle au mot d'avant"""
    R=[]; it=iter(W)
    for m in tx.split(): 
        if re.sub(r'\W','',m): q=next(it); R.append((m,q[1],q[2]))
        elif R: R[-1]=(R[-1][0]+' '+m,R[-1][1],R[-1][2])
    return R
def blocs():
    L=[]
    for l,(n,_,q,tx) in LE.items():
        a0=[p for p in PL if p[0]==n][0][1]
        for g,a,b in groupes([(m,a+a0,b+a0) for m,a,b in aff(tx,XE(n).L[l])]): L.append([a-.02,b+.14,g,COUL[q],n])
    for x,y in zip(L,L[1:]):
        if y[0]-x[1]<.12: x[1]=y[0]
        x[1]=min(max(x[1],x[0]+.46),y[0])
    for x in L:
        f=[p[2] for p in PL if p[0]==x[4]][0]; x[1]=min(x[1],f)
    return L
HAUT=dict(n11=.80,n12=.80,n13=.80)
if __name__=='__main__':
    B=blocs(); print('sous-titres : '+' | '.join('%.2f %s'%(x[0],x[2].replace('\n',' / ')) for x in B)); FF=18
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-i',SON,'-map','0:v','-map','1:a','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-vf','scale=out_color_matrix=bt709:out_range=tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','256k','-movflags','+faststart','-shortest',OUT],stdin=subprocess.PIPE)
    for n,a,b,K in PL:
        for k in range(K):
            f=fichier(n,k); im=cv2.imread(f) if f else np.full((1920,1080,3),30,np.uint8); im=im if im.shape[1]==1080 else cv2.resize(im,(1080,1920),interpolation=cv2.INTER_CUBIC); t=a+k/FPS
            for x,y,g,col,_ in B:
                if x-1e-6<=t<y: im=pose_txt(im,g,HAUT.get(n,.78),min(1,(t-x)*FPS/3+.34),coul=col)
            p.stdin.write(im.tobytes())
    for j in range(FF): p.stdin.write((im*(max(0,1-(j+1)/6))).astype(np.uint8).tobytes())
    p.stdin.close(); p.wait(); q=json.loads(subprocess.run(['ffprobe','-v','error','-show_streams','-show_format','-of','json',OUT],capture_output=True,text=True).stdout); v=[s for s in q['streams'] if s['codec_type']=='video'][0]; a=[s for s in q['streams'] if s['codec_type']=='audio'][0]
    print('%s : %sx%s, %s, %s i/s, vidéo %.2f s, son %.2f s, %.1f Mo'%(OUT,v['width'],v['height'],v['codec_name'],v['r_frame_rate'],float(v['duration']),float(a['duration']),int(q['format']['size'])/1e6))
