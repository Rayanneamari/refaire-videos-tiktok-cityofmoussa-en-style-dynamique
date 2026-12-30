"""Block characters (rig + faces) for styles A and B."""
from engine import *
import random as _r
def ez(t,a=0.,b=1.): t=min(1,max(0,(t-a)/(b-a+1e-9))); return t*t*(3-2*t)
def eo(t,a=0.,b=1.): t=min(1,max(0,(t-a)/(b-a+1e-9))); return 1-(1-t)**3
def ei(t,a=0.,b=1.): t=min(1,max(0,(t-a)/(b-a+1e-9))); return t**3
def back(t,a=0.,b=1.,s=1.7): t=min(1,max(0,(t-a)/(b-a+1e-9))); u=t-1; return 1+u*u*((s+1)*u+s)
def elastic(t,a=0.,b=1.): 
    t=min(1,max(0,(t-a)/(b-a+1e-9))); return 1.0 if t>=1 else (0. if t<=0 else 1-math.exp(-6*t)*math.cos(t*14))
def mix(a,b,t): return a+(b-a)*t
def bump(t,a,b): return math.sin(math.pi*min(1,max(0,(t-a)/(b-a+1e-9))))
def nz(t,s=0): return (math.sin(t*1.7+s*12.9)+math.sin(t*2.9+s*7.3)*.6+math.sin(t*4.7+s*3.1)*.3)/1.9
P0=dict(z=0,rx=0,ry=0,rz=0,hx=0,hy=0,hz=0,sL=6,oL=6,tL=0,eL=10,sR=6,oR=6,tR=0,eR=10,gL=0,uL=2,kL=0,gR=0,uR=2,kR=0)
def pose(**k): p=dict(P0); p.update(k); return p
def blend(a,b,t): return {k:mix(a[k],b[k],t) for k in P0}
class A:  # anim helpers -> pose dicts
    @staticmethod
    def idle(t,s=0,**k): b=math.sin(t*2.6+s); return pose(**{**dict(z=.0,rx=1+b*.8,sL=5+b*3,sR=5-b*2,oL=7+b,oR=7+b,eL=12+b*2,eR=12+b*2,hx=b*1.2,hz=4*nz(t*.5,s)),**k})
    @staticmethod
    def walk(t,sp=1.,s=0,**k):
        a=t*2*math.pi*1.7*sp+s; q=math.sin(a); c=math.cos(a); return pose(**{**dict(z=abs(c)*.035,rx=4,rz=-6*q,hz=4*q,gL=30*q,gR=-30*q,kL=max(0,-c)*38,kR=max(0,c)*38,sL=-30*q,sR=30*q,eL=22,eR=22,oL=5,oR=5),**k})
    @staticmethod
    def run(t,sp=1.,s=0,**k):
        a=t*2*math.pi*2.7*sp+s; q=math.sin(a); c=math.cos(a); return pose(**{**dict(z=abs(c)*.09,rx=14,rz=-10*q,hx=-8,gL=52*q,gR=-52*q,kL=20+max(0,-c)*70,kR=20+max(0,c)*70,sL=-55*q,sR=55*q,eL=80,eR=80,oL=8,oR=8),**k})
    @staticmethod
    def flail(t,s=0,k=1.,**kw): return pose(**{**dict(sL=95+60*nz(t*3,s)*k,oL=45+30*nz(t*2.6,s+1)*k,eL=25+25*nz(t*3.3,s+2),sR=95+60*nz(t*3.1,s+3)*k,oR=45+30*nz(t*2.7,s+4)*k,eR=25+25*nz(t*3.2,s+5),gL=25*nz(t*2.4,s+6)*k,gR=25*nz(t*2.5,s+7)*k,uL=12,uR=12,kL=25+25*nz(t*2,s+8),kR=25+25*nz(t*2.2,s+9),hx=8*nz(t*2,s),hy=8*nz(t*1.5,s+2)),**kw})
    @staticmethod
    def drift(t,s=0,**k): return A.flail(t*.42,s,.55,**k)
    @staticmethod
    def cheer(t,s=0,**k): b=abs(math.sin(t*7+s)); return pose(**{**dict(z=b*.12,sL=178+5*math.sin(t*9+s),sR=178+5*math.cos(t*9+s),oL=46+8*math.sin(t*9+s),oR=46+8*math.cos(t*9+s),eL=6,eR=6,kL=(1-b)*14,kR=(1-b)*14,gL=(1-b)*8,gR=(1-b)*8,hx=-8),**k})
def _eyem():
    return None
class Kit:
    """shared meshes"""
    def __init__(s,e):
        s.e=e; M=e.M; h=e.mesh
        M('eyew','#ffffff',rough=.18,coat=1.); M('eyek','#120d14',rough=.12,coat=1.); M('eyehl','#ffffff',unlit=True,emi_k=1.5); M('ink','#07070c',unlit=True); M('eyeln','#2a1a1c',rough=.5); M('mline','#4a1f1c',rough=.5); M('min','#5e1420',rough=.5); M('tongue','#f0788a',rough=.35); M('teeth','#fffaf0',rough=.25,coat=.5); M('blush','#f48a86',rough=.7); M('freck','#b8714e',rough=.8)
        s.eyew=h(sphere(1,24,'eyew',.088,.022,.104)); s.eyek=h(sphere(1,20,'eyek',.047,.014,.060)); s.hl=h(sphere(1,10,'eyehl',.016,.006,.019)); s.ring=h(extrude(ell(0,0,.100,.116).difference(ell(0,0,.086,.102)),.008,0,'eyeln'))
        s.eyeB=h(join([sphere(1,24,'eyek',.058,.014,.092),sphere(1,12,'eyehl',.019,.006,.026).at(-.018,-.0125,.036),sphere(1,10,'eyehl',.010,.005,.012).at(.018,-.0125,-.030)]))
        st=lambda pts,w,mat='mline',d=.010: extrude(stroke(pts,w),d,.003,mat)
        s.closed=h(st(arcpts(0,.012,.075,.045,195,345),.020,'eyeln')); s.happy=h(st(arcpts(0,-.035,.075,.075,20,160),.022,'eyeln')); s.lineeye=h(st([(-.07,0),(.07,0)],.020,'eyeln'))
        s.lid=h(extrude(ell(0,0,.099,.115).intersection(rrect(0,.105,.3,.17)),.030,.008,'skin')); s.lidA=h(extrude(ell(0,0,.099,.115).intersection(affinity.rotate(rrect(0,.12,.36,.17),-18,origin=(0,.0))),.030,.008,'skin'))
        s.brow=h(extrude(rrect(0,0,.135,.034,.016),.014,.005,'hair')); s.browB=h(extrude(rrect(0,0,.16,.050,.012),.018,.006,'hair'))
        m={}
        m['smile']=st(arcpts(0,.05,.10,.085,212,328),.020); m['small']=st(arcpts(0,.03,.055,.045,212,328),.018); m['flat']=st([(-.06,0),(.06,0)],.018); m['sad']=st(arcpts(0,-.07,.075,.06,35,145),.020); m['smirk']=st([(-.06,-.012),(0,-.008),(.05,.012),(.075,.034)],.019)
        m['wavy']=st([(x,.014*math.sin(x*75)) for x in np.linspace(-.075,.075,26)],.017)
        def opn(w,hh,flatk=0.,teeth=True,tong=True):
            a=np.linspace(0,2*math.pi,48,endpoint=False); y=np.sin(a); y=np.where(y>0,y*(1-flatk),y); p=Polygon(np.stack([np.cos(a)*w,y*hh],1)); g=[extrude(p.buffer(.011),.008,.002,'mline'),extrude(p,.011,0,'min')]
            if tong: g.append(extrude(p.buffer(-.004).intersection(ell(0,-hh*.95,w*.72,hh*.62)),.0135,.001,'tongue'))
            if teeth: g.append(extrude(p.buffer(-.003).intersection(rrect(0,hh*(1-flatk)*.86,w*2,hh*.42)),.0145,.001,'teeth'))
            return join(g)
        m['open']=opn(.085,.078,.72); m['laugh']=opn(.115,.105,.86); m['talk']=opn(.062,.046,.4,True,False); m['talk2']=opn(.075,.062,.55); m['o']=opn(.042,.055,0,False,False); m['oo']=opn(.062,.085,0,False,True); m['scream']=opn(.098,.120,.25)
        g=rrect(0,0,.24,.088,.04); m['grin']=join([extrude(g.buffer(.010),.008,.002,'mline'),extrude(g,.011,.002,'teeth')]+[extrude(rrect(x,0,.007,.088),.0125,0,'mline') for x in (-.075,-.025,.025,.075)]+[extrude(rrect(0,0,.24,.006),.0125,0,'mline')])
        s.mouth={k:h(v) for k,v in m.items()}; s.mm=m
        s.blush=h(sphere(1,16,'blush',.055,.006,.034)); s.freck=h(join([sphere(1,8,'freck',.0085,.004,.0085).at(x,0,z) for x,z in ((-.03,.01),(0,-.012),(.03,.012),(.052,-.010),(-.05,-.014))]))
class Char:
    def __init__(s,kit,name,skin='#f2c39b',hair='#5a3522',top='#d8463c',pants='#3f6bb0',shoes='#f4f4f0',sleeve=None,scale=1.,wide=1.,head=1.,hairm=None,style='A',bump='weave',short=False,legc=None,extra=None,deco=None,eye='A',brow=True,gls=None,topm=None,skirt=None,freckles=False,blush=False,collar=None,long=False,headshape=None,sock=None,shoem=None,handm=None):
        e=kit.e; s.k=kit; s.name=name; s.sc=scale; s.wide=wide; s.hs=head; s.style=style; s.eyeS=eye; s.browS=brow; s.freck=freckles; s.blush=blush; n=name; M=e.M
        M(n+'_skin',skin,rough=.55,coat=.12,wrap=.12); M(n+'_hair',hair,rough=.5,coat=.15); bk=dict(bump=bump,bump_k=.35,uvs=3.) if bump and bump in e.tex else {}
        if topm: M(n+'_top',**topm)
        else: M(n+'_top',top,rough=.78,**bk)
        M(n+'_slv',**(topm if topm and sleeve is None else dict(color=sleeve or top,rough=.78,**bk))); M(n+'_pants',pants,rough=.8,**bk); M(n+'_shoe',shoes,rough=.5,coat=.3); M(n+'_sole','#f2efe6',rough=.6); M(n+'_sock',sock or '#f2efe6',rough=.8)
        s.pal={'skin':n+'_skin','hair':n+'_hair','top':n+'_top','slv':n+'_slv','pants':n+'_pants','shoe':n+'_shoe','sole':n+'_sole','sock':n+'_sock','leg':(n+'_skin') if short else (n+'_pants')}
        w=.78*wide; d=.44*(1+(wide-1)*.8); s.w=w; s.d=d; s.tz=.72 if not long else .84; L=s.tz/2; s.L=L; s.th=.80; aw=.265; s.aw=aw
        parts={}
        parts['torso']=join([box(w,d,s.th,.075,2,'top').at(0,0,s.th/2),box(w*.985,d*.985,.14,.05,1,'pants').at(0,0,.05)]+([extrude(collar_poly(),.03,.01,collar).at(0,-d/2+.005,s.th-.10)] if collar else []))
        lw=w/2-.012
        parts['thigh']=box(lw,.37,L+.10,.06,2,'pants').at(0,0,-L/2+.0)
        shin=[box(lw*.97,.355,L-.02,.055,2,'leg').at(0,0,-L/2+.03)]
        if short: shin=[box(lw*.90,.33,L-.02,.055,2,'leg').at(0,0,-L/2+.03),box(lw*.93,.34,.10,.03,1,'sock').at(0,0,-L+.16)]; parts['thigh']=join([box(lw,.37,L+.10,.06,2,'pants').at(0,0,-L/2)])
        shin.append(shoem if shoem is not None else join([box(lw*1.0,.47,.135,.055,2,'shoe').at(0,-.05,-L+.085),box(lw*1.02,.485,.045,.018,1,'sole').at(0,-.05,-L+.0225)])); parts['shin']=join(shin)
        parts['uarm']=box(aw,.30,.46,.065,2,'slv').at(0,0,-.16)
        hand=join([box(aw*.94,.285,.20,.07,2,'skin').at(0,0,-.36),box(.085,.10,.13,.04,2,'skin').at(0,-.155,-.33)]) if handm is None else handm
        parts['farm']=join([box(aw*1.0,.30,.31,.06,2,'slv').at(0,0,-.10),hand])
        hw,hd,hh=(.68,.60,.62) if headshape is None else headshape; s.hw,s.hd,s.hh=hw,hd,hh
        parts['head']=join([box(hw,hd,hh,.105,3,'skin').at(0,0,hh/2),box(.07,.15,.14,.03,2,'skin').at(-hw/2-.018,.0,hh*.45),box(.07,.15,.14,.03,2,'skin').at(hw/2+.018,.0,hh*.45),box(.30,.26,.10,.03,1,'skin').at(0,0,-.02)]+([hairm(hw,hd,hh)] if callable(hairm) else ([hairm] if hairm is not None else [])))
        if skirt is not None: parts['skirt']=skirt
        s.parts=parts; s.extra=extra or {}   # joint -> list of Mesh merged into that part
        for j,ms in s.extra.items():
            if j in parts: parts[j]=join([parts[j]]+list(ms))
            else: parts[j]=join(list(ms))
        s.h={k:e.mesh(v) for k,v in parts.items()}
        s.gls=None if gls is None else e.mesh(gls)
        s.att=[]   # (joint, handle, local xf, palette) dynamic attachments
    def mats(s,M,p):
        """joint matrices"""
        k=s.sc; B=M@S(k); hip=B@T(0,0,s.tz+p['z']); o={}; tor=hip@RZ(p['rz'])@RY(p['ry'])@RX(p['rx']); o['torso']=tor; o['skirt']=hip@RZ(p['rz']*.5)
        hk=s.hs; o['head']=tor@T(0,-.005,s.th+.012)@RZ(p['hz'])@RY(p['hy'])@RX(p['hx'])@S(hk); lx=s.w/4
        for sd,x in (('L',-1),('R',1)):
            sh=tor@T(x*(s.w/2+s.aw/2+.008),0,s.th-.115)@RY(-x*p['o'+sd])@RX(-p['s'+sd])@RZ(x*p['t'+sd]); o['uarm'+sd]=sh; o['farm'+sd]=sh@T(0,0,-.34)@RX(-p['e'+sd])
            th=hip@T(x*lx,0,.02)@RY(-x*p['u'+sd])@RX(-p['g'+sd]); o['thigh'+sd]=th; o['shin'+sd]=th@T(0,0,-s.L)@RX(p['k'+sd])
        return o
    def draw(s,sc,M,p=None,face=None,mask=7,id=1,pal=None):
        p=p or P0; o=s.mats(M,p); P=dict(s.pal); star=bool(pal) and '*' in pal
        if star: P=dict(pal)
        elif pal: P.update(pal)
        P=tuple(sorted(P.items())); mir=S(-1,1,1)
        for j in ('torso','head','skirt'):
            if j in s.h: sc.add(s.h[j],o[j],P,mask,id)
        PR=P if getattr(s,'palR',None) is None or star else tuple(sorted({**dict(P),**s.palR}.items()))
        for j in ('uarm','farm','thigh','shin'):
            sc.add(s.h[j],o[j+'L']@(mir if j=='farm' else np.eye(4)),P,mask,id); sc.add(s.h[j],o[j+'R'],PR,mask,id)
        for j,h,x,q in s.att:
            pp=dict(pal) if star else {**s.pal,**(q or {})}; sc.add(h,o[j]@x,pp,mask,id)
        s.face(sc,o['head'],face or {},P,mask,id); return o
    def face(s,sc,H,f,P,mask,id):
        k=s.k; y=-s.hd/2; ex=f.get('ex',.150); ez0=f.get('ez',s.hh*.535); st=f.get('eyes','open'); gx,gz=f.get('gaze',(0,0)); es=f.get('es',1.); A=lambda h,x,yy,z,m=None: sc.add(h,H@T(x,y+yy,z)@(m if m is not None else np.eye(4)),P,mask&~SHAD,id)
        for sd in (-1,1):
            x=sd*ex; e1=st[0 if sd<0 else 1] if isinstance(st,tuple) else st
            if e1 in('open','wide','half','angry','tiny'):
                q=es*(1.18 if e1=='wide' else 1.)
                if s.eyeS=='A':
                    A(k.eyew,x,-.002,ez0,S(q,1,q)); A(k.ring,x,-.001,ez0,S(q,1,q)); g=.72 if e1 in('wide','tiny') else 1.
                    px=x+gx*.040*q; pz=ez0+gz*.040*q; A(k.eyek,px,-.0165,pz,S(q*g,1,q*g)); A(k.hl,px-.014*q,-.0285,pz+.020*q,S(q))
                    if e1=='half': A(k.lid,x,-.004,ez0,S(q,1,q))
                    if e1=='angry': A(k.lidA,x,-.004,ez0,S(q*sd*1.,1,q) if sd>0 else S(-q,1,q)@S(1))
                else:
                    if e1=='wide': A(k.eyew,x,-.002,ez0,S(q*1.02,1,q*1.02)); A(k.ring,x,-.001,ez0,S(q*1.02,1,q*1.02)); A(k.eyek,x+gx*.03,-.0165,ez0+gz*.03,S(.62)); A(k.hl,x-.01,-.0285,ez0+.016,S(.8))
                    else:
                        A(k.eyeB,x+gx*.022,-.004,ez0+gz*.022,S(q,1,q))
                        if e1=='half': A(k.lid,x,-.004,ez0+.012,S(q*.9,1,q*.95))
                        if e1=='angry': A(k.lidA,x,-.004,ez0+.012,S(q*.9*(1 if sd>0 else -1),1,q*.95))
            elif e1=='closed': A(k.closed,x,0,ez0-.01,S(es,1,es))
            elif e1=='happy': A(k.happy,x,0,ez0,S(es,1,es))
            elif e1=='line': A(k.lineeye,x,0,ez0,S(es,1,es))
            if s.browS:
                ba=f.get('ba',0); bz=f.get('bz',0); A(k.brow if s.style=='A' else k.browB,x,0,ez0+.150*es+bz*.03,RY(sd*ba))
        m=f.get('mouth','small'); 
        if m: A(k.mouth[m],f.get('mx',0),0,s.hh*.215+f.get('mz',0),S(f.get('ms',1.),1,f.get('ms',1.)))
        if s.blush or f.get('blush'): A(k.blush,-ex-.085,-.001,s.hh*.33); A(k.blush,ex+.085,-.001,s.hh*.33)
        if s.freck: A(k.freck,-ex-.03,0,s.hh*.34); A(k.freck,ex+.03,0,s.hh*.34)
        if s.gls is not None: sc.add(s.gls,H@T(0,y,ez0),P,mask,id)
    def bake(s,p,face='open',mouth='smile'):
        """single mesh of the whole character in one pose (crowds)"""
        o=s.mats(np.eye(4),p); ms=[]; mir=S(-1,1,1)
        for j in ('torso','head','skirt'):
            if j in s.parts: ms.append(s.parts[j].xf(o[j]))
        for j in ('uarm','farm','thigh','shin'): ms.append(s.parts[j].xf(o[j+'L']@(mir if j=='farm' else np.eye(4)))); ms.append(s.parts[j].xf(o[j+'R']))
        H=o['head']; y=-s.hd/2; z=s.hh*.535; ew=sphere(1,12,'eyew',.088,.022,.104); ek=sphere(1,10,'eyek',.047,.014,.060)
        for sd in (-1,1):
            if face=='happy': ms.append(extrude(stroke(arcpts(0,-.035,.075,.075,20,160,8),.024,3),.010,0,'eyeln').xf(H@T(sd*.15,y,z)))
            elif s.eyeS=='A': ms+=[ew.xf(H@T(sd*.15,y-.002,z)),ek.xf(H@T(sd*.15,y-.0165,z))]
            else: ms.append(sphere(1,14,'eyek',.058,.014,.092).xf(H@T(sd*.15,y-.004,z)))
            ms.append(box(.135,.014,.034,.006,1,'hair').xf(H@T(sd*.15,y-.007,z+.15)))
        ms.append(s.k.mm[mouth].xf(H@T(0,y,s.hh*.215))); return join(ms)
def collar_poly(): return unary_union([Polygon([(-.20,.11),(0,-.05),(-.02,.12)]),Polygon([(.20,.11),(0,-.05),(.02,.12)])])
# --- hair library: functions (hw,hd,hh)->Mesh in head space
def hair_short(w,d,h): return join([box(w+.05,d+.05,.20,.07,2,'hair').at(0,.0,h-.045),box(w+.05,.16,h*.62,.06,2,'hair').at(0,d/2-.045,h*.62),box(.075,d*.62,.26,.03,2,'hair').at(-w/2-.005,.09,h*.72),box(.075,d*.62,.26,.03,2,'hair').at(w/2+.005,.09,h*.72)]+[box(.15,.10,.13,.045,2,'hair').ry(a).at(x,-d/2-.012,h-.085) for x,a in ((-.24,8),(-.10,-6),(.05,7),(.20,-9))])
def hair_messy(w,d,h):
    r=_r.Random(4); g=[box(w+.05,d+.05,.20,.07,2,'hair').at(0,.0,h-.03),box(w+.05,.16,h*.62,.06,2,'hair').at(0,d/2-.045,h*.62)]
    for i in range(17): a=r.uniform(-1,1)*w*.46; b=r.uniform(-1,1)*d*.46; g.append(box(.17,.17,.22,.05,2,'hair').xf(T(a,b,h+.055)@RX(r.uniform(-32,32)+b*-50)@RY(r.uniform(-28,28)+a*50)@RZ(r.uniform(0,90))))
    for i in range(6): x=-w*.42+i*w*.168; g.append(box(.13,.12,.18,.045,2,'hair').xf(T(x,-d/2-.012,h-.085)@RY(r.uniform(-22,22))@RX(-8)))
    for s in (-1,1): g.append(box(.08,d*.6,.26,.03,2,'hair').at(s*(w/2+.005),.09,h*.70))
    return join(g)
def hair_curly(w,d,h,k=1.):
    r=_r.Random(7); g=[]
    for i in range(60):
        a=r.uniform(-1,1);b=r.uniform(-1,1); x=a*w*.52;y=b*d*.5+.03; z=h+.02+.07*(1-a*a)*(1-b*b)-(.20*max(0,b)); g.append(sphere(r.uniform(.075,.115)*k,10,'hair',rings=7).at(x,y,z))
    for i in range(26): a=r.uniform(-1,1); g.append(sphere(r.uniform(.07,.10)*k,10,'hair',rings=7).at(a*w*.50,d*.5,h*r.uniform(.35,.95)))
    for s in (-1,1):
        for i in range(7): g.append(sphere(r.uniform(.06,.085)*k,10,'hair',rings=7).at(s*w*.52,r.uniform(-.05,.28),h*r.uniform(.5,.98)))
    return join(g)
def hair_bun(w,d,h):
    g=[box(w+.06,d+.05,.20,.085,3,'hair').at(0,.01,h-.03),box(w+.06,.17,h*.70,.07,2,'hair').at(0,d/2-.045,h*.60),sphere(.175,24,'hair',1,1,.92).at(0,.05,h+.19),torus(.125,.045,24,10,'hair').at(0,.05,h+.075)]
    for s in (-1,1): g.append(box(.085,d*.74,.34,.035,2,'hair').at(s*(w/2+.008),.05,h*.66)); g.append(sphere(1,16,'hair',.17,.075,.10).ry(s*20).at(s*.17,-d/2-.005,h-.05))
    return join(g)
def hair_long(w,d,h): return join([hair_short(w,d,h),box(w+.07,.20,.78,.08,2,'hair').at(0,d/2-.01,h*.24),box(.10,.30,.60,.04,2,'hair').at(-w/2-.025,.10,h*.36),box(.10,.30,.60,.04,2,'hair').at(w/2+.025,.10,h*.36)])
def hair_puffs(w,d,h): return join([box(w+.04,d+.04,.16,.07,2,'hair').at(0,.01,h-.03),box(w+.04,.14,h*.6,.06,2,'hair').at(0,d/2-.04,h*.62)]+[hair_ball(.21).at(s*(w/2+.06),.06,h+.05) for s in (-1,1)])

def hair_ball(R,n=26,seed=3):
    r=_r.Random(seed); g=[sphere(R*.84,16,'hair')]
    for i in range(n): z=1-2*(i+.5)/n; a=i*2.39996; q=math.sqrt(1-z*z); g.append(sphere(R*.36,9,'hair',rings=6).at(q*math.cos(a)*R*.78,q*math.sin(a)*R*.78,z*R*.78))
    return join(g)
def hair_side(w,d,h): return join([box(.09,d*.62,.24,.04,2,'hair').at(s*(w/2+.008),.06,h*.60) for s in (-1,1)]+[box(w+.03,.11,.24,.045,2,'hair').at(0,d/2-.005,h*.60)])
def hair_spike(w,d,h): return join([box(w+.05,d+.05,.16,.06,2,'hair').at(0,0,h-.04),box(w+.05,.15,h*.6,.06,2,'hair').at(0,d/2-.045,h*.62)]+[cone(.11,.30,.01,10,'hair').xf(T(x*w*.4,y*d*.36,h-.02)@RX(-y*24)@RY(x*24)) for x in (-1,-.33,.33,1) for y in (-1,0,1)])
def hat_top(c='hat',b='hatb',r=.30,hh=.42): return lambda w,d,h: join([hair_side(w,d,h),lathe([(0,h-.02),(r+.20,h-.02,.02),(r+.20,h+.025,.02),(r,h+.03,.02),(r+.02,h+hh,.03),(0,h+hh)],40,c),lathe([(r+.004,h+.03),(r+.016,h+.035,.008),(r+.018,h+.12,.008),(r+.006,h+.125)],40,b)])
def hat_bowler(c='hat',b='hatb'): return lambda w,d,h: join([hair_side(w,d,h),lathe([(0,h-.02),(.47,h-.02,.02),(.49,h+.02,.02),(.33,h+.035,.03),(.325,h+.14,.05),(.26,h+.27,.10),(0,h+.31)],40,c),lathe([(.332,h+.035),(.342,h+.04,.006),(.340,h+.10,.006),(.328,h+.105)],40,b)])
def hat_straw(c='straw',b='hatb'): return lambda w,d,h: join([hair_side(w,d,h),lathe([(0,h-.03),(.66,h-.05,.02),(.68,h-.02,.02),(.36,h+.03,.04),(.33,h+.22,.06),(0,h+.25)],40,c),lathe([(.362,h+.03),(.374,h+.035,.006),(.362,h+.10,.006),(.35,h+.105)],40,b)])
def hat_cap(c='capc',back=False): return lambda w,d,h: join([hair_side(w,d,h),box(w+.07,d+.07,.24,.10,3,c).at(0,0,h-.02),box(w*.86,.30,.05,.022,2,c).at(0,(1 if back else -1)*(d/2+.13),h-.09),sphere(.035,12,c).at(0,0,h+.10)])
def hat_beanie(c='bean',c2='bean2'): return lambda w,d,h: join([hair_side(w,d,h),box(w+.07,d+.07,.30,.14,4,c).at(0,0,h+.0),box(w+.11,d+.11,.13,.05,2,c2).at(0,0,h-.12),hair_ball(.12).m(c2).at(0,0,h+.22)])
def glasses(col='gls',r=.118,ex=.150,rim=.014,lens='lens'): return join([torus(r,rim,28,8,col).rx(90).at(s*ex,-.035,0) for s in (-1,1)]+[tube([(-.036,-.036,.02),(0,-.040,.034),(.036,-.036,.02)],rim*.8,6,col)]+[tube([(s*(ex+r),-.034,.01),(s*(ex+r+.06),.0,.015),(s*(ex+r+.075),.22,.01)],rim*.8,6,col) for s in (-1,1)])
def scarf(c='scarf',w=.78,d=.44): return join([tube([(math.cos(a)*(.36),math.sin(a)*.30,.0) for a in np.linspace(0,2*math.pi,33)[:-1]],.095,12,c,closed=True,flat=.9),tube([(math.cos(a)*(.33),math.sin(a)*.28,.08) for a in np.linspace(0,2*math.pi,33)[:-1]],.075,12,c,closed=True,flat=.9)])
def tail(L=.55,c='scarf',w=.17,seg=1): return join([box(w,.05,L,.022,2,c).at(0,0,-L/2)]+[cyl(.010,.09,.002,6,c).at(-w/2+.02+i*(w-.04)/5,0,-L-.07) for i in range(6)])
def phones(c='ph',c2='ph2',w=.68,h=.62): return join([torus(w/2+.055,.030,28,8,c,arc=180).rx(90).at(0,.03,h*.52).sc(1,1,1.0)]+[join([cyl(.125,.075,.02,24,c).ry(90*s),cyl(.085,.012,.004,20,c2).ry(90*s).at(s*.074,0,0),cyl(.115,.05,.02,24,'pad').ry(-90*s)]).at(s*(w/2+.045),.03,h*.46) for s in (-1,1)])
def moustache(c='hair',k=1.): return join([tube([(0,-.02,0),(s*.07*k,-.035,.012),(s*.14*k,-.03,-.01),(s*.20*k,-.01,.028)],[.040,.042,.030,.008],10,c) for s in (-1,1)])
def beard(c='hair',L=.32): return join([sphere(1,18,c,.30,.10,L).at(0,-.015,-.10*L-.02)]+[sphere(.10,10,c).at(x,-.045,-.06-abs(x)*-.2) for x in (-.22,-.11,.0,.11,.22)])
