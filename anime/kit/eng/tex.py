import os as _os; _KIT=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
"""Procedural tileable textures (sRGB uint8). Each returns (albedo, height) or albedo."""
import numpy as np, cv2, math
from PIL import Image, ImageDraw, ImageFont
FONT=_KIT+'/fonts/'
def rng(s): return np.random.default_rng(s)
def hx(c): c=c.lstrip('#'); return np.array([int(c[i:i+2],16) for i in (0,2,4)],np.float32)
def blurw(a,s): 
    k=int(s*3)|1; p=k; b=np.pad(a,((p,p),(p,p))+((0,0),)*(a.ndim-2),mode='wrap'); return cv2.GaussianBlur(b,(0,0),s)[p:-p,p:-p]
def noise(n,s,seed=0,oct=4):
    r=rng(seed); o=np.zeros((n,n),np.float32); a=1.
    for k in range(oct):
        q=blurw(r.random((n,n)).astype(np.float32),max(.6,s/2**k)); q=(q-q.mean())/(q.std()+1e-6); o+=q*a; a*=.55
    return o/ (np.abs(o).max()+1e-6)
def u8(a): return np.clip(a,0,255).astype(np.uint8)
def shade(base,var,h=None,k=.0): a=base*(1+var[...,None]); return u8(a)
def cobble_fan(n=2048,seed=1,c1='#cbbfae',c2='#94909a',joint='#6b6156',cols=2,nb=8):
    """parisian fan paving: overlapping circles, rows drawn top to bottom"""
    im=np.zeros((n,n,3),np.float32); im[:]=hx(joint); H=np.zeros((n,n),np.float32); R=n/cols/2; C1,C2=hx(c1),hx(c2); rows=2*cols
    for row in range(-3,rows+3):
        cy=row*R; off=(row%2)*R
        for ci in range(-2,cols+2):
            cx=ci*2*R+off+R; r=np.random.default_rng(1000*(row%rows)+17*(ci%cols)+seed)
            cv2.circle(im,(int(cx),int(cy)),int(R),hx(joint).tolist(),-1); cv2.circle(H,(int(cx),int(cy)),int(R),0.,-1)
            for k in range(nb):
                w=R/nb; rr=R-(k+.5)*w; m=max(4,int(round(2*math.pi*rr/(w*1.12)))); ph=r.random()*6.28
                for i in range(m):
                    a0=ph+2*math.pi*i/m; a1=ph+2*math.pi*(i+1)/m; g=.075*w/rr; e=.085*w; mid=(a0+a1)/2; t=r.random(); col=(C1*(1-t)+C2*t)*(0.86+.26*r.random()); hgt=.75+.25*r.random()
                    q=np.array([(cx+ra*math.cos(a),cy+ra*math.sin(a)) for a,ra in ((a0+g,rr-w/2+e),(a0+g,rr+w/2-e),(mid,rr+w/2-e*.6),(a1-g,rr+w/2-e),(a1-g,rr-w/2+e),(mid,rr-w/2+e*.9))]); q=np.round(q).astype(np.int32)
                    if q[:,0].max()<-4 or q[:,0].min()>n+4 or q[:,1].max()<-4 or q[:,1].min()>n+4: continue
                    cv2.fillPoly(im,[q],col.tolist(),cv2.LINE_AA); cv2.fillPoly(H,[q],hgt)
    m=(H>.1).astype(np.float32); d=blurw(m,n/420); hh=blurw(H*np.clip((d-.45)*2.6,0,1),n/900); im=im*(1+noise(n,3,seed+3)[...,None]*.13); return u8(im),u8(hh*235)
def ashlar(n=1024,rows=8,cols=4,seed=2,c='#e9dcc0',joint='#b9a988',var=.1,rnd=.0):
    r=rng(seed); im=np.zeros((n,n,3),np.float32);im[:]=hx(joint);H=np.zeros((n,n),np.float32); h=n/rows; C=hx(c)
    for i in range(rows):
        w=n/cols; x=(i%2)*w/2
        for k in range(cols):
            x0=x+k*w; col=C*(1+var*(r.random()*2-1)); g=max(2,n/300)
            for dx in (-n,0): cv2.rectangle(im,(int(x0+g+dx),int(i*h+g)),(int(x0+w-g+dx),int((i+1)*h-g)),col.tolist(),-1); cv2.rectangle(H,(int(x0+g+dx),int(i*h+g)),(int(x0+w-g+dx),int((i+1)*h-g)),1.,-1)
    H=blurw(H,n/260); im=blurw(im,1.)*(1+noise(n,5,seed+1)[...,None]*.08); return u8(im),u8((H*.86+noise(n,4,seed+7)*.09+.05)*235)
def brick(n=1024,c='#c0583c',joint='#d9c9b2',seed=3,rows=16,cols=8): return ashlar(n,rows,cols,seed,c,joint,.2)
def plaster(n=1024,seed=4): a=noise(n,14,seed,5)*.5+noise(n,2.5,seed+1,2)*.5; return u8(247+a[...,None]*np.array([10,10,12])),u8(128+a*90)
def rooftile(n=1024,seed=5,cols=('#c8502e','#b8432a','#d9683a','#a83a26'),pattern=None,rows=10,k=10):
    """scale tiles; pattern(i,j)->palette idx for burgundy roofs. seamless"""
    r=rng(seed); im=np.zeros((n,n,3),np.float32);H=np.zeros((n,n),np.float32); h=n/rows;w=n/k; P=[hx(c) for c in cols]; 
    for i in range(rows+1,-3,-1):
        y0=i*h; ox=(i%2)*w/2
        for j in range(-1,k+1):
            ii=i%rows; jj=j%k; idx=r.integers(len(P)) if pattern is None else pattern(ii,jj)
            rs=np.random.default_rng(ii*977+jj*31+seed); col=P[idx]*(0.9+.2*rs.random()); cx=ox+(j+.5)*w
            for dx in (0,):
                x0=int(cx-w*.47);x1=int(cx+w*.47);yb=int(y0+h*1.18); 
                cv2.rectangle(im,(x0,int(y0-h*.2)),(x1,int(yb-w*.42)),col.tolist(),-1); cv2.ellipse(im,(int(cx),int(yb-w*.42)),(int(w*.47),int(w*.42)),0,0,180,col.tolist(),-1,cv2.LINE_AA)
                yy=np.arange(max(0,int(y0-h*.2)),min(n,yb)); 
                if len(yy):
                    ramp=(yy-(y0-h*.2))/(h*1.38); msk=np.zeros((n,n),np.uint8); cv2.rectangle(msk,(x0,int(y0-h*.2)),(x1,int(yb-w*.42)),255,-1); cv2.ellipse(msk,(int(cx),int(yb-w*.42)),(int(w*.47),int(w*.42)),0,0,180,255,-1)
                    sub=msk[yy[0]:yy[-1]+1]>0; rr=np.repeat(ramp[:,None],n,1).astype(np.float32); Hs=H[yy[0]:yy[-1]+1]; Hs[sub]=(.25+.7*rr)[sub]
    e=cv2.Laplacian(blurw(H,1.2),cv2.CV_32F); im=im*(1-np.clip(np.abs(e)*3,0,.45)[...,None])*(1+noise(n,6,seed+2)[...,None]*.1); return u8(im),u8(blurw(H,1.5)*235)
def planks(n=1024,rows=8,seed=6,c='#b9763f',dark='#5a3418',nails=True):
    r=rng(seed); im=np.zeros((n,n,3),np.float32);H=np.zeros((n,n),np.float32);h=n/rows;C=hx(c); X=np.arange(n)
    gr=noise(n,1.3,seed+5,1); gr=cv2.resize(gr[:,:n//16],(n,n),interpolation=cv2.INTER_CUBIC); gr=(gr-gr.mean())/(gr.std()+1e-6)
    for i in range(rows):
        cut=int(r.random()*n); col=[C*(.82+.36*r.random()) for _ in range(2)]; y0,y1=int(i*h),int((i+1)*h); g=max(2,n//340)
        xs=((X-cut)%n)<n//2; seg=np.where(xs[:,None],col[0],col[1]); im[y0:y1]=seg[None]; H[y0:y1]=1; H[y0:y0+g]=0;im[y0:y0+g]=hx(dark)
        for c0 in (cut,(cut+n//2)%n): a=np.arange(c0,c0+g)%n; H[y0:y1,a]=0; im[y0:y1,a]=hx(dark)
        if nails:
            for c0 in (cut,(cut+n//2)%n):
                for s in (-1,1):
                    for f in (.25,.75): cv2.circle(im,(int(c0+s*n*.018)%n,int(y0+h*f)),max(2,n//260),(60,42,30),-1,cv2.LINE_AA)
    im=im*(1+np.clip(gr,-2,2)[...,None]*.055); return u8(im),u8((blurw(H,1.4)*.9+gr*.02)*225)
def woodgrain(n=512,c='#8a5a34',seed=7): g=noise(n,1.3,seed,1); g=cv2.resize(g[:,:n//14],(n,n),interpolation=cv2.INTER_CUBIC); g=(g-g.mean())/(g.std()+1e-6); return u8(hx(c)*(1+np.clip(g,-2,2)[...,None]*.08)),u8(128+g*30)
def weave(n=256,k=32):
    y,x=np.mgrid[0:n,0:n]*2*math.pi*k/n; a=np.sin(x)*np.cos(y*.5)**2; b=np.sin(y)*np.cos(x*.5)**2; return u8(128+100*np.maximum(np.abs(np.sin(x/2))*((np.floor(y/2/math.pi*2)%2)),np.abs(np.sin(y/2))*((np.floor(x/2/math.pi*2)%2)))-40)
def knit(n=512,k=14):
    H=np.zeros((n,n),np.float32); w=n/k; h=w*.8; m=int(round(n/h)); h=n/m
    for i in range(-1,m+1):
        for j in range(k):
            for s in (-1,1):
                c=(int((j+.5+s*.22)*w),int((i+.5)*h)); cv2.ellipse(H,c,(int(h*.74),int(w*.19)),90+s*27,0,360,1.,-1,cv2.LINE_AA)
    d=cv2.distanceTransform((H>.5).astype(np.uint8),cv2.DIST_L2,5); return u8(np.sqrt(np.clip(d/d.max(),0,1))*230+10)
def wallpaper(n=1024,bg='#f3c9b8',c1='#d9566a',c2='#5a9a6a',c3='#f7e7c8',seed=8,k=4):
    S=2; im=Image.new('RGB',(n*S,n*S),tuple(int(v) for v in hx(bg))); d=ImageDraw.Draw(im); w=n*S/k
    for j in range(k): 
        d.rectangle([j*w+w*.0,0,j*w+w*.04,n*S],fill=tuple(int(v) for v in hx(c3)))
    for i in range(-1,k+1):
        for j in range(k):
            cx=(j+.52)*w; cy=(i+(.5 if j%2 else 0))*w+w*.25
            for a in range(6): t=a*math.pi/3; x,y=cx+math.cos(t)*w*.11,cy+math.sin(t)*w*.11; d.ellipse([x-w*.085,y-w*.085,x+w*.085,y+w*.085],fill=tuple(int(v) for v in hx(c1)))
            d.ellipse([cx-w*.07,cy-w*.07,cx+w*.07,cy+w*.07],fill=tuple(int(v) for v in hx(c3))); d.line([cx,cy+w*.2,cx,cy+w*.42],fill=tuple(int(v) for v in hx(c2)),width=int(w*.022))
            for s in (-1,1): d.ellipse([cx+s*w*.09-w*.075,cy+w*.27-w*.035,cx+s*w*.09+w*.075,cy+w*.27+w*.035],fill=tuple(int(v) for v in hx(c2)))
    return np.asarray(im.resize((n,n),Image.LANCZOS))
def tiles(n=512,k=4,c='#eaf4f2',c2=None,joint='#a9b8b6'):
    im=np.zeros((n,n,3),np.float32);im[:]=hx(joint);H=np.zeros((n,n),np.float32);w=n/k;g=max(2,n//170)
    for i in range(k):
        for j in range(k): col=hx(c2 if c2 and (i+j)%2 else c); cv2.rectangle(im,(int(j*w+g),int(i*w+g)),(int((j+1)*w-g),int((i+1)*w-g)),col.tolist(),-1); cv2.rectangle(H,(int(j*w+g),int(i*w+g)),(int((j+1)*w-g),int((i+1)*w-g)),1.,-1)
    return u8(im),u8(blurw(H,1.6)*230)
def grass(n=1024,c='#63b34a',c2='#4b9a3c',seed=9): a=noise(n,30,seed,3)*.5+.5; b=noise(n,1.4,seed+1,2); return u8((hx(c)*(1-a[...,None])+hx(c2)*a[...,None])*(1+b[...,None]*.22)),u8(128+b*110)
def asphalt(n=512,c='#59606e',seed=10): b=noise(n,1.2,seed,2); return u8(hx(c)*(1+b[...,None]*.12)),u8(128+b*90)
def stripes(a,b,n=64): im=np.zeros((n,n,3),np.uint8); im[:,:n//2]=hx(a); im[:,n//2:]=hx(b); return im
def checks(a,b,n=64): im=np.zeros((n,n,3),np.uint8); im[:]=hx(b); im[:n//2,:n//2]=hx(a); im[n//2:,n//2:]=hx(a); return im
def gingham(a,b='#ffffff',n=64): A,B=hx(a),hx(b); im=np.zeros((n,n,3),np.float32); im[:]=B; im[:n//2]=(im[:n//2]+A)/2; im[:,:n//2]=(im[:,:n//2]+A)/2; return u8(im)
def dots(bg,fg,n=256,k=4,r=.2):
    im=np.zeros((n,n,3),np.uint8); im[:]=hx(bg); w=n/k
    for i in range(k+1):
        for j in range(k+1): cv2.circle(im,(int((j+(.5 if i%2 else 0))*w),int((i+.25)*w)),int(w*r),hx(fg).tolist(),-1,cv2.LINE_AA)
    return im
def label(lines,w,h,bg='#ffffff',fg='#222222',font='Montserrat.ttf',sizes=None,wg=800,border=None,bw=10,rad=0,align='c',pad=20,grain=0,ls=1.05):
    im=Image.new('RGB',(w,h),tuple(int(v) for v in hx(bg))); d=ImageDraw.Draw(im)
    if border: d.rounded_rectangle([bw*.8,bw*.8,w-bw*.8,h-bw*.8],rad,outline=tuple(int(v) for v in hx(border)),width=bw)
    lines=[lines] if isinstance(lines,str) else lines; fs=[]
    for i,l in enumerate(lines):
        s=(sizes[i] if sizes else int(h*.7/len(lines)))
        while True:
            f=ImageFont.truetype(FONT+font,s)
            try: f.set_variation_by_axes([wg])
            except Exception: pass
            if d.textlength(l,font=f)<=w-2*pad or s<10: break
            s=int(s*.94)
        fs.append((f,s))
    tot=sum(s for _,s in fs)*ls; y=(h-tot)/2
    for l,(f,s) in zip(lines,fs):
        x={'c':(w-d.textlength(l,font=f))/2,'l':pad}[align]; a=f.getmetrics(); d.text((x,y+s*ls/2),l,font=f,fill=tuple(int(v) for v in hx(fg)),anchor='lm'); y+=s*ls
    a=np.asarray(im).astype(np.float32)
    if grain: a=a*(1+noise(max(w,h),3,5)[:h,:w,None]*grain)
    return u8(a)
