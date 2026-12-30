"""dessine le spectre et l'onde d'un fichier son ; affiche le niveau par demi-seconde"""
import soundfile as sf,numpy as np,cv2,sys
from scipy.signal import spectrogram
y,sr=sf.read(sys.argv[1]); m=y.mean(1); R=[float(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else []
f,t,S=spectrogram(m,sr,nperseg=4096,noverlap=3072); L=np.clip((10*np.log10(S+1e-12)+95)/70,0,1); fi=np.geomspace(40,16000,300); I=np.array([L[np.searchsorted(f,x)] for x in fi])[::-1]; im=cv2.applyColorMap((cv2.resize(I,(1400,420))*255).astype(np.uint8),cv2.COLORMAP_INFERNO)
w=np.full((180,1400,3),20,np.uint8); n=len(m)//1400
for i in range(1400): s=m[i*n:(i+1)*n]; cv2.line(w,(i,int(90-88*s.max())),(i,int(90-88*s.min())),(230,200,120),1)
for x in R: c=int(x/len(m)*sr*1400); cv2.line(w,(c,0),(c,180),(80,80,255),1); cv2.line(im,(c,0),(c,420),(255,255,255),1)
cv2.imwrite(sys.argv[2],np.concatenate([im,w])); print(np.round([20*np.log10(np.sqrt((m[int(i*sr*.5):int((i+1)*sr*.5)]**2).mean())+1e-9) for i in range(int(len(m)/sr*2))],1).tolist())
