"""assemble_duel.py [sortie.mp4] : images finales du duel + son -> MP4 vertical 1080x1920, 30 images/s ; puis contrôles sur le fichier fini"""
import sys,os,re,subprocess,json; sys.path[:0]=['/home/user/anime/eng','/home/user/anime/shots']
import cv2,numpy as np
O=os.environ.get('DUEL_O','/home/user/anime/out'); OUT=sys.argv[1] if len(sys.argv)>1 else '/home/user/retour_de_flamme/combat_plume_contre_souffleur.mp4'
DM=eval(re.search(r"^DM=(\[.*?\])",open('/home/user/anime/shots/duel.py').read(),re.M|re.S).group(1)); L=[(n,k) for n,d in DM for k in range(int(round(d*30)))]
M=['%s/%s/%04d.jpg'%(O,n,k) for n,k in L if not os.path.exists('%s/%s/%04d.jpg'%(O,n,k))]
if M: raise SystemExit('%d images manquantes, ex. %s'%(len(M),M[0]))
FIN=24                                                                              # noir de fin : le son s'éteint
p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-i',O+'/duel.wav','-map','0:v','-map','1:a','-c:v','libx264','-preset','slow','-crf',os.environ.get('CRF','18'),'-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:a','aac','-b:a','256k','-shortest','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
for n,k in L:
    im=cv2.imread('%s/%s/%04d.jpg'%(O,n,k)); im=im if im.shape[:2]==(1920,1080) else cv2.resize(im,(1080,1920),interpolation=cv2.INTER_LANCZOS4); der=im; p.stdin.write(im.tobytes())
for j in range(FIN): p.stdin.write((der*(max(0,1-(j+1)/5))).astype(np.uint8).tobytes())
p.stdin.close(); p.wait()
q=json.loads(subprocess.run(['ffprobe','-v','error','-show_streams','-show_format','-of','json',OUT],capture_output=True,text=True).stdout); v=[s for s in q['streams'] if s['codec_type']=='video'][0]; a=[s for s in q['streams'] if s['codec_type']=='audio'][0]
print('%s : %sx%s, %s, %s images/s, vidéo %.2f s, son %.2f s, %.1f Mo'%(OUT,v['width'],v['height'],v['codec_name'],v['r_frame_rate'],float(v['duration']),float(a['duration']),int(q['format']['size'])/1e6))
# images noires, figées, ou sauts de lumière dans le fichier fini
c=cv2.VideoCapture(OUT); P=None; k=0; noir=[]; fige=[]; Y=[]
while True:
    ok,f=c.read()
    if not ok: break
    g=cv2.cvtColor(cv2.resize(f,(135,240),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY).astype(float); Y.append(g.mean())
    if k<len(L):
        if g.mean()<6: noir.append(k)
        if P is not None and np.abs(g-P).mean()<.10: fige.append(k)
    P=g; k+=1
print('%d images lues ; presque noires : %s ; figées : %s'%(k,noir[:20],fige[:20])); t=0
for n,d in DM: m=int(round(d*30)); print('   %s : lumière moyenne %.0f (min %.0f, max %.0f)'%(n,np.mean(Y[t:t+m]),np.min(Y[t:t+m]),np.max(Y[t:t+m]))); t+=m
