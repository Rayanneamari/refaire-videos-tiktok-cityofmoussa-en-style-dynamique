"""Maman : ce qu'il y a sous le chapeau et le masque du dixième"""
from cast3 import *
from cast import featherm,head_candle
from cast2 import *
from shp import candle,lock,tint,ribbon,smoothpts,holder
def mats_maman():
    if 'hairM' in mats.DEF: return
    M('hairM','#4a2a1a',rough=.50,sheen=.35,sheenc='#e8a86a',noise=(24,.18),wax=True); M('hairMb','#efe9e2',rough=.5,noise=(24,.10),wax=True); M('levre','#a4504a',rough=.45,wax=True)
    M('cuirN','#3f2414',rough=.5,coat=.15,noise=(55,.25),wax=False); M('argN','#c9ced8',rough=.28,metal=1.,wax=False)      # le costume est un vrai costume : elle redevient de cire, lui non
def bout_bougie():
    """un tout petit bout de bougie, un seul anneau d'or"""
    return join([candle(.115,.050,31),torus(.0535,.0085,34,10,'gold').at(0,0,.062)])
def col_bas(c):
    """le grand col rigide de la cape n'est gardé que derrière la nuque : tête nue, ses deux bouts feraient des carrés noirs contre les joues"""
    for g in c.geo['torso']:
        if list(g.mats)==['capeN'] and g.v[:,2].max()>.90 and g.v[:,2].min()>.70: k=g.v[g.t].mean(1)[:,1]>.10; g.t=g.t[k]; g.s=g.s[k]
def maman(c):
    """le corps et la cape du dixième, un vrai visage : la peau, les yeux et la plume de son fils"""
    mats_maman(); vrai=c.headskin
    def faux(skin,w,d,h,b=.085,zc=None,**k): c.facebox=(w,d,h,h/2 if zc is None else zc); c.kwface=dict(k.get('face',{}))
    c.headskin=faux; neuf(c,'dixieme',joues=False); del c.headskin; col_bas(c); c.geo['head']=[]; c.geo['hat']=[]
    c.headskin('skin1',.415,.385,.425,b=.10,zc=.235,face=dict(irisc='#8a4a14',iris2='#ffb63a',browc='#3d2317',ex=.385,ew=.225,eh=.275,iris=.64,lash=1.,cils=1.,bw=.046,blen=.24,brow=.05,ba=-6,blush=.55,mouth='smile',sm=.5,mw=.17,my=-.52)); c.add('head',cyl(.066,.20,.01,20,'skin1').at(0,.008,-.10))
    ce=np.array([0,.03,.27]); H=[soft(.445,.335,.20,.085,'hairM',14,(0,0,.02)).at(0,.042,.375),soft(.440,.17,.38,.080,'hairM',14).at(0,.130,.270)]; rnd=random.Random(4)
    # raie sur le côté : deux longues mèches qui encadrent le visage, une mèche blanche
    for i,(x,dx,l,r) in enumerate(((.205,.030,.200,.044),(.165,.065,.125,.048),(.110,.095,.090,.052),(.050,.110,.070,.052),(-.010,-.095,.075,.050),(-.070,-.095,.095,.050),(-.130,-.070,.135,.048),(-.185,-.035,.205,.044))): H.append(lock((x*.85,-.120,.455),(x+dx*.45,-.232,.450),(x+dx,-.212,.430-l),r,'hairMb' if i==4 else 'hairM',11,9,.55))
    for s in (-1,1):
        for j,(y,z,x2,l,r) in enumerate(((-.150,.430,.262,.330,.050),(-.100,.440,.275,.42,.052),(-.040,.440,.268,.36,.050),(.025,.440,.262,.35,.054),(.085,.436,.254,.34,.054))): H.append(lock((s*.180,y,z),(s*(x2+.012),y-.030,z-.10),(s*(x2-.045+.012*j),y-.085,z-l),r,'hairM',15,11,.62,sw=.35,tip=.010))
    for q,(z0,y0,n_,l0) in enumerate(((.440,.080,9,.21),(.330,.160,10,.20),(.215,.185,11,.16))):    # nuque : tout est ramené vers un chignon bas
        for i in range(n_): u=(i+.5*(q%2)+.25)/n_*2-1; x=.205*u; H.append(lock((x,y0-.05*abs(u),z0),(x*.95,y0+.075,z0-.07),(x*.45,y0+.075,z0-l0),.052,'hairM',11,9,.62))
    for k in range(10): a=k*2.39996; rr=.058*math.sqrt((k+.6)/10); H.append(lock((rr*math.cos(a),.205,.145+rr*math.sin(a)),(1.6*rr*math.cos(a+.6),.300,.145+1.6*rr*math.sin(a+.6)),(1.5*rr*math.cos(a+1.7),.262,.145+1.5*rr*math.sin(a+1.7)),.052,'hairM',11,9,.70))
    c.joint('tif','head',(0,0,0)); c.add('tif',tint(join(H),lambda v: (.66+.56*np.clip((np.linalg.norm((v-ce)/np.array([1,1,1.05]),axis=1)-.18)/.19,0,1))[:,None]*np.array([1,.96,.92])))
    c.joint('feather','head',(.075,-.075,.485)); c.add('feather',featherm(.33,.115).ry(14).rx(10)); c.add('head',*[sphere(.0135,12,'gold').at(s*.214,-.045,.115) for s in (-1,1)]); c.arrondit(); c.top=c.top+.05; repeint(c,{'leatherd':'cuirN','silver':'argN'})
def masque(nom='masq'):
    """le chapeau et le visage de porcelaine du dixième : un seul objet, dans le repère de la tête"""
    d=Char(nom,lambda q: neuf(q,'dixieme'),mk=False); d.rond=True; d.face(openL=0,openR=0,mouth='line',mw=.10,blush=.4); O={'head':np.zeros(3)}; g=[]
    for j in ('joueR','joueL','hat'): O[j]=np.array(d.off[j],float)
    for j,o in O.items():
        for m in d.geo[j]:
            m=m.copy(); m.v=m.v+np.float32(o)
            if j!='hat': k=(m.v[m.t].mean(1)[:,1]<.03)&(m.v[m.t].mean(1)[:,2]>.0); m.t=m.t[k]; m.s=m.s[k]
            g.append(m)
    return join(g)
def creer_maman(P,nom='maman',taille=.22,e=7.,flamme=True,size=None):
    """Maman et son bout de bougie"""
    c=Char(nom,maman,mk=False); c.rond=True; c.make(); head_candle(c,bout_bougie(),False,.085,h=.115,r=.050); c.ex['taille']=taille
    if flamme and P is not None: fx.flamme_heros(nom+'_f',P.n,taille,.048,c.ex['cand'],T(0,0,.118),seed=6,size=size)
    l=bl.light('POINT',nom+'_l',e,hx('#ffb45c'),shadow_soft_size=.08); l.parent=c.ex['boug']; l.matrix_local=bl.MX(T(0,-.05,.24)); c.ex['lum']=l; return c
