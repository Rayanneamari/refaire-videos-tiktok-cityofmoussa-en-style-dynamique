"""Premier extrait animé : la plongée, Plume, le Retour de flamme (son synthétisé, sans voix)."""
import sys,os,glob,math,subprocess; sys.path.insert(0,'/home/user/anime/eng')
import numpy as np
A='/home/user/anime/out'; OUT=A+'/extrait'; os.makedirs(OUT,exist_ok=True); D1,D2,D3,D4=3.0,4.4,2.8,1.5; T1,T2,T3,T4=0,D1,D1+D2,D1+D2+D3; TOT=T4+D4; H=T3+.44
from faces import *
def mots():
    from jeu import mots_auto
    a=mots_auto("Dans ce monde, chacun naît avec une bougie.",.12); b=mots_auto("Moi, c'est Plume. Et ma bougie… elle a pas de mèche.",.25); return a,b
def son(a,b):
    from son import F_,N,Piste,cordes,spic,cuivres,choeur,taiko,grosse,pizz,harpe,boite,impact,cymb,gonfle,glace,fouet,souffle,wind,flame,riser,crowd,cling,bourdon,wood,whoosh,rumble,coeur,maitre,bell,caisse,tic,rev,pop,creak,lp,hp,st,ar,SR,curve,flute_
    M=MA=Piste(TOT); E=EA=Piste(TOT); t2=T2+[x for m,x,_ in b if m=='Et'][0]; t3=T2+[x for m,x,_ in b if m=='elle'][0]
    # ---- A. la plongée : cordes qui galopent, thème aux cuivres
    q=.375; AC=[(0,4,'D2 A2 D3','D4 F4 A4 D5','D4 A4 F5'),(4,2,'A#1 F2 A#2','D4 F4 A#4 D5','D4 A#4 F5'),(6,2,'C2 G2 C3','E4 G4 C5 E5','E4 C5 G5')]; k=0
    for b0,nb,ba,ar_,ch in AC:
        n=F_(ar_); M.add(b0*q,cordes(F_(ba),nb*q+.05,.02,.10,.45,b0),.34); M.add(b0*q,choeur(F_(ch),nb*q+.12,'a',b0,.08,.20),.17+.02*b0)
        for i in range(nb*4): M.add(b0*q+i*q/4,spic([n[(0,1,2,3,2,1,2,1)[i%8]]],k,.15),(.20 if i%4 else .30)*(.75+.05*(b0+i/4)),.25*math.sin(k)); k+=1
    for b0,d,n in ((0,1.5,'D4 D3'),(1.5,.5,'F4 F3'),(2,2,'A4 A3'),(4,1.,'A#4 A#3'),(5,1.,'A4 F3'),(6,1.,'C5 C4'),(7,.9,'E5 C4')): M.add(b0*q,cuivres(F_(n),d*q+.06,int(b0*3),.9),.30)
    for b0,g in ((0,1.),(1.5,.6),(2,.8),(3,.7),(3.5,.55),(4,1.),(5,.7),(5.5,.6),(6,.95),(6.5,.6),(7,.8),(7.25,.6),(7.5,.8),(7.75,.7)): M.add(b0*q,taiko(62 if b0%2==0 else 74,1.2,int(b0*8)),.42*g)
    M.add(0,cymb(1.6,3),.12); M.add(1.6,gonfle(1.38,4),.10)
    E.add(0,wind(3.2,300,1500,3),.30); E.add(.0,whoosh(1.1,220,1700,.75,.8,2,(-.7,.4)),.34)                                 # nuages, puis la ville
    for t,p,g in ((.78,(-.9,.6),.42),(1.10,(.8,-.8),.36),(1.33,(-.8,.8),.40),(1.62,(.9,-.7),.48),(2.05,(-.6,.6),.50),(2.62,(-.2,.2),.60)): E.add(t,fouet(.42,int(t*50),p),g)
    E.add(1.45,crowd(1.2,10,'aoe',170,420,4,1.02,.7),.07); E.add(2.55,flame(.75,5,.25,.10),.34)
    M=MB=Piste(TOT); E=EB=Piste(TOT)
    # ---- B. Plume : cordes pincées, boîte à musique
    n=max(1,round((t2-T2)/.36)); q=(t2-T2)/n; ba=F_('F2 C3 A2 C3 F2 C3 A2 C3'); E.add(T2-.02,fouet(.35,31,(-.6,.6)),.34); E.add(T2+.02,pop(420,.12),.10); mel=[(0,'C5'),(.5,'A4'),(1,'F4'),(1.5,'A4'),(2,'C5'),(2.5,'D5'),(3,'C5'),(3.5,'A4'),(4,'F5'),(4.5,'C5')]
    for i in range(n):
        M.add(T2+i*q,pizz(ba[i%8],i),.62); 
        for f in F_('A3 C4 F4'): M.add(T2+(i+.5)*q,pizz(f,i+int(f)),.20)
        M.add(T2+(i+.5)*q,tic(i),.06)
    for x,f in mel:
        if x<n: M.add(T2+x*q,boite(N(f),int(x*4)),.20,.15); M.add(T2+x*q,flute_(N(f),.20,int(x*3)),.09,-.2)
    E.add(t2-.12,fouet(.34,41,(-.7,.5)),.52)
    for i,f in enumerate(F_('F4 A4 C5 F5 A5 C6 F6')): M.add(t2-.02+i*.036,harpe(f,i),.22,-.5+i*.16)
    M.add(t2+.24,cordes(F_('C5 E5 G5'),t3-t2+.20,.25,.12,.35,9,None,11.),.085); E.add(t2+.27,glace(.8,6),.20); E.add(t2+.27,cling(3),.05)                            # la bougie : petit éclat
    E.add(t3+.40,fouet(.34,43,(.6,-.6)),.46); d=[x for m,x,_ in b if m.startswith('mèche')][0]+T2; L=np.linspace(t3+.62,d+.05,4)
    for t,f in zip(L,F_('C4 B3 A#3 A3')): M.add(float(t),pizz(f,int(f)),.50); M.add(float(t),pizz(f/2,int(f)+1),.34)
    M.add(d+.36,pizz(N('F2'),5),.70); E.add(d+.36,wood(330,.2,3),.16); E.add(T2,crowd(4.2,7,'aoe',170,380,8,1.,.9),.018); E.add(d+.45,wind(1.2,260,700,9),.10)
    # ---- C. le souffle, puis le Retour de flamme
    M=MC=Piste(TOT); E=EC=Piste(TOT)
    E.add(T3-.10,wind(.75,500,2600,12),.80); E.add(T3-.06,whoosh(.62,240,3400,.86,.8,14,(-.8,.8)),.62); M.add(T3-.05,cordes(F_('D3 G#3 D4 D#4'),.52,.05,.03,.8,14,((0,.35),(1,1.)),13.),.40); M.add(T3-.08,riser(.50,260,4200,3),.20); E.add(T3+.02,coeur(1),.5)
    for y in (M,E): y.coupe(H-.05,H,.012,0.)
    E.add(H,impact(5),.85); E.add(H-.01,flame(3.1,7,.03,.7),.62); E.add(H,whoosh(1.0,300,3600,.18,.7,17,(-.4,.4)),.55)
    for i in range(4): E.add(H+.30+i*.53,whoosh(.55,260,1900,.5,.8,20+i,((-.9,.9),(.9,-.9))[i%2]),.30-.04*i)
    q=(T4-H)/6; AC=[(0,'D3 A3 D4 F4 A4','D2 D1','F4 A4 D5 F5','D5 F5 A5'),(2,'A#2 F3 A#3 D4 F4','A#1 A#0','F4 A#4 D5 F5','D5 F5 A#5'),(4,'C3 G3 C4 E4 G4','C2 C1','E4 G4 C5 E5','E5 G5 C6'),(6,'D3 A3 D4 F#4 A4 D5','D2 D1','F#4 A4 D5 F#5','F#5 A5 D6')]
    for b0,cu,ba,ar_,ch in AC:
        L=2*q+.05 if b0<6 else 1.4; M.add(H+b0*q,cuivres(F_(cu),L,b0,1.1,.02),.50); M.add(H+b0*q,cuivres(F_(ba)[:1],L,b0+9,.8,.02),.34); M.add(H+b0*q,cordes(F_(cu)[2:],L+.1,.03,.3,.8,b0),.26); M.add(H+b0*q,choeur(F_(ch),L+.15,'a',b0,.05,.35),.26); n=F_(ar_)
        for i in range(8 if b0<6 else 0): M.add(H+b0*q+i*q/4,spic([n[(0,2,1,3,2,3,1,2)[i%8]]],b0*8+i,.13),.17,.3*math.sin(i))
        M.add(H+b0*q,grosse(b0),.44 if b0<6 else .66)
    for b0,g in ((.75,.55),(1,.7),(1.5,.6),(1.75,.6),(2.75,.55),(3,.75),(3.5,.6),(3.75,.65),(4.5,.6),(5,.8),(5.25,.6),(5.5,.75),(5.75,.85)): M.add(H+b0*q,taiko(70 if b0%1 else 60,1.1,int(b0*9)),.40*g)
    for b0 in (1,3,5): M.add(H+b0*q,caisse(b0),.16)
    M.add(H,cymb(2.4,8),.20); M.add(T4,cymb(2.2,9),.24); M.add(H+4*q,gonfle(2*q,6),.12); E.add(T4,impact(9,.8),.62); E.add(T4,flame(1.3,19,.04,1.0),.26)
    y=0.
    for m,e,g,w,fin in ((MA,EA,.72,.14,T2+.03),(MB,EB,.95,.14,T3+.02),(MC,EC,1.12,.17,None)):
        m.rev(w,1.6,6500); e.rev(.08,1.2,7000)
        if fin: m.coupe(fin,TOT+9,.05); e.coupe(fin+.05,TOT+9,.10)
        y=y+(m.y*.92+e.y*.95)*g
    n=len(y); t=np.arange(n)/SR; y*=np.clip((TOT-t)/.45,0,1)[:,None]**1.2
    return maitre(y,OUT+'/son.wav')
def carton(k,n):
    """titre de fin : lettres de feu sur noir"""
    import cv2; from PIL import Image,ImageDraw,ImageFont
    W,H_=1080,1920; f=ImageFont.truetype('/home/user/anime/fonts/LilitaOne.ttf',212); a=Image.new('L',(W,H_),0); d=ImageDraw.Draw(a); y=640
    for l,s in (('RETOUR',222),('DE',120),('FLAMME',232)): f=ImageFont.truetype('/home/user/anime/fonts/LilitaOne.ttf',s); d.text((W/2-f.getlength(l)/2,y),l,font=f,fill=255); y+=int(s*1.02)
    a=np.asarray(a,np.float32)/255; u=k/n; s=1.08-.08*(1-(1-min(1,k/6))**3)+.02*u; M=np.float32([[s,0,W/2*(1-s)],[0,s,H_*.48*(1-s)]]); a=cv2.warpAffine(a,M,(W,H_)); g=np.clip((np.arange(H_)-620)/640,0,1)[:,None]; c=np.stack([.05+.35*(1-g),.42+.48*(1-g),np.ones_like(g)],-1); im=a[...,None]*c
    for r,q in ((14,.9),(46,.9),(130,.8)): b=cv2.GaussianBlur(cv2.resize(a,(W//4,H_//4)),(0,0),r/4); b=cv2.resize(b,(W,H_)); im=im+b[...,None]*np.array([.02,.28,1.])*q*(.9+.1*math.sin(k*1.7))
    r=np.random.default_rng(4)
    for i in range(70): x=r.uniform(0,W)+40*math.sin(k*.12+i); v=r.uniform(3,11); yy=(r.uniform(0,H_)-v*k)%H_; q=r.uniform(1.5,4.5); cv2.circle(im,(int(x),int(yy)),int(q)+1,(.10,.50,1.),-1,cv2.LINE_AA)
    fl=max(0,1-k/4)*.55; im=im*(1-fl)+np.array([.62,.86,1.])*fl; return (np.clip(im,0,1)*255).astype(np.uint8)
def video(a,b,vite=False):
    import cv2; from stt import groupes,pose_txt; FPS=30; L=[]
    for g,x,y in groupes(a): L.append((T1+x,T1+y+.12,g,.70))
    g2=groupes(b); t3=[x for m,x,_ in b if m=='elle'][0]
    tp=[x for m,x,_ in b if m=='de'][0]; g2=[q for q in g2 if q[1]<t3-.01]+[('elle a pas',t3,tp-.02),('de mèche.',tp,b[-1][2])]
    for g,x,y in g2: L.append((T2+x,T2+y+.16,g,.485 if x>=tp-.01 else .74))
    L+=[(T3+.02,T3+.30,'Retour…',.80),(T3+.31,T3+1.75,'de flamme !',.80)]
    for i in range(len(L)-1): 
        if L[i][1]>L[i+1][0]: L[i]=(L[i][0],L[i+1][0],*L[i][2:])
    n=round(TOT*FPS); p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-i',OUT+'/son.wav','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','256k','-ar','48000','-movflags','+faststart','-shortest',OUT+'/extrait.mp4'],stdin=subprocess.PIPE)
    for i in range(n):
        t=i/FPS; S=('a01',T1) if t<T2-1e-6 else ('a06',T2) if t<T3-1e-6 else ('c06',T3) if t<T4-1e-6 else None
        if S: im=cv2.imread('%s/%s/%04d.jpg'%(A,S[0],round((t-S[1])*FPS))); assert im is not None,(S,t); im=im if im.shape[1]==1080 else cv2.resize(im,(1080,1920),interpolation=cv2.INTER_CUBIC)
        else: im=carton(i-round(T4*FPS),n-round(T4*FPS))
        for x,y,g,h in L:
            if x-1e-6<=t<y: im=pose_txt(im,g,h,min(1,(t-x)*FPS/3+.34))
        p.stdin.write(im.tobytes())
    p.stdin.close(); p.wait(); return n
if __name__=='__main__':
    a,b=mots(); m=sys.argv[1]
    if m=='mots': print(a); print(b); from stt import groupes; print(groupes(a),groupes(b))
    if m in ('son','tout'): print('sonie %.1f LUFS, crête %.1f dBFS'%son(a,b))
    if m in ('video','tout'): print(video(a,b),'images')
