"""Assemble l'épisode : images finales (ou essais), sous-titres, son -> MP4 1080x1920."""
import sys,os,glob,re,json,subprocess; sys.path[:0]=['/home/user/anime/eng','/home/user/anime/shots']
import numpy as np,cv2
from montage import decoupage
from stt import groupes,pose_txt
FPS=30; O='/home/user/anime/out'; PART=os.environ.get('PARTIE','p1'); T,PL=decoupage(PART)
PREF=dict(o43=.80,o47=.80,s04=.625,s08=.70,s23=.74,s45=.74,s50=.84,k1=.80,k3=.78,k6=.74,k7=.76)                                         # hauteur voulue par plan (sinon .76)
def visages(nom):
    p=O+'/visages/%s.json'%nom; return {int(k):v for k,v in json.load(open(p)).items()} if os.path.exists(p) else {}
_v={}
HAUT={'n01':.115,'n20':.12,'o26':.565}        # place imposée au sous-titre : en haut (la lettre de Maman, le feu caché sous la bougie), sur le chapeau noir du chef
FIXE=dict(o09=(80,.84),o17=(70,.535),o10=(0,.84),o13=(0,.84),o14=(0,.84),o21=(0,.84),o39=(0,.84))      # (à partir de l'image, hauteur) : place imposée, regardée image par image ; le texte reste en bas au lieu de sauter en haut entre deux blocs
def hauteur(nom,k0,k1,h):
    """place le bloc (hauteur h) hors des visages entre les images k0 et k1 du plan ; au-dessus du texte de TikTok"""
    if nom in FIXE and k0>=FIXE[nom][0]: return FIXE[nom][1]
    V=_v.setdefault(nom,visages(nom)); b=[r for k,L in V.items() if k0-2<=k<=k1+2 for r in L]; y0=PREF.get(nom,.76); C=([HAUT[nom]] if nom in HAUT else [])+sorted([.60+.01*i for i in range(25)],key=lambda y: abs(y-y0))+[.12+.01*i for i in range(30)]
    def touche(y): return sum(max(0,min(y+h/2,r[3]+.008)-max(y-h/2,r[1]-.008)) for r in b if r[2]>.12 and r[0]<.88)
    for y in C:
        if touche(y)<=0: return y
    return min(C,key=touche)
COUL=dict(plume=(255,255,255),yvon=(255,214,150),souffleur=(186,214,255),bete=(186,214,255),suie=(255,196,150),maman=(232,214,255))
def affiche(q):
    """mots à l'écran : la ponctuation isolée (« ! », « ? ») se colle au mot d'avant"""
    W=[list(x) for x in q['words']]; k=-1
    for w in q['text'].split():
        if re.sub(r'\W','',w): k+=1; W[k][0]=w
        elif w!='…' and k>=0: W[k][0]+='\u00a0'+w
    return [tuple(x) for x in W]
def blocs():
    """[(début, fin, texte, couleur)] : un bloc reste jusqu'au suivant s'il est proche"""
    L=[]
    for i,q in T.L.items():
        if i=='d04' and PART=='p1': continue                                                     # la lettre de Maman montre déjà la phrase, en grand
        for g,a,b in groupes(affiche(q)): L.append([a-.02,b+.14,g,COUL[q['sp']]])
    L.sort(key=lambda x: x[0])
    for x,y in zip(L,L[1:]):
        if y[0]-x[1]<.12: x[1]=y[0]
        x[1]=min(max(x[1],x[0]+.46),y[0])                                         # jamais un texte trop bref pour être lu
    for x in L:
        for c in [q[1] for q in PL]:
            if 0<x[1]-c<.20 and x[0]<c-.20: x[1]=c                                # pas de texte qui déborde de quelques images sur le plan suivant
    return L
def image(nom,k,final=True):
    """image k du plan ; à défaut de final, la plus proche image d'essai"""
    p='%s/%s/%04d.jpg'%(O,nom,k)
    if os.path.exists(p): im=cv2.imread(p)
    elif final: raise SystemExit('image manquante : '+p)
    else:
        F=sorted(glob.glob('%s/%s_essai/*.jpg'%(O,nom)))
        if not F: return np.full((1920,1080,3),30,np.uint8)
        im=cv2.imread(min(F,key=lambda f: abs(int(os.path.basename(f)[:4])-k)))
    return im if im.shape[1]==1080 else cv2.resize(im,(1080,1920),interpolation=cv2.INTER_CUBIC)
def morceau(a):
    """un tronçon muet : images k0 à k1 de la vidéo, sous-titres compris"""
    out,k0,k1,final,crf,preset=a; cv2.setNumThreads(1); from stt import lignes; B=blocs(); PO={}
    f=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-threads','1','-c:v','libx264','-preset',preset,'-crf',crf,'-pix_fmt','yuv420p','-vf','scale=out_color_matrix=bt709:out_range=tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-bf','2','-g','60',out],stdin=subprocess.PIPE)
    for i in range(k0,k1):
        t=i/FPS; nom,a,b=[p for p in PL if p[1]-1e-6<=t+1e-4<p[2]][0]; k=round((t-a)*FPS); im=image(nom,k,final).copy()
        for x,y,g,col in B:
            if x-1e-6<=t<y:
                if (nom,x) not in PO: PO[nom,x]=hauteur(nom,round((max(x,a)-a)*FPS),round((min(y,b)-a)*FPS),(len(lignes(g))*90+14)/1920)
                im=pose_txt(im,g,PO[nom,x],min(1,(t-x)*FPS/3+.34),coul=col)
        f.stdin.write(im.tobytes())
    f.stdin.close(); return f.wait()
def assemble(out,final=True,crf='17',preset='medium',son=None,plans=None):
    """quatre tronçons à la fois, coupés aux changements de plan, puis réunis avec le son"""
    from multiprocessing import get_context
    son=son or '/home/user/anime/audio/bande_%s.wav'%PART; P=[p for p in PL if plans is None or p[0] in plans]; t0=P[0][1]; t1=P[-1][2]; c=[round(p[1]*FPS) for p in P]+[round(t1*FPS)]; N=c[-1]-c[0]; C=[c[0]]
    for q in range(1,4): C.append(min(c,key=lambda x: abs(x-(c[0]+N*q/4))))
    C=sorted(set(C+[c[-1]])); D=out[:-4]+'_troncons'; os.makedirs(D,exist_ok=True); J=[('%s/%d.mp4'%(D,j),a,b,final,crf,preset) for j,(a,b) in enumerate(zip(C,C[1:]))]
    with get_context('fork').Pool(4) as po: R=po.map(morceau,J,1)
    assert not any(R),R; open(D+'/l.txt','w').write(''.join("file '%s'\n"%j[0] for j in J)); subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',D+'/l.txt','-ss','%.4f'%t0,'-t','%.4f'%(t1-t0),'-i',son,'-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','256k','-ar','48000','-movflags','+faststart',out],check=True)
    [os.remove(j[0]) for j in J]; os.remove(D+'/l.txt'); os.rmdir(D); print(out,N,'images %.1f s'%(N/FPS),flush=True)
if __name__=='__main__':
    m=sys.argv[1]
    if m=='brouillon': assemble('/home/user/anime/out/brouillon_%s.mp4'%PART,False,'25','veryfast',plans=sys.argv[2].split(',') if len(sys.argv)>2 else None)
    if m=='final': assemble('/home/user/anime/out/episode_%s.mp4'%PART,True)
    if m=='manque': n=0; L=[(p,sum(not os.path.exists('%s/%s/%04d.jpg'%(O,p,k)) for k in range(round((b-a)*FPS)))) for p,a,b in PL]; print('images à calculer : %d sur %d'%(sum(x for _,x in L),round(T.total*FPS))); print(' '.join('%s:%d'%x for x in L if x[1]))
    if m=='blocs': [print('%.2f-%.2f'%(a,b),g) for a,b,g,_ in blocs()]
