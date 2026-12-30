"""Town kit for style A: houses, town hall, props. Origin on the ground; fronts face -y."""
from chars import *
import tex, random, pickle, hashlib, inspect, os, cv2
FT=tex.FONT
WALLS=dict(rose='#f09a86',ocre='#f3bb55',bleu='#74b4e6',menthe='#94d6b4',lila='#bfa0e2',creme='#f8e8c8',rouge='#d9614a',jaune='#ffd564',corail='#f67d62',vert='#7cc081')
def mats(e):
    M=e.M; X=e.Tx
    tx=lambda k,f: memo('tex_'+k,f); a,h=tx('plas',tex.plaster); X('plasb',h); a,h=tx('ash',tex.ashlar); X('ash',a); X('ashb',h); a,h=tx('brk',tex.brick); X('brk',a); X('brkb',h)
    def dia(i,j):  # burgundy lozenge pattern
        a=(i+2*j)%10; b=(i-2*j)%10; return 0 if a in(0,) or b in(0,) else (1 if (a in(1,9) or b in(1,9)) else (2 if (abs(((i)%10)-5)+2*abs((j%5)-2)<3) else 3))
    a,h=tx('rfa',lambda: tex.rooftile(1024,5,('#ffcf3f','#2f7d5b','#c23b2e','#7a2a2c'),dia,20,20)); X('rfa',a); X('rfah',h)
    a,h=tx('rfb',lambda: tex.rooftile(1024,6)); X('rfb',a); X('rfbh',h); a,h=tx('rfc',lambda: tex.rooftile(1024,7,('#5b7796','#4d6887','#6d8aa8','#46607d'))); X('rfc',a); X('rfch',h)
    a,h=tx('plk',tex.planks); X('plk',a); X('plkb',h); a,h=tx('wg',tex.woodgrain); X('wg',a); X('wgb',h); a,h=tx('grs',tex.grass); X('grs',a); X('grsb',h)
    for k,c in WALLS.items(): M('w_'+k,c,rough=.85,bump='plasb',bump_k=.35,uvs=.35)
    M('timber','#74432a',rough=.6,bump='wgb',bump_k=.4,uvs=.8,coat=.1); M('timberL','#a8683c',rough=.6,bump='wgb',bump_k=.4,uvs=.8); M('stone','#ffffff',rough=.8,tex='ash',bump='ashb',bump_k=.7,uvs=.25); M('stoneP','#d9cdb8',rough=.8,bump='plasb',bump_k=.5,uvs=.5); M('brick','#ffffff',rough=.85,tex='brk',bump='brkb',bump_k=.8,uvs=.4)
    M('roof_a','#ffffff',rough=.35,coat=.45,tex='rfa',bump='rfah',bump_k=1.,uvs=1/3.6); M('roof_b','#ffffff',rough=.55,coat=.12,tex='rfb',bump='rfbh',bump_k=1.,uvs=1/1.9); M('roof_c','#ffffff',rough=.45,coat=.25,tex='rfc',bump='rfch',bump_k=1.,uvs=1/1.9)
    M('ridge','#b5452c',rough=.5,coat=.2); M('ridgeC','#46607d',rough=.45,coat=.2); M('ridgeA','#7a2a2c',rough=.4,coat=.4)
    M('glass','#22364f',rough=.05,coat=1.); M('glassw','#ffd58a',rough=.3,emi='#ffb85a',emi_k=.9); M('frame','#fffaf0',rough=.5,coat=.2); M('dark','#2a2430',rough=.7); M('iron','#2b3440',rough=.4,coat=.4); M('leaf','#4f9f3c',rough=.6,coat=.1); M('leaf2','#74bb45',rough=.6,coat=.1); M('leaf3','#3c8748',rough=.6,coat=.1); M('trunk','#7a5134',rough=.8,bump='wgb',bump_k=.8,uvs=1.); M('terra','#cf6b3f',rough=.7)
    for k,c in dict(red='#ec3f3f',pink='#ff7fb2',yel='#ffd23a',wht='#fff7f2',vio='#8d5be0',org='#ff8a33').items(): M('fl_'+k,c,rough=.5,wrap=.15)
    for k,c in dict(vert='#2f8f6a',bleu='#2f6fc4',rouge='#c93d3a',jaune='#f2b632',lila='#7f58c0',brun='#8a5230',turq='#1fa7a5').items(): M('s_'+k,c,rough=.45,coat=.25)
    M('metal','#c9ced6',rough=.25,metal=1.); M('brass','#f0b541',rough=.22,metal=1.); M('bell','#d99a34',rough=.18,metal=1.); M('water','#7fd2ff',rough=.03,coat=1.,trans=.80); M('waterS','#4fb7ea',rough=.04,coat=1.,bump='plasb',bump_k=1.2,uvs=.6); M('rubber','#25252c',rough=.7); M('tyreW','#f7f4ec',rough=.5); M('plank','#ffffff',rough=.6,tex='plk',bump='plkb',bump_k=.7,uvs=.4); M('dirt','#8a5a3a',rough=.95,bump='plasb',bump_k=1.,uvs=.9); M('dirt2','#6d4430',rough=.95,bump='plasb',bump_k=1.,uvs=.9); M('grass','#ffffff',rough=.9,tex='grs',bump='grsb',bump_k=.8,uvs=.25); M('pipe','#8fa3b5',rough=.35,metal=.8); M('lamp','#fff2c8',emi='#ffdf9a',emi_k=2.2); M('cloth','#fffdf6',rough=.85,bump='weave',bump_k=.4,uvs=3.) if 'weave' in e.tex else M('cloth','#fffdf6',rough=.85)
    M('lens','#dff3ff',rough=.03,coat=1.,trans=.92); M('glassT','#cfeaf5',rough=.03,coat=1.,trans=.85)
    for k,(a,b) in dict(aw_r=('#e4453f','#fff8ec'),aw_b=('#2f77c9','#fff8ec'),aw_g=('#2f9a6c','#fff8ec'),aw_y=('#f4b62e','#fff8ec')).items(): X(k,tex.stripes(a,b)); M(k,'#ffffff',rough=.8,tex=k,uvs=2.2)
    a,h=tx('fan',lambda: tex.cobble_fan(2048)); X('fan',a); X('fanh',h); M('pave','#ffffff',rough=.72,tex='fan',bump='fanh',bump_k=1.,uvs=1/5.); M('curb','#d8cfc0',rough=.8,bump='plasb',bump_k=.6,uvs=.6)
_src=None
def memo(key,fn):
    """disk cache for slow procedural assets; keyed by name + source of the kit files"""
    global _src
    if _src is None: _src=hashlib.md5(b''.join(open(os.path.join(HERE,f),'rb').read() for f in ('town.py','geo.py','tex.py'))).hexdigest()[:10]
    p=os.path.join(HERE,'../cache/%s_%s.pkl'%(key,_src))
    if os.path.exists(p): return pickle.load(open(p,'rb'))
    o=fn(); pickle.dump(o,open(p+'.%d'%os.getpid(),'wb'),4); os.replace(p+'.%d'%os.getpid(),p); return o
def flowers(r,L,n=9,cols=('fl_red','fl_pink','fl_wht')):
    g=[]
    for i in range(n): x=-L/2+L*(i+.5)/n; g.append(sphere(.075+.03*r.random(),8,r.choice(('leaf','leaf2')),rings=5).at(x,r.uniform(-.04,.04),.02)); g.append(sphere(.055+.02*r.random(),8,r.choice(cols),rings=5).at(x+r.uniform(-.04,.04),-.06+r.uniform(-.04,.03),.09+r.uniform(-.03,.05)))
    return join(g)
def window(w=.72,h=1.0,shut='s_vert',box_=True,arch=False,r=None,lit=False,cols=('fl_red','fl_pink','fl_wht')):
    r=r or random.Random(1); g=[box(w+.16,.12,h+.16,.02,1,'frame').at(0,0,0),box(w,.05,h,0,1,'glassw' if lit else 'glass').at(0,-.055,0),box(.05,.06,h,.01,1,'frame').at(0,-.075,0)]+[box(w,.06,.045,.01,1,'frame').at(0,-.075,z) for z in (-h/6,h/6)]+[box(w+.30,.24,.07,.02,1,'frame').at(0,-.10,-h/2-.10)]
    if arch: g.append(extrude(ell(0,0,w/2+.08,.26).intersection(rrect(0,.3,3,.6)),.12,.02,'frame').at(0,.06,h/2+.06))
    if shut:
        for s in (-1,1):
            x=s*(w/2+.08+.20); g.append(box(.38,.07,h+.10,.018,1,shut).at(x,-.05,0)); g+=[box(.28,.03,(h-.12)/2.4,.012,1,shut).at(x,-.09,z*h*.245) for z in (-1,1)]; g.append(extrude(heart(0,0,.055),.012,0,'dark').at(x,-.104,h*.245))
    if box_: g+= [box(w+.22,.22,.17,.03,1,'terra').at(0,-.20,-h/2+.0),flowers(r,w+.14,8,cols).at(0,-.20,-h/2+.12)]
    return join(g)
def door(w=.95,h=1.95,mat='s_bleu'):
    p=unary_union([rrect(0,h/2-.15,w,h-.3),ell(0,h-.3,w/2,.32)]); f=unary_union([rrect(0,h/2-.13,w+.26,h-.24),ell(0,h-.3,w/2+.13,.45)])
    return join([extrude(f,.10,.02,'stoneP'),extrude(p,.13,.02,mat),extrude(unary_union([rrect(0,h-.42,w*.62,.34),ell(0,h-.28,w*.31,.18)]),.14,.0,'glass')]+[extrude(rrect(s*w*.235,h*.36,w*.34,h*.42,.03),.16,.02,mat) for s in (-1,1)]+[sphere(.04,10,'brass').at(w*.36,-.17,h*.47),box(w+.5,.42,.13,.03,1,'curb').at(0,-.18,.065)])
def roof_slab(L,SL,pitch,mat,th=.13): return box(L,th,SL,.02,1,mat).at(0,0,SL/2).rx(-(90-pitch))
def dormer(shut=None,mat='roof_b',wall='w_creme'):
    return join([box(.86,.9,.86,.02,1,wall).at(0,.45,.43),window(.46,.52,None,False).at(0,-.01,.43)]+[box(1.12,.09,.72,.02,1,mat).at(0,0,.36).rx(0).xf(RY(s*-48)@RX(0)).xf(T(0,.40,.80)@RZ(0)) if False else box(.10,1.2,.74,.02,1,mat).at(0,0,-.37).ry(s*-52).at(0,.42,1.30) for s in (-1,1)]+[extrude(Polygon([(-.46,0),(.46,0),(0,.42)]),.04,0,wall).at(0,.02,.86)])
def house(w=4.2,d=4.4,floors=2,wall='w_rose',roof='roof_b',shut='s_vert',style='gable',seed=0,shop=None,fh=2.15,gh=2.6,awn='aw_r',doorm='s_bleu',timb=True,lit=0.,pitch=54,chim=True,sign=None):
    r=random.Random(seed); g=[]; ov=.16; W=w+2*ov; ridge={'roof_a':'ridgeA','roof_b':'ridge','roof_c':'ridgeC'}[roof]
    g+=[box(w+.12,d+.12,.42,.04,1,'stoneP').at(0,d/2,.21),box(w,d,gh,.03,1,'stone' if not shop else 'w_creme').at(0,d/2,gh/2)]
    if shop:
        g+=[box(w-.1,.16,gh-.3,.03,1,shut).at(0,-.02,(gh-.3)/2+.05),box(w*.52,.10,1.25,.02,1,'frame').at(-w*.17,-.10,1.25),box(w*.52-.14,.06,1.12,0,1,'glassw').at(-w*.17,-.13,1.25),box(.05,.08,1.14,.01,1,'frame').at(-w*.17,-.15,1.25),box(w*.55,.34,.12,.03,1,'timberL').at(-w*.17,-.16,.58),door(.82,1.85,doorm).at(w*.30,-.08,.06),box(w-.2,.16,.42,.04,2,shut).at(0,-.14,gh-.32)]
        aw=join([box(w-.2,.05,.98,.01,1,awn).at(0,0,-.49).rx(-58)]+[extrude(ell(0,0,.115,.13).intersection(rrect(0,-.2,1,.4)),.03,0,awn).at(-w/2+.22+i*.228,-.80,-.53) for i in range(int((w-.3)/.228))]); g.append(aw.at(0,-.16,gh-.55))
        for i in range(6): g.append(sphere(.09+.04*r.random(),10,r.choice(('fl_red','fl_org','leaf2','fl_yel','timberL'))).at(-w*.40+i*w*.09,-.24,.70))
    else: g+=[door(.95,1.95,doorm).at(w*.24,-.02,0),window(.74,1.02,shut,True,r=r,lit=r.random()<lit).at(-w*.22,-.04,1.45),sphere(.10,12,'lamp').at(w*.24-.72,-.20,1.95),box(.05,.2,.05,.01,1,'iron').at(w*.24-.72,-.10,2.08)]
    z=gh; g+=[box(.17,.42,.20,.02,1,'timber').at(-w/2+.10+i*(w-.2)/6,-.10,z-.10) for i in range(7)]; g.append(box(W+.05,d+2*ov+.05,.20,.025,1,'timber').at(0,d/2,z+.02)); T_=.075
    for f in range(floors):
        g.append(box(W,d+2*ov,fh,.02,1,wall).at(0,d/2,z+fh/2)); y=-ov-.012; nx=2 if w<4.8 else 3
        xs=[(-W/2+W*(i+.5)/nx) for i in range(nx)]
        if timb:
            for x in [-W/2+.09,W/2-.09]+[x+s*.86 for x in xs for s in (-1,1) if abs(x+s*.86)<W/2-.25]: g.append(box(.17,T_,fh,.02,1,'timber').at(x,y,z+fh/2))
            g+=[box(W,T_+.02,.17,.02,1,'timber').at(0,y,z+zz) for zz in (.09,fh-.09)]; g.append(box(W-.1,T_,.12,.02,1,'timber').at(0,y,z+.62))
            for x in xs:
                for s in (-1,1): g.append(box(.11,T_-.01,.78,.015,1,'timber').ry(s*52).at(x+s*.33,y,z+.36))
        for x in xs: g.append(window(.70,1.0,shut,r.random()<.85,r=r,lit=r.random()<lit,cols=r.choice((('fl_red','fl_wht'),('fl_pink','fl_wht'),('fl_yel','fl_org'),('fl_vio','fl_pink')))).at(x,y-.02,z+1.25))
        for s in (-1,1):   # side walls
            for yy in (d*.3,d*.72): g.append(window(.62,.95,None,False,r=r,lit=r.random()<lit).rz(90*s).at(s*(W/2+.02),yy,z+1.25))
            g+=[box(T_,d+2*ov,.17,.02,1,'timber').at(s*(W/2+.005),d/2,z+zz) for zz in (.09,fh-.09)] if timb else []
        z+=fh
    D=d+2*ov; ph=math.radians(pitch); eo=.34
    if style=='gable':   # gable to the street, ridge along y
        H=W/2*math.tan(ph); SL=(W/2+eo)/math.cos(ph); tri=Polygon([(-W/2,0),(W/2,0),(0,H)]); g+=[extrude(tri,.10,0,wall).at(0,-ov+.10,z),extrude(tri,.10,0,wall,back=True).rz(180).at(0,d+ov-.10,z)]
        if timb:
            y=-ov-.012; hh=[.09,H*.36,H*.68]
            for q in hh: ww=W*(1-q/H); g.append(box(ww-.1,T_,.15,.02,1,'timber').at(0,y,z+q))
            g.append(box(.15,T_,H-.3,.02,1,'timber').at(0,y+.005,z+H/2-.1)) if not True else None
            for s in (-1,1):
                g.append(box(.13,T_-.01,H*.36,.015,1,'timber').at(s*W*.26,y,z+H*.18)); g.append(box(.12,T_-.01,H*.42,.015,1,'timber').ry(s*28).at(s*W*.115,y,z+H*.52))
        g.append(window(.56,.72,shut if W>4.4 else None,True,r=r).at(0,-ov-.03,z+H*.20))
        if H>3: g.append(join([cyl(.24,.10,.02,20,'frame').rx(90),cyl(.18,.03,0,20,'glass').rx(90).at(0,-.09,0)]).at(0,-ov,z+H*.80-.18))
        L=D+.62; 
        for s in (-1,1): g.append(roof_slab(L,SL,pitch,roof).rz(90*s).at(s*(W/2+eo),d/2,z-eo*math.tan(ph)+.02)); g+=[box(.11,.10,SL+.02,.02,1,'timber').at(0,0,SL/2).ry(-s*(90-pitch)).at(s*(W/2+eo-.03),yy,z-eo*math.tan(ph)-.02) for yy in (d/2-L/2-.02,d/2+L/2+.02)]
        g+=[capsule(.115,.24,10,ridge).rx(-90).at(0,d/2-L/2+.02+i*.30,z+H+.07) for i in range(int(L/.30))]; top=z+H; cx,cy=W*.24,d*.62; cz=z+H*.35
        if W>4: g.append(dormer(None,roof,wall).rz(90).at(W/2+.05,d*.42,z+.45)); g.append(dormer(None,roof,wall).rz(-90).at(-W/2-.05,d*.42,z+.45))
    else:   # ridge along x
        H=D/2*math.tan(ph); SL=(D/2+eo)/math.cos(ph); L=W+.5; tri=Polygon([(-D/2,0),(D/2,0),(0,H)])
        for s in (-1,1): g.append(extrude(tri,.10,0,wall).rz(90*s).at(s*(W/2-.10),d/2,z)); g.append(roof_slab(L,SL,pitch,roof).rz(0 if s<0 else 180).at(0,d/2+s*(D/2+eo),z-eo*math.tan(ph)+.02)); g+=[box(.10,.11,SL+.02,.02,1,'timber').at(0,0,SL/2).rx(s*(90-pitch)).at(xx,d/2+s*(D/2+eo-.03),z-eo*math.tan(ph)-.02) for xx in (-L/2-.02,L/2+.02)]
        g+=[capsule(.115,.24,10,ridge).ry(90).at(-L/2+.02+i*.30,d/2,z+H+.07) for i in range(int(L/.30))]; top=z+H; cx,cy=W*.28,d*.66; cz=z+H*.4
        for x in ((-W*.24,W*.24) if w>=4 else (0,)): g.append(dormer(None,roof,wall).at(x,-ov+.42,z+.36))
        g.append(tube([(-L/2,-ov-eo-.07,z-eo*math.tan(ph)+.02),(L/2,-ov-eo-.07,z-eo*math.tan(ph)+.02)],.075,8,'iron'))
    if chim: g+=[box(.62,.62,top-cz+.5,.03,1,'brick').at(cx,cy,(top+cz+.5)/2),box(.76,.76,.12,.03,1,'stoneP').at(cx,cy,top+.54),cyl(.11,.26,.02,12,'terra').at(cx-.14,cy,top+.58),cyl(.11,.20,.02,12,'terra').at(cx+.14,cy,top+.58)]
    m=join([q for q in g if q is not None]); return m,dict(w=W,d=D,h=top)
def clockface(e,R=1.):
    return e.mesh(join([cyl(R*1.14,.16,.04,40,'brass').rx(90),cyl(R,.05,.0,40,'frame').rx(90).at(0,-.15,0)]+[box(R*(.10 if i%3 else .15),.03,R*(.13 if i%3 else .24),.008,1,'dark').at(0,-.215,R*(.84 if i%3 else .79)).ry(i*30) for i in range(12)]+[sphere(R*.075,12,'brass').at(0,-.25,0)])),e.mesh(box(R*.115,.035,R*.60,.012,1,'dark').at(0,-.235,R*.24)),e.mesh(box(R*.075,.035,R*.86,.012,1,'s_rouge').at(0,-.262,R*.36))
def mairie(e):
    g=[]; w,d=9.4,5.2; g+=[box(w+.3,d+.3,.4,.05,1,'stoneP').at(0,d/2,.2)]
    ar=rrect(0,1.55,w,3.1)
    for x in (-3.3,-1.15,1.15,3.3): ar=ar.difference(unary_union([rrect(x,1.05,1.35,2.1),ell(x,2.0,.675,.675)]))
    g+=[extrude(ar,.55,.04,'stone').at(0,.28,0),box(w,d-1.2,3.1,.03,1,'stone').at(0,d/2+.6,1.55),box(w-.4,.05,2.9,0,1,'w_ocre').at(0,1.15,1.5),door(1.15,2.35,'s_bleu').at(0,1.12,.15)]
    for x in (-3.3,-1.15,1.15,3.3): g.append(extrude(ell(x,2.0,.80,.80).difference(ell(x,2.0,.665,.665)).intersection(rrect(x,2.5,2,1.0)),.64,.03,'stoneP').at(0,.30,0)); g.append(box(.24,.70,.5,.04,1,'stoneP').at(x,.0,2.80))
    g+=[window(.8,1.1,None,False).at(x,1.10,1.55) for x in (-3.3,3.3)]
    g+=[box(w+.35,d+.35,.28,.05,1,'stoneP').at(0,d/2-.0,3.2),box(w,d,2.9,.03,1,'w_creme').at(0,d/2,4.7)]
    for i,x in enumerate((-3.75,-2.25,-.75,.75,2.25,3.75)): g.append(window(.80,1.55,'s_bleu' if abs(x)>3 else None,False,True).at(x,-.04,4.75)); g.append(box(1.05,.20,.10,.03,1,'stoneP').at(x,-.10,5.88))
    for x in (-4.62,-1.5,1.5,4.62): g.append(box(.26,.14,2.9,.03,1,'stoneP').at(x,-.04,4.7))
    g+=[box(3.4,.72,.14,.03,1,'stoneP').at(0,-.42,3.55)]+[cyl(.035,.62,.01,8,'iron').at(-1.6+i*.2,-.72,3.62) for i in range(17)]+[box(3.4,.07,.07,.02,1,'iron').at(0,-.72,4.26)]
    for k,x in enumerate((-1.25,1.25)): g+=[tube([(x,-.6,4.1),(x,-1.35,5.0)],.03,8,'brass')]+[box(.02,.26,.60,.005,1,m).rx(0).at(x,-1.02+j*.27-.05,4.62+j*.0) for j,m in enumerate(('blue','white','red'))]
    g+=[box(w+.5,d+.5,.30,.06,1,'stoneP').at(0,d/2,6.28)]; z=6.4; D=d+.3; W=w+.3; ph=math.radians(56); H=D/2*math.tan(ph)*.92; hp=1.7
    # hipped roof
    A=np.array([[-W/2-.25,-.35,z],[W/2+.25,-.35,z],[W/2+.25,D+.05,z],[-W/2-.25,D+.05,z],[-W/2+hp,d/2,z+H],[W/2-hp,d/2,z+H]]); 
    def quad(ix,mat):
        P=A[ix]; n=np.cross(P[1]-P[0],P[-1]-P[0]); n/=np.linalg.norm(n); u=(P[1]-P[0])/np.linalg.norm(P[1]-P[0]); v=np.cross(n,u); uv=np.stack([(P-P[0])@u,(P-P[0])@v],1); t=[(0,i,i+1) for i in range(1,len(P)-1)]; return Mesh(P,np.tile(n,(len(P),1)),uv,t,mat)
    g+=[quad([0,1,5,4],'roof_a'),quad([2,3,4,5],'roof_a'),quad([1,2,5],'roof_a'),quad([3,0,4],'roof_a')]; rg=lambda a,b: tube([A[a]+(0,0,.04),A[b]+(0,0,.04)],.10,8,'ridgeA'); g+=[rg(0,4),rg(3,4),rg(1,5),rg(2,5),rg(4,5)]
    for x in (-3.0,3.0): g.append(dormer(None,'roof_a','w_creme').sc(1.25).at(x,.10,z+.55))
    # clock tower
    tw=2.7; g+=[box(tw,tw,4.9,.05,1,'stone').at(0,tw/2-.45,6.4+2.45-.2),box(tw+.35,tw+.35,.26,.05,1,'stoneP').at(0,tw/2-.45,11.1)]; ty=tw/2-.45
    for sx in (-1,1):
        for sy in (-1,1): g.append(box(.42,.42,1.75,.04,1,'stoneP').at(sx*(tw/2-.21),ty+sy*(tw/2-.21),12.1))
    g+=[box(tw+.45,tw+.45,.24,.05,1,'stoneP').at(0,ty,13.05)]; s=tw/2+.42; B=np.array([[-s,ty-s,13.17],[s,ty-s,13.17],[s,ty+s,13.17],[-s,ty+s,13.17],[0,ty,17.2]]); A2=A; A=B
    g+=[quad([0,1,4],'roof_a'),quad([1,2,4],'roof_a'),quad([2,3,4],'roof_a'),quad([3,0,4],'roof_a')]+[tube([B[i]+(0,0,.03),B[4]],.085,8,'ridgeA') for i in range(4)]+[cyl(.05,1.0,.01,8,'iron').at(0,ty,17.1),sphere(.16,14,'brass').at(0,ty,17.3),extrude(unary_union([ell(0,.08,.22,.15),Polygon([(.15,.05),(.42,.34),(.36,.0)]),ell(-.20,.26,.10,.10),Polygon([(-.29,.28),(-.38,.24),(-.29,.21)])]),.05,.01,'brass').at(0,ty,18.0),box(.9,.04,.04,.01,1,'brass').at(0,ty,17.75)]
    # letters
    p=textpoly('MAIRIE',FT+'Montserrat.ttf',.52,.10,var={'wght':800}); g.append(extrude(p,.10,.02,'brass').at(0,-.02+.0,3.55-.62+.0).at(0,-.20,.08)) 
    return join(g),dict(clock=(0,-.45-.02,8.75),bell=(0,ty,12.85),w=W,d=D,ty=ty)
def bellm(): return join([lathe([(0,0),(.10,0),(.14,-.05,.03),(.30,-.16,.08),(.36,-.55,.1),(.55,-.85,.05),(.57,-.90,.02),(.50,-.90)],28,'bell'),sphere(.12,14,'iron').at(0,0,-.84),box(1.7,.16,.16,.03,1,'timber').at(0,0,.12)])
def tree(seed=0,h=3.4,R=1.25,leaf=('leaf','leaf2','leaf3')):
    r=random.Random(seed); g=[tube([(0,0,0),(.05,.02,h*.3),(-.04,0,h*.62)],[.20,.15,.11],10,'trunk')]+[tube([(0,0,h*.42),(math.cos(a)*.55,math.sin(a)*.55,h*.68)],[.09,.05],8,'trunk') for a in (0.4,2.4,4.4)]
    cs=[(0,0,h*.86,R)]+[(math.cos(a)*R*.62,math.sin(a)*R*.62,h*(.74+.16*r.random()),R*.66) for a in np.linspace(0,6.28,7)[:-1]]+[(0,0,h*.86+R*.62,R*.6)]
    for x,y,z,q in cs:
        n=int(46*(q/R)**2)+8; m=r.choice(leaf); g.append(sphere(q*.86,14,m,rings=9).at(x,y,z))
        for i in range(n): zz=1-2*(i+.5)/n; a=i*2.39996+r.random()*.4; k=math.sqrt(1-zz*zz); g.append(sphere(q*r.uniform(.17,.27),7,r.choice(leaf),rings=5).at(x+k*math.cos(a)*q*.84,y+k*math.sin(a)*q*.84,z+zz*q*.84))
    return join(g)
def bush(seed=0,R=.5,fl=None): 
    r=random.Random(seed); g=[]
    for i in range(5): x,y=r.uniform(-1,1)*R*.8,r.uniform(-.5,.5)*R; g.append(sphere(R*r.uniform(.6,.85),12,r.choice(('leaf','leaf2','leaf3')),rings=8).at(x,y,R*.5))
    for i in range(50): a=r.uniform(0,6.28); q=r.uniform(.3,1.25)*R; g.append(sphere(R*r.uniform(.12,.2),7,fl if fl and r.random()<.35 else r.choice(('leaf','leaf2','leaf3')),rings=5).at(math.cos(a)*q,math.sin(a)*q*.8,R*(1.15-.6*(q/R/1.25)**2)+r.uniform(-.05,.1)))
    return join(g)
def lamppost(h=3.6):
    return join([lathe([(0,0),(.24,0,.03),(.24,.14,.03),(.15,.22,.03),(.13,.75,.03),(.075,.85,.03),(.055,h-.5,.01),(.10,h-.42,.02),(.05,h-.34,.02),(0,h-.34)],14,'iron')]+[torus(.17,.022,18,6,'iron',arc=300).rx(90).at(s*.20,0,h-.62) for s in (-1,1)]+[lathe([(0,h-.34),(.12,h-.34),(.21,h+.10),(0,h+.10)],6,'lamp'),lathe([(0,h+.10),(.27,h+.10,.02),(.16,h+.26,.03),(.05,h+.32,.02),(0,h+.40)],6,'iron')]+[tube([(math.cos(a)*.125,math.sin(a)*.125,h-.34),(math.cos(a)*.215,math.sin(a)*.215,h+.10)],.014,5,'iron') for a in np.linspace(0,6.28,7)[:-1]])
def fountain():
    return join([lathe([(0,0),(2.05,0,.05),(2.05,.18,.05),(1.92,.24,.04),(1.88,.56,.05),(2.02,.62,.04),(2.02,.76,.05),(1.70,.76,.05),(1.66,.42),(0,.42)],8,'stoneP').rz(22.5),cyl(1.68,.02,0,32,'waterS').at(0,0,.60),lathe([(0,.4),(.42,.4,.05),(.30,.75,.06),(.20,1.3,.05),(.26,1.42,.04),(.86,1.62,.08),(.92,1.74,.03),(.80,1.74,.03),(.70,1.66),(0,1.66)],24,'stoneP'),cyl(.80,.02,0,24,'waterS').at(0,0,1.69),lathe([(0,1.6),(.15,1.6),(.10,2.2,.04),(.16,2.3,.04),(.36,2.42,.05),(.40,2.50,.02),(0,2.50)],18,'stoneP'),sphere(.17,14,'brass').at(0,0,2.66)])
def wheel(r=.30,w=.18,mat='metal'): return join([lathe([(0,-w/2),(r*.62,-w/2),(r*.9,-w/2,.03),(r,-w/4,.03),(r,w/4,.03),(r*.9,w/2,.03),(r*.62,w/2),(0,w/2)],24,'rubber'),lathe([(0,w/2+.012),(r*.20,w/2+.012,.01),(r*.24,w/2-.01),(r*.60,w/2+.005,.01),(r*.62,w/2-.02)],24,mat)]).rx(90)
def car(paint='carp',top=None):
    """side profile in xz, front toward +x; returned so that front faces -y"""
    b=Polygon([(-1.35,.32),(-1.42,.62),(-1.30,.98),(-.95,1.04),(.55,1.02),(1.10,.92),(1.38,.74),(1.42,.40),(1.32,.28),(-1.2,.26)]).buffer(.10).buffer(-.02); 
    for x in (-.85,.85): b=b.difference(ell(x,.30,.38,.38))
    c=Polygon([(-1.12,.95),(-.88,1.52),(-.62,1.70),(.12,1.70),(.36,1.58),(.72,.98)]).buffer(.06); win=[Polygon([(-.93,1.06),(-.74,1.46),(-.55,1.58),(-.34,1.58),(-.34,1.06)]),Polygon([(-.24,1.06),(-.24,1.58),(.08,1.58),(.22,1.50),(.50,1.06)])]
    w=1.42; g=[extrude(b,w,.14,paint,back=False,seg=3).at(0,w/2,0),extrude(b,.02,0,paint).rz(180).sc(-1,1,1).at(0,w/2-.01,0) if False else extrude(affinity.scale(b,-1,1,origin=(0,0)),w/2,.14,paint,seg=3).rz(180)]
    g=[extrude(b,w/2,.14,paint,seg=3),extrude(affinity.scale(b,-1,1,origin=(0,0)),w/2,.14,paint,seg=3).rz(180),extrude(c,w/2-.10,.14,top or paint,seg=3),extrude(affinity.scale(c,-1,1,origin=(0,0)),w/2-.10,.14,top or paint,seg=3).rz(180)]
    for q in win: g+=[extrude(q.buffer(-.01),.02,0,'glass').at(0,-(w/2-.10)+.005,0),extrude(affinity.scale(q.buffer(-.01),-1,1,origin=(0,0)),.02,0,'glass').rz(180).at(0,(w/2-.10)-.005,0)]
    g+=[box(.03,w-.52,.44,.01,1,'glass').ry(-37).at(.58,0,1.30),box(.03,w-.56,.34,.01,1,'glass').ry(24).at(-1.02,0,1.34)]
    for s in (-1,1): g+=[sphere(.15,16,'frame',.6,1,1).at(1.40,s*.47,.70),sphere(.115,14,'lamp',.6,1,1).at(1.445,s*.47,.70),torus(.15,.022,18,6,'metal').ry(90).at(1.41,s*.47,.70),box(.06,.16,.10,.02,1,'s_rouge').at(-1.47,s*.50,.68),box(.16,.03,.035,.01,1,'metal').at(-.42,s*(w/2+.01),.90)]
    g+=[box(.10,w-.05,.11,.04,2,'metal').at(1.50,0,.40),box(.10,w-.05,.11,.04,2,'metal').at(-1.49,0,.42),box(.03,.46,.12,.01,1,'frame').at(1.555,0,.42),box(.03,.46,.12,.01,1,'frame').at(-1.55,0,.44)]+[box(.03,.40,.03,.01,1,'metal').at(1.47,0,.58+.06*i) for i in range(3)]
    for x in (-.85,.85):
        for s in (-1,1): g.append(wheel(.32,.22).rz(0 if s<0 else 180).at(x,s*(w/2-.10),.32))
    return join(g).rz(-90)
def cow():
    g=[box(.86,1.55,.84,.13,3,'white').at(0,0,1.02)]; r=random.Random(3)
    for x,y,z,a,b in ((-.432,-.35,1.12,.27,.22),(-.432,.42,.96,.22,.28),(.432,.05,1.14,.33,.20),(.432,-.5,.86,.15,.2),(.432,.55,1.2,.16,.13)): g.append(sphere(1,16,'black',.012,a,b).at(x,y,z))
    g+=[sphere(1,16,'black',.27,.30,.012).at(-.12,.32,1.44),sphere(1,16,'black',.2,.2,.012).at(.2,-.3,1.44)]
    for x in (-.27,.27):
        for y in (-.55,.55): g+=[box(.25,.27,.62,.06,2,'white').at(x,y,.36),box(.27,.29,.15,.04,1,'black').at(x,y,.075)]
    H=[box(.56,.50,.58,.11,3,'white').at(0,0,0),box(.50,.30,.30,.10,3,'c_pink').at(0,-.30,-.15),sphere(.035,8,'dark').at(-.10,-.455,-.10),sphere(.035,8,'dark').at(.10,-.455,-.10),sphere(1,16,'black',.16,.02,.20).at(-.14,-.245,.10)]
    for s in (-1,1): H+=[sphere(1,16,'eyew',.082,.022,.095).at(s*.14,-.252,.10),sphere(1,12,'eyek',.044,.012,.055).at(s*.13,-.272,.095),sphere(1,8,'eyehl',.015,.006,.018).at(s*.13-.012,-.283,.115),box(.26,.09,.15,.05,2,'white').ry(s*18).at(s*.38,.02,.16),tube([(s*.17,0,.27),(s*.25,-.01,.40),(s*.22,-.03,.50)],[.05,.04,.015],8,'horn')]
    H.append(extrude(stroke(arcpts(0,.06,.12,.09,215,325),.02),.01,0,'dark').at(0,-.45,-.24)); g.append(join(H).at(0,-.98,1.46)); g+=[box(.52,.10,.13,.04,2,'s_rouge').rx(20).at(0,-.80,1.14),lathe([(0,0),(.10,0,.01),(.06,.14,.03),(0,.16)],14,'brass').at(0,-.90,.93),tube([(0,.76,1.28),(0,.92,1.1),(.03,.95,.72)],.03,8,'white'),sphere(.07,10,'black').at(.03,.95,.66),sphere(.17,12,'c_pink',1,1,.7).at(0,.30,.58)]
    return join(g)
def dog(fur='d_fur',ear='d_ear',col='s_rouge'):
    g=[box(.32,.56,.30,.08,3,fur).at(0,0,.36)]+[box(.10,.11,.24,.03,2,fur).at(x,y,.12) for x in (-.10,.10) for y in (-.19,.19)]+[tube([(0,.26,.46),(0,.38,.60),(0,.36,.72)],[.045,.04,.02],8,fur),box(.30,.07,.07,.03,2,col).at(0,-.24,.46),sphere(.035,8,'brass').at(0,-.29,.41)]
    H=[box(.38,.34,.34,.09,3,fur),box(.20,.18,.15,.05,2,'white').at(0,-.21,-.07),sphere(1,10,'eyek',.045,.03,.035).at(0,-.305,-.02),extrude(stroke(arcpts(0,.03,.05,.05,210,330),.014),.006,0,'dark').at(0,-.30,-.10)]
    for s in (-1,1): H+=[sphere(1,12,'eyek',.035,.012,.045).at(s*.09,-.172,.05),sphere(1,8,'eyehl',.012,.005,.014).at(s*.09-.01,-.182,.065),box(.09,.15,.24,.04,2,ear).ry(s*14).at(s*.21,.0,.02)]
    g.append(join(H).at(0,-.32,.68)); return join(g)
def bench(): return join([box(1.7,.12,.06,.02,1,'timberL').at(0,-.17+i*.15,.46) for i in range(3)]+[box(1.7,.05,.12,.02,1,'timberL').rx(-12).at(0,.24+i*.03,.66+i*.17) for i in range(2)]+[join([tube([(0,-.24,0),(0,-.22,.42),(0,.16,.42),(0,.30,.95)],.032,8,'iron'),tube([(0,.24,0),(0,.16,.42)],.032,8,'iron')]).at(x,0,0) for x in (-.7,.7)])
def cafe_table(c='cloth'): return join([cyl(.44,.04,.015,28,'frame').at(0,0,.74),torus(.44,.02,32,6,'brass').at(0,0,.76),cyl(.035,.72,.01,10,'iron').at(0,0,.03),lathe([(0,0),(.26,0,.02),(.24,.04,.02),(.04,.10),(0,.10)],18,'iron')])
def cup(): return join([cyl(.085,.012,.005,16,'frame').at(0,0,0),lathe([(0,.012),(.035,.012),(.06,.05,.02),(.062,.10),(.052,.10),(.045,.05),(0,.03)],16,'frame'),cyl(.05,.004,0,14,'timber').at(0,0,.085),torus(.025,.008,12,6,'frame',arc=360).rx(90).at(.075,0,.06)])
def chair(c='s_rouge'): return join([box(.44,.42,.05,.02,1,c).at(0,0,.46),torus(.21,.022,20,6,c,arc=180).rx(90).at(0,.20,.70),box(.42,.03,.05,.01,1,c).at(0,.20,.70)]+[tube([(x,y,0),(x*.92,y*.92,.46)],.02,6,'iron') for x in (-.19,.19) for y in (-.18,.18)]+[tube([(x,.20,.46),(x,.20,.72)],.02,6,c) for x in (-.21,.21)]+[box(.03,.02,.32,.005,1,c).at(x,.20,.74) for x in (-.09,.0,.09)])
def parasol(m='aw_r'):
    g=[cyl(.03,2.35,.01,8,'frame'),cyl(.22,.10,.03,18,'iron')]; n=8
    for i in range(n):
        a0,a1=2*math.pi*i/n,2*math.pi*(i+1)/n; k=m+'1' if i%2 else m+'2'; P=np.array([(0,0,2.45),(math.cos(a0)*1.25,math.sin(a0)*1.25,2.02),(math.cos(a1)*1.25,math.sin(a1)*1.25,2.02),(math.cos(a0)*1.27,math.sin(a0)*1.27,1.84),(math.cos(a1)*1.27,math.sin(a1)*1.27,1.84)]); g.append(Mesh(P,np.zeros((5,3)),P[:,:2],[(0,1,2),(1,3,4),(1,4,2)],k).flat())
    return join(g+[sphere(.06,10,'brass').at(0,0,2.48)])
def scooter(e):
    e.Tx('turbo',tex.label('TURBO',256,84,'#e23b34','#fff6d8','LilitaOne-Regular.ttf' if os.path.exists(FT+'LilitaOne-Regular.ttf') else 'Montserrat.ttf')); e.M('turbo','#ffffff',rough=.3,coat=.6,tex='turbo')
    sg=box(.02,.42,.14,.0,1,'default'); lab=lambda s: Mesh([(0,-.21,-.07),(0,.21,-.07),(0,.21,.07),(0,-.21,.07)],[(s,0,0)]*4,[(0 if s>0 else 1,0),(1 if s>0 else 0,0),(1 if s>0 else 0,1),(0 if s>0 else 1,1)],[(0,1,2),(0,2,3)],'turbo')
    return join([wheel(.20,.13).rz(90).at(0,-.62,.20),wheel(.20,.13).rz(90).at(0,.52,.20),box(.34,.52,.10,.04,2,'red').at(0,-.12,.27),box(.36,.08,.62,.05,2,'red').rx(14).at(0,-.44,.60),tube([(0,-.62,.22),(0,-.50,.9),(0,-.46,1.02)],.035,8,'metal'),tube([(-.30,-.40,1.03),(0,-.47,1.03),(.30,-.40,1.03)],.03,8,'metal'),sphere(.10,14,'frame').at(0,-.56,.90),sphere(.075,12,'lamp').at(0,-.61,.90),box(.40,.66,.36,.14,3,'red').at(0,.42,.50),box(.34,.58,.12,.05,2,'timber').at(0,.32,.73),lab(1).at(.203,.44,.50),lab(-1).at(-.203,.44,.50),cyl(.05,.38,.02,12,'metal').rx(-100).at(.20,.55,.22)]+[capsule(.032,.10,8,'rubber').ry(90).at(s*.27-.05,-.40,1.03) for s in (-1,1)])
def crate(fr='fl_red',seed=0):
    r=random.Random(seed); g=[box(.72,.03,.09,.01,1,'timberL').at(0,s*.24,z) for s in (-1,1) for z in (.08,.20)]+[box(.03,.48,.09,.01,1,'timberL').at(s*.36,0,z) for s in (-1,1) for z in (.08,.20)]+[box(.70,.46,.03,.0,1,'timberL').at(0,0,.03)]
    for i in range(5):
        for j in range(3): g.append(sphere(.078,10,fr,rings=7).at(-.27+i*.135+r.uniform(-.01,.01),-.15+j*.15,.20+r.uniform(-.015,.02)))
    return join(g)
def cloud(seed=0,res=.16,sx=2.6):
    r=random.Random(seed); cs=[(r.uniform(-1,1)*sx,r.uniform(-.5,.5)*sx*.6,r.uniform(-.1,.35)*sx*.35,r.uniform(.45,.85)*sx*.45) for _ in range(9)]+[(0,0,.2*sx,.62*sx*.8)]
    def f(p):
        d=None
        for x,y,z,q in cs: k=np.linalg.norm((p-np.array([x,y,z],F))*np.array([1,1,1.15],F),axis=-1)-q; d=k if d is None else smin(d,k,.35)
        return np.maximum(d,-(p[...,2]+.42*sx*.6)*.9)
    L=sx*1.75; return sdfmesh(f,(-L,-L*.7,-sx*.6),(L,L*.7,sx*1.1),res*sx/2.6,'cloud')
def clod(w,d,seed=0,h=None):
    """clump of earth under an uprooted house, top at z=0"""
    r=random.Random(seed); h=h or min(w,d)*.62; g=[box(w+.5,d+.5,.22,.06,1,'grass').at(0,0,-.11)]; nx,ny=26,26; rg=np.random.default_rng(seed); 
    u=np.linspace(-1,1,nx); X,Y=np.meshgrid(u,u,indexing='ij'); R=np.maximum(np.abs(X),np.abs(Y)); Z=-(1-R**2.2)*h; nn=np.zeros_like(Z)
    for k in range(4): a,b=rg.uniform(1,6,2); p=rg.uniform(0,6.28,2); nn+=np.sin(X*a+p[0])*np.cos(Y*b+p[1])*.25
    Z=Z*(1+nn*.5)-.15; Z[R>.999]=-.12; V=np.stack([X*(w/2+.2)*(1-.0*R),Y*(d/2+.2),Z+rg.normal(0,.05,Z.shape)*(R<.99)],-1).reshape(-1,3); i=np.arange(nx*ny).reshape(nx,ny); a0=i[:-1,:-1].ravel();a1=i[1:,:-1].ravel();a2=i[1:,1:].ravel();a3=i[:-1,1:].ravel(); t=np.concatenate([np.stack([a0,a2,a1],1),np.stack([a0,a3,a2],1)]); g.append(Mesh(V,np.zeros_like(V),V[:,:2],t,'dirt').flat())
    for i in range(16): x,y=r.uniform(-.8,.8),r.uniform(-.8,.8); z=-(1-max(abs(x),abs(y))**2.2)*h-.1; s=r.uniform(.12,.34); g.append(box(s,s*.8,s*.7,.05,1,r.choice(('stoneP','dirt2'))).xf(T(x*w/2,y*d/2,z)@RZ(r.uniform(0,90))@RX(r.uniform(0,60))))
    for i in range(3): x,y=r.uniform(-.5,.5)*w,r.uniform(-.4,.4)*d; g.append(tube([(x,y,-h*.4),(x,y,-h-.35),(x+.18,y,-h-.55),(x+.45,y,-h-.55)],.075,10,'pipe')); g.append(torus(.085,.03,14,6,'pipe').at(x,y,-h-.15))
    for i in range(7): x,y=r.uniform(-.6,.6)*w/1.2,r.uniform(-.6,.6)*d/1.2; z=-h*.7; g.append(tube([(x,y,z),(x+r.uniform(-.2,.2),y,z-.5),(x+r.uniform(-.4,.4),y+r.uniform(-.2,.2),z-r.uniform(.8,1.2))],[.04,.025,.006],6,'trunk'))
    return join(g)
def crepe(R=.34):
    n=48;m=14; rr=np.linspace(0,1,m); a=np.linspace(0,2*math.pi,n+1); A,Q=np.meshgrid(a,rr); W=R*(1+.05*np.sin(A*5)+.03*np.sin(A*9+1))*Q; Z=.035*np.sin(A*3+1)*Q**2+.02*np.sin(A*7)*Q**3; V=np.stack([W*np.cos(A),W*np.sin(A),Z],-1).reshape(-1,3); i=np.arange(m*(n+1)).reshape(m,n+1); a0=i[:-1,:-1].ravel();a1=i[1:,:-1].ravel();a2=i[1:,1:].ravel();a3=i[:-1,1:].ravel(); t=np.concatenate([np.stack([a0,a1,a2],1),np.stack([a0,a2,a3],1)]); uv=np.stack([.5+Q*np.cos(A)*.48,.5+Q*np.sin(A)*.48],-1).reshape(-1,2)
    top=Mesh(V,np.zeros_like(V),uv,t,'crepe').smooth(); bot=Mesh(V-np.array([0,0,.018]),np.zeros_like(V),uv,t[:,::-1],'crepe').smooth(); return join([top,bot])
def crepe_tex(n=512):
    im=np.zeros((n,n,3),np.float32); im[:]=tex.hx('#f3c873'); r=np.random.default_rng(2); a=tex.noise(n,22,3,4)*.5+.5; im=im*(1-a[...,None]*.28)
    for _ in range(170): x,y,q=r.integers(0,n),r.integers(0,n),r.integers(4,17); o=im.copy(); cv2.circle(o,(int(x),int(y)),int(q),tuple(float(v) for v in tex.hx('#b8712c')),-1,cv2.LINE_AA); im=im*.55+o*.45
    return tex.u8(im)
import cv2,os
