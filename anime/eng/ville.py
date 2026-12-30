"""Cirebourg : maisons à colombages, cheminées-bougies, pavés, place, étal d'Yvon, panneaux, girouettes."""
import sys,types,os
# le kit importe « engine » (son propre moteur de rendu) : on lui donne une coquille vide
if 'engine' not in sys.modules:
    import geo as _g; e=types.ModuleType('engine'); [setattr(e,k,getattr(_g,k)) for k in dir(_g) if not k.startswith('__')]; e.HERE='/home/user/anime/kit/eng'; e.math=_g.math; e.np=_g.np; e.__getattr__=lambda n: (_ for _ in ()).throw(AttributeError(n)); sys.modules['engine']=e
from rig import *
import mats,bl,tex,pickle,hashlib
def _kit():
    import chars as kc, town as kt; return kt
KT=None
def town_mats():
    global KT
    KT=_kit(); d0=dict(mats.DEF); KT.mats(mats.E); 
    for k,v in d0.items(): mats.DEF[k]=v                       # nos matières gardent la main
    for k,(c,p) in list(mats.DEF.items()):
        if k.startswith('w_'): p.update(vary=.10,varys=.8)
    M('lamp','#ffd58a',rough=.3,emi='#ffb04a',emi_k=6.); M('glassw','#ffd58a',rough=.3,emi='#ff9d3c',emi_k=2.2); M('cire','#f0dfb8',rough=.36,coat=.2,vary=.10,varys=2.); M('mousse','#6f8a4a',rough=.95,noise=(30,.6)); M('pave1','#b9a68c',rough=.62,coat=.10,noise=(14,.35),vary=.22,varys=.6); M('joint','#5e4f40',rough=.95,noise=(20,.6)); M('bois','#8a5630',rough=.6,noise=(10,.4),vary=.2,varys=3); M('boisf','#5b3620',rough=.62,noise=(10,.4),vary=.2,varys=3); M('fonte','#2a2a30',rough=.45,metal=.6,noise=(40,.3)); M('corde','#c9a56a',rough=.9)
def cache(key,fn):
    """grosses formes gardées sur disque (clé + source)"""
    src=hashlib.md5(b''.join(open(os.path.join(os.path.dirname(__file__),f),'rb').read() for f in ('geo.py','shp.py'))+key.encode()+fn.__code__.co_code+repr(fn.__code__.co_consts).encode()).hexdigest()[:12]; p='/home/user/anime/cache/%s_%s.pkl'%(key,src)
    if os.path.exists(p): return pickle.load(open(p,'rb'))
    o=fn(); pickle.dump(o,open(p+'.t','wb'),4); os.replace(p+'.t',p); return o
PALH=[dict(w=4.4,floors=2,wall='w_creme',roof='roof_b',shut='s_vert',style='gable',shop='x',awn='aw_r',doorm='s_vert'),dict(w=5.0,floors=2,wall='w_ocre',roof='roof_c',shut='s_bleu',style='eave'),dict(w=4.0,floors=3,wall='w_rose',roof='roof_b',shut='s_turq',style='gable'),dict(w=4.8,floors=2,wall='w_menthe',roof='roof_b',shut='s_brun',style='gable',shop='x',awn='aw_g',doorm='s_brun'),dict(w=4.4,floors=3,wall='w_creme',roof='roof_c',shut='s_rouge',style='gable'),dict(w=5.2,floors=2,wall='w_corail',roof='roof_c',shut='s_vert',style='eave',shop='x',awn='aw_y',doorm='s_bleu'),dict(w=4.0,floors=2,wall='w_bleu',roof='roof_b',shut='s_jaune',style='gable'),dict(w=4.6,floors=3,wall='w_ocre',roof='roof_b',shut='s_vert',style='gable',shop='x',awn='aw_b',doorm='s_rouge')]
def houses(lit=.45,n=8):
    """variantes : (maillage, infos, [positions des flammes de cheminée])"""
    out=[]
    for i in range(n):
        k=dict(PALH[i]); hm,inf=cache('mais%d_%.2f'%(i,lit),lambda: KT.house(seed=i+3,lit=lit,chim=False,pitch=56,d=4.4,**k)); r=random.Random(i+40); W,D,Hh=inf['w'],inf['d'],inf['h']; g=[hm]; fl=[]; top=Hh
        cx=W*(.22 if i%2 else -.22); cy=D*.62; zb=top-1.55 if k['style']=='gable' else top-1.3; g+=[soft(1.02,.86,1.5,.05,'stoneP',6).at(cx,cy,zb+.55),soft(1.18,1.02,.14,.05,'stoneP',6).at(cx,cy,zb+1.32)]
        for j,(dx,dy,h,rr) in enumerate(((-.24,.05,1.15,.20),(.20,-.12,.80,.17),(.22,.24,.50,.13))[:2+i%2]): g.append(join([lathe([(0,0),(rr,0,.02),(rr*.98,h,.04),(rr*.7,h-.02,.03),(0,h-.05)],20,'cire'),wax_drips(rr,h,i*5+j,8,'cire',.24,.3,1.02),tube([(0,0,h-.06),(0,0,h+.09)],.02,6,'wick')]).at(cx+dx,cy+dy,zb+1.38)); fl.append((cx+dx,cy+dy,zb+1.38+h+.05,rr*19.))
        g.append(wax_drips(.50,.12,i,16,'cire',.14,.6,4.).sc(1.16,1.0,1).at(cx,cy,zb+1.30)); out.append((join(g),inf,fl))
    return out
def paves(L=4.,seed=0):
    """dalle L x L de pavés en vrai relief, raccordable"""
    def f():
        r=random.Random(seed); g=[]; n=11; s=L/n
        for j in range(n):
            x=0; o=(j%2)*.5; ws=[r.uniform(.8,1.2) for _ in range(n)]; t=sum(ws); ws=[w/t*L for w in ws]; x=-L/2
            for i in range(n): w=ws[i]; c=r.uniform(.72,1.18); wa=r.uniform(-.03,.05); g.append(soft(w-.035,s-.035,.16,.055,'pave1',6,(0,0,.012)).col((c*(1+wa),c,c*(1-wa))).xf(T(x+w/2,-L/2+(j+.5)*s,-.080+r.uniform(-.016,.014))@RZ(r.uniform(-2.5,2.5))@RX(r.uniform(-1.6,1.6))@RY(r.uniform(-1.6,1.6)))); x+=w
        g.append(box(L,L,.02,0,1,'joint',faces=['+z']).at(0,0,-.055)); return join(g)
    return cache('pav%d'%seed,f)
def panneau(txt=('INTERDIT','DE SOUFFLER'),rond=True):
    """panneau d'interdiction : bouche qui souffle, barrée"""
    if 'souf' not in mats.TXA:
        import cairo; n=512; s=cairo.ImageSurface(cairo.FORMAT_ARGB32,n,n); c=cairo.Context(s); c.scale(n,n); c.set_source_rgb(.97,.94,.86); c.paint(); c.set_line_cap(1); c.set_line_join(1); C=lambda h: c.set_source_rgb(*[int(h[i:i+2],16)/255 for i in (1,3,5)])
        C('#2a1d22'); c.arc(.36,.50,.155,0,7); c.fill(); C('#f2bd92'); c.arc(.36,.50,.138,0,7); c.fill(); C('#2a1d22'); c.set_line_width(.018); c.arc(.315,.455,.018,0,7); c.fill(); c.arc(.40,.455,.018,0,7); c.fill(); C('#e8836a'); c.arc(.345,.53,.028,0,7); c.fill(); C('#7a1f22'); c.save(); c.translate(.455,.545); c.scale(.030,.036); c.arc(0,0,1,0,7); c.restore(); c.fill(); C('#5a86b8'); c.set_line_width(.022)
        for dy,l in ((-.075,.20),(0,.27),(.075,.20)): c.move_to(.53,.545+dy*.75); c.curve_to(.53+l*.4,.545+dy-.03,.53+l*.7,.545+dy+.03,.53+l,.545+dy*1.2); c.stroke()
        C('#c4261f'); c.set_line_width(.085); c.arc(.5,.5,.42,0,7); c.stroke(); c.move_to(.21,.79); c.line_to(.79,.21); c.stroke(); s.flush(); a=np.frombuffer(s.get_data(),np.uint8).reshape(n,n,4)[...,[2,1,0]].copy(); Tx('souf',a)
        Tx('soufT',tex.label(list(txt),512,190,'#c4261f','#fff4dc',font='LilitaOne-Regular.ttf' if os.path.exists(tex.FONT+'LilitaOne-Regular.ttf') else 'Montserrat.ttf',bw=8,border='#fff4dc'))
    M('souf','#ffffff',rough=.35,coat=.4,tex='souf',uvs=(1/.80,1/.80)); M('soufT','#ffffff',rough=.4,coat=.3,tex='soufT',uvs=(1/.86,1/.32))
    d=flatpoly(ell(0,0,.40,.40,64),'souf'); d.uv=(d.v[:,[0,2]]+.40).astype(F)
    q=box(.86,.02,.32,0,1,'soufT',faces=['-y']); q.uv=np.stack([q.v[:,0]+.43,q.v[:,2]+.16],1).astype(F)
    return join([cyl(.045,2.55,.01,12,'boisf').at(0,.06,0),lathe([(0,0),(.41,0,.008),(.41,.035,.008),(0,.035)],48,'silver').rx(90).at(0,.045,2.45),d.at(0,.005,2.45),torus(.405,.014,48,8,'silver').rx(90).at(0,.01,2.45),box(.92,.045,.38,.02,2,'boisf').at(0,.035,1.82),q.at(0,.008,1.82),lathe([(0,.0),(.10,0,.02),(.05,.10,.02),(0,.12)],14,'silver').at(0,.06,2.90),lathe([(0,0),(.22,0,.03),(.18,.14,.04),(.06,.2,.03),(0,.2)],16,'stoneP').at(0,.06,0)])
def girouette():
    """(mât fixe, coq tournant)"""
    mat_=join([cyl(.05,2.3,.01,12,'fonte'),sphere(.13,18,'brass').at(0,0,.75),sphere(.085,16,'brass').at(0,0,1.95)]+[tube([(0,0,1.1),(x*.62,y*.62,1.1)],.022,8,'fonte') for x,y in ((1,0),(-1,0),(0,1),(0,-1))]+[extrude(textpoly(l,'/home/user/anime/fonts/Poppins-SemiBold.ttf',.24),.03,.006,'brass',back=True).at(x*.74,.015+y*.74,1.02) for l,x,y in (('E',1,0),('O',-1,0),('N',0,1),('S',0,-1))])
    B=Polygon(smoothpts([(-.10,.0),(-.42,.20),(-.44,.46),(-.20,.36),(.05,.33),(.20,.46),(.27,.66),(.44,.72),(.52,.58),(.46,.40),(.38,.18),(.16,.02),(-.10,.0)],60)).buffer(0); tail=unary_union([Polygon(smoothpts([(-.28,.20),(-.62-.05*i,.30+.16*i),(-.80+.09*i,.62+.14*i),(-.60+.08*i,.56+.09*i),(-.24,.40),(-.28,.20)],40)).buffer(0) for i in range(4)]); cr=unary_union([ell(.34+.075*i,.80+.03*(i==1),.055,.075) for i in range(3)]); bk=Polygon([(.50,.64),(.66,.59),(.50,.545)]); wt=ell(.50,.49,.035,.06)
    coq=join([extrude(unary_union([B,tail]),.05,.015,'dsteel',back=True),extrude(cr,.055,.015,'seal',back=True),extrude(bk,.05,.012,'brass',back=True),extrude(wt,.055,.012,'seal',back=True),extrude(Polygon(smoothpts([(-.20,.22),(-.02,.30),(.16,.22),(.05,.10),(-.12,.10),(-.20,.22)],30)),.075,.012,'steel').at(0,.012,0),sphere(.026,10,'brass').at(.42,-.055,.62),cyl(.03,.16,.008,10,'fonte').at(.08,-.025,-.13),tube([(-.95,-.025,-.10),(.95,-.025,-.10)],.022,8,'fonte'),extrude(Polygon([(.90,-.20),(1.18,-.10),(.90,.0)]),.04,.01,'brass',back=True).at(0,-.005,0),extrude(Polygon([(-.80,-.10),(-1.05,.04),(-1.12,.04),(-1.0,-.10),(-1.12,-.24),(-1.05,-.24)]),.04,.01,'brass',back=True).at(0,-.005,0)]).at(-.08,.025,.13)
    return mat_,coq.at(0,0,2.08)
def etal():
    """l'étal d'Yvon : charrette, auvent rayé, deux plaques, enseigne"""
    if 'yv' not in mats.TXA: Tx('yv',tex.label(['CHEZ YVON'],1024,230,'#2a4a78','#fff1cf',font='LilitaOne-Regular.ttf' if os.path.exists(tex.FONT+'LilitaOne-Regular.ttf') else 'Montserrat.ttf',border='#f0b13c',bw=16)); Tx('crepe',KT.crepe_tex(512))
    M('yv','#ffffff',rough=.45,coat=.2,tex='yv',uvs=(1/2.1,1/.47)); M('crepe','#ffffff',rough=.6,coat=.12,tex='crepe',uvs=1.); M('confi','#b3202a',rough=.08,coat=1.); M('caram','#a85a14',rough=.08,coat=1.); M('lait','#fbf5e8',rough=.25,coat=.3); M('verre','#dfeef2',rough=.05,coat=1.,trans=.9)
    g=[box(2.9,1.05,.09,.02,2,'bois').at(0,0,.92)]+[box(.23,1.02,.03,.01,1,'boisf').at(-1.3+i*.26,0,.975) for i in range(11)]+[box(2.86,.06,.62,.02,2,'boisf').at(0,-.46,.58)]+[box(.255,.05,.56,.015,2,'bois').at(-1.28+i*.285,-.50,.58) for i in range(10)]+[box(2.96,.09,.10,.02,2,'boisf').at(0,-.50,z) for z in (.89,.29)]+[box(.10,.98,.66,.02,1,'boisf').at(x,0,.56) for x in (-1.4,1.4)]
    for x in (-1.38,1.38): g+=[box(.085,.085,1.72,.02,2,'boisf').at(x,-.40,1.80),box(.085,.085,1.95,.02,2,'boisf').at(x,.45,1.92),tube([(x,-.42,2.15),(x,-.80,2.52)],.025,8,'fonte')]
    # auvent en toile, festons
    n=22; W=3.5
    for i in range(n):
        x0=-W/2+W*i/n; m='aw1' if i%2 else 'aw2'; g.append(box(W/n+.002,1.75,.03,.006,1,m).rx(17).at(x0+W/n/2,-.10,2.82)); g.append(extrude(ell(0,0,W/n/2*.98,.15).intersection(rrect(0,-.2,1,.4)),.026,.0,m,back=True).at(x0+W/n/2,-.925,2.555))
    M('aw1','#d8372f',rough=.85,sheen=.3,bump='weave',bump_k=.4,bump_d=.004,uvs=6); M('aw2','#fbf1dc',rough=.85,sheen=.3,bump='weave',bump_k=.4,bump_d=.004,uvs=6)
    q=box(2.1,.02,.47,0,1,'yv',faces=['-y']); q.uv=np.stack([q.v[:,0]+1.05,q.v[:,2]+.235],1).astype(F); g+=[box(2.2,.07,.56,.03,2,'boisf').at(0,-.56,3.28),q.at(0,-.60,3.28)]+[tube([(x,-.5,2.75),(x,-.54,3.10)],.02,8,'fonte') for x in (-.8,.8)]
    # plaques, tas de crêpes, bols
    for x in (-.62,.28): g+=[lathe([(0,0),(.36,0,.02),(.38,.06,.015),(.36,.085,.01),(0,.09)],40,'fonte').at(x,-.05,.985)]
    cr=KT.crepe(.31); r=random.Random(4)
    for i in range(16): g.append(cr.rz(r.uniform(0,360)).at(1.02+r.uniform(-.02,.02),-.08+r.uniform(-.02,.02),1.02+i*.021))
    g+=[lathe([(0,0),(.10,0,.02),(.21,.12,.05),(.225,.20,.01),(.205,.20,.01),(.18,.12,.05),(0,.05)],32,'lait').at(-1.12,-.18,.985),cyl(.195,.004,.001,28,'lait').at(-1.12,-.18,1.135),tube([(-1.12,-.18,1.10),(-1.02,-.30,1.40)],.012,8,'bois')]
    for i,(x,m) in enumerate(((-1.20,'confi'),(-1.06,'caram'),(-.92,'confi'))): g.append(join([cyl(.055,.13,.012,18,m),cyl(.050,.03,.008,18,'aw2').at(0,0,.13)]).at(x,.25,.985))
    for i in range(7): x=-1.15+i*.38; g+=[tube([(x,-.62,2.63),(x,-.62,2.63-.10-.06*(i%2))],.006,6,'corde'),join([lathe([(0,0),(.05,.0,.01),(.062,.07,.03),(.03,.14,.02),(0,.15)],14,'lamp')]).at(x,-.62,2.63-.26-.06*(i%2))]
    w=KT.wheel(.44,.10,'bois'); sp=join([torus(.42,.045,40,10,'boisf').ry(90),cyl(.075,.14,.02,14,'fonte').ry(90).at(-.07,0,0)]+[box(.04,.05,.80,.012,1,'bois').rx(a) for a in (0,45,90,135)])
    for x in (-1.56,1.56): g.append(sp.at(x,.05,.44))
    return join(g)
def poele():
    """poêle à long manche, centre du plat à l'origine, manche vers +y"""
    return join([lathe([(0,0),(.30,0,.03),(.345,.045,.02),(.335,.050,.006),(.30,.012,.03),(0,.010)],44,'fonte'),tube([(0,.33,.030),(0,.46,.055),(0,.86,.075)],[.020,.017,.019],12,'fonte',flat=.7),tube([(0,.62,.063),(0,.90,.077)],.024,12,'bois'),torus(.020,.007,16,8,'silver').ry(90).at(0,.925,.079)])
