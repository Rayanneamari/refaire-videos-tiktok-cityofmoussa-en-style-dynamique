"""Visages dessinés (cairo) posés sur l'avant de la tête : yeux d'animé, sourcils, bouche, joues, larmes. Repère : x droite, y haut, unités = tête (largeur 2, centre 0)."""
import cairo,math,numpy as np
N=1024
def hexa(c,a=1.): c=c.lstrip('#'); return [int(c[i:i+2],16)/255 for i in (0,2,4)]+[a]
def lerp(a,b,t): return a+(b-a)*t
D=dict(ex=.40,ey=.02,ew=.235,eh=.30,openL=1.,openR=1.,gx=0.,gy=0.,iris=.62,pupil=.46,tilt=0.,lid=0.,low=0.,brow=.0,ba=0.,bl=None,br=None,bw=.075,blen=.29,mouth='line',mo=0.,mw=.20,mx=0.,my=-.50,sm=.0,blush=.0,sweat=0.,tear=0.,soot=0.,happy=0.,ink='#1b1118',irisc='#7a4a1c',iris2='#e8a13a',browc='#3a2117',lash=1.,white='#fbf7f2',shock=0.,wrinkle=0.,hl=1.,nose=None,freck=0.,feu=0.,feuw=0.,lipc=None,teeth=1.,shade=1.,tache=0.,cils=0.,mous=0)
def face(n=N,**k):
    p=dict(D); p.update(k); s=cairo.ImageSurface(cairo.FORMAT_ARGB32,n,n); c=cairo.Context(s); c.translate(n/2,n/2); c.scale(n/2,-n/2); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    ink=hexa(p['ink'])
    if p['blush']>0:
        for sx in (-1,1):
            g=cairo.RadialGradient(sx*.60,-.24,0,sx*.60,-.24,.26); g.add_color_stop_rgba(0,.95,.30,.25,.42*p['blush']); g.add_color_stop_rgba(1,.95,.30,.25,0); c.set_source(g); c.rectangle(-1,-1,2,2); c.fill()
    if p['freck']>0:
        c.set_source_rgba(.45,.2,.1,.5*p['freck'])
        for x,y in ((.52,-.20),(.62,-.26),(.70,-.19),(.60,-.14)):
            for sx in (-1,1): c.arc(sx*x,y,.014,0,7); c.fill()
    if p['soot']>0:
        r=np.random.default_rng(4)
        for _ in range(26):
            x,y,q=r.uniform(-.95,.95),r.uniform(-.9,.95),r.uniform(.08,.30); g=cairo.RadialGradient(x,y,0,x,y,q); g.add_color_stop_rgba(0,.05,.04,.05,.55*p['soot']); g.add_color_stop_rgba(1,.05,.04,.05,0); c.set_source(g); c.arc(x,y,q,0,7); c.fill()
    if p['tache']>0: taches(c,p['tache'])
    if p['mous']: moustache(c,int(p['mous']))
    for sx,op,bz in ((-1,p['openL'],p['bl']),(1,p['openR'],p['br'])):
        eye(c,p,sx,op,ink); brow(c,p,sx,bz)
    mouth(c,p,ink)
    if p['nose']: c.set_source_rgba(*hexa(p['nose'],.55)); c.arc(0,-.20,.05,math.pi,2*math.pi); c.fill()
    if p['wrinkle']>0:
        c.set_source_rgba(*hexa(p['browc'],.45*p['wrinkle'])); c.set_line_width(.018)
        for sx in (-1,1):
            for q in (-1,0,1): x=sx*(p['ex']+p['ew']+.05); c.move_to(x,p['ey']+q*.03); c.line_to(x+sx*.10,p['ey']+q*.075); c.stroke()
    if p['sweat']>0:
        y=.52-.5*(p['sweat']%1.); c.save(); c.translate(.80,y); c.move_to(0,.13); c.curve_to(.02,.05,.07,.02,.07,-.03); c.curve_to(.07,-.09,-.07,-.09,-.07,-.03); c.curve_to(-.07,.02,-.02,.05,0,.13); c.set_source_rgba(.62,.85,1,.92); c.fill_preserve(); c.set_line_width(.016); c.set_source_rgba(.15,.35,.6,.9); c.stroke(); c.restore()
    s.flush(); a=np.frombuffer(s.get_data(),np.uint8).reshape(n,n,4)[...,[2,1,0,3]].astype(np.float32)/255.; al=a[...,3:]; a=a.copy(); a[...,:3]=np.where(al>1e-3,a[...,:3]/np.maximum(al,1e-3),0); return a
def moustache(c,g=1):
    """moustache de suie laissée par l'explosion : 1 guidon, 2 morse, 3 longues pointes cirées"""
    import random; r=random.Random(g); N='.060,.050,.070'; col=(.060,.050,.070)
    for sx in (-1,1):                                                          # poudre autour
        for _ in range(16): x,y,q=sx*r.uniform(.02,.66),r.uniform(-.46,-.16),r.uniform(.05,.13); h=cairo.RadialGradient(x,y,0,x,y,q); h.add_color_stop_rgba(0,*col,.30); h.add_color_stop_rgba(1,*col,0); c.set_source(h); c.arc(x,y,q,0,7); c.fill()
    c.set_source_rgba(*col,.97)
    for sx in (-1,1):
        X=lambda x,y: (sx*x,y)
        if g==1: c.move_to(*X(-.01,-.24)); c.curve_to(*X(.14,-.17),*X(.30,-.20),*X(.44,-.27)); c.curve_to(*X(.56,-.33),*X(.66,-.26),*X(.62,-.13)); c.curve_to(*X(.78,-.24),*X(.70,-.44),*X(.52,-.44)); c.curve_to(*X(.34,-.45),*X(.14,-.44),*X(-.01,-.36))
        elif g==2: c.move_to(*X(-.01,-.22)); c.curve_to(*X(.18,-.17),*X(.42,-.24),*X(.52,-.44)); c.curve_to(*X(.56,-.54),*X(.52,-.62),*X(.46,-.66)); c.curve_to(*X(.42,-.52),*X(.24,-.42),*X(-.01,-.40))
        else: c.move_to(*X(-.01,-.26)); c.curve_to(*X(.16,-.20),*X(.34,-.26),*X(.50,-.16)); c.curve_to(*X(.60,-.10),*X(.64,.02),*X(.66,.14)); c.curve_to(*X(.72,-.06),*X(.66,-.24),*X(.48,-.32)); c.curve_to(*X(.32,-.39),*X(.14,-.38),*X(-.01,-.35))
        c.close_path(); c.fill()
    for _ in range(34):                                                        # bord poudreux
        sx=r.choice((-1,1)); x=r.uniform(.04,.60); y=(-.235-.10*x if g!=3 else -.23+.12*x)+r.uniform(-.03,.05); c.set_source_rgba(*col,.75); c.arc(sx*x,y,r.uniform(.006,.018),0,7); c.fill()
def taches(c,k):
    """traces de suie : trois doigts passés sur la joue, une pointe sur le nez, un frottis au front"""
    def trait(P,w,a):
        for q in range(5):
            c.set_line_width(w*(1-.17*q)); c.set_source_rgba(.13,.11,.15,a*.30); c.move_to(*P[0]); c.curve_to(*P[1],*P[2],*P[3]); c.stroke()
    for i in range(3): y=-.215-.085*i; trait([(.80+.02*i,y+.085),(.70,y+.045),(.60,y+.01),(.47+.055*i,y-.035)],.062-.008*i,.92*k)
    trait([(-.035,-.165),(-.01,-.185),(.03,-.175),(.055,-.15)],.085,.85*k); trait([(-.72,.60),(-.62,.655),(-.52,.665),(-.42,.64)],.075,.75*k)
def eyepath(c,x,y,w,h,op,tilt,lid,low,sx):
    """amande : paupière haute (op = ouverture), basse"""
    t=tilt*sx; hu=h*op*(1-.0); hl=h*(.86*min(1,op*1.15)-low*.7)
    xo,xi=x+sx*w,x-sx*w; yo,yi=y+t*.5+.02,y-t*.5
    c.move_to(xi,yi); c.curve_to(xi+sx*w*.10,yi+hu*1.05*(1-lid*.55),xo-sx*w*.35,yo+hu*1.12*(1-lid*.35),xo,yo); c.curve_to(xo-sx*w*.12,yo-hl*.92,xi+sx*w*.45,yi-hl*1.12,xi,yi); c.close_path()
def eye(c,p,sx,op,ink):
    x,y,w,h=sx*p['ex'],p['ey'],p['ew'],p['eh']
    if p['happy']>.5:                    # ^ ^
        c.set_line_width(.062); c.set_source_rgba(*ink); c.move_to(x-w*.95,y-.05); c.curve_to(x-w*.5,y+.20,x+w*.5,y+.20,x+w*.95,y-.05); c.stroke(); return
    if op<.10:                           # fermé : trait courbe et cils
        c.set_line_width(.052); c.set_source_rgba(*ink); c.move_to(x-w,y-.02); c.curve_to(x-w*.5,y-.13,x+w*.5,y-.13,x+w,y-.02); c.stroke()
        if p['lash']>1:
            c.set_line_width(.026)
            for q in (-.7,-.25,.25,.7): c.move_to(x+w*q,y-.095+abs(q)*.05); c.line_to(x+w*q*1.22,y-.19+abs(q)*.05); c.stroke()
        return
    c.save(); eyepath(c,x,y,w,h,op,p['tilt'],p['lid'],p['low'],sx); c.set_source_rgba(*hexa(p['white'])); c.fill_preserve(); c.clip()
    ri=min(w,h)*p['iris']*(1-.45*p['shock']); ix,iy=x+p['gx']*w*.55,y+p['gy']*h*.45+.005
    c.save(); c.translate(ix,iy); c.scale(1,1.12); c.arc(0,0,ri,0,7); g=cairo.LinearGradient(0,ri,0,-ri); a,b=hexa(p['irisc']),hexa(p['iris2']); g.add_color_stop_rgba(0,*a); g.add_color_stop_rgba(.55,*[lerp(a[i],b[i],.55) for i in range(4)]); g.add_color_stop_rgba(1,*b); c.set_source(g); c.fill_preserve(); c.set_line_width(ri*.20); c.set_source_rgba(*ink); c.stroke()
    c.arc(0,0,ri*p['pupil']*(1-.3*p['shock']),0,7); c.set_source_rgba(*ink); c.fill()
    if p['hl']>0: c.arc(-ri*.34,ri*.42,ri*.29*p['hl'],0,7); c.set_source_rgba(1,1,1,1); c.fill(); c.arc(ri*.36,-ri*.42,ri*.14*p['hl'],0,7); c.set_source_rgba(1,1,1,.9); c.fill()
    if p['feu']>0:                       # la flamme se reflète dans l'iris
        q=p['feu']; b=-ri*.86; h_=ri*1.30*q; wv=p['feuw']; c.new_path(); c.move_to(0,b); c.curve_to(ri*.72*q,b+.04*ri,ri*.46*q,b+h_*.52,ri*.20*wv,b+h_); c.curve_to(-ri*.20*q,b+h_*.58,-ri*.72*q,b+.10*ri,0,b); g=cairo.LinearGradient(0,b,0,b+h_); g.add_color_stop_rgba(0,1,.98,.80,min(1,q*1.6)); g.add_color_stop_rgba(.45,1,.80,.25,min(1,q*1.5)); g.add_color_stop_rgba(1,1,.38,.05,.25*q); c.set_source(g); c.fill()
    c.restore()
    if p['shade']: g=cairo.LinearGradient(0,y+h*op*.95,0,y+h*op*.20); g.add_color_stop_rgba(0,.25,.15,.30,.45*p['shade']); g.add_color_stop_rgba(1,.25,.15,.30,0); c.set_source(g); c.rectangle(x-1,y-1,2,2); c.fill()      # ombre de la paupière
    if p['tear']>0: c.set_source_rgba(.66,.88,1,.75); c.rectangle(x-w,y-h,2*w,h*(.25+.45*p['tear'])); c.fill(); c.set_source_rgba(1,1,1,.8); c.arc(x-w*.4,y-h*.52+.25*h*p['tear'],.03,0,7); c.fill()
    c.restore()
    eyepath(c,x,y,w,h,op,p['tilt'],p['lid'],p['low'],sx); c.set_line_width(.022); c.set_source_rgba(*ink); c.stroke()
    # trait épais de la paupière haute + pointe
    t=p['tilt']*sx; hu=h*op; xo,xi=x+sx*w,x-sx*w; yo,yi=y+t*.5+.02,y-t*.5
    c.set_source_rgba(*ink); c.set_line_width(.058); c.move_to(xi+sx*w*.04,yi+hu*.34); c.curve_to(xi+sx*w*.18,yi+hu*1.0*(1-p['lid']*.55),xo-sx*w*.35,yo+hu*1.12*(1-p['lid']*.35),xo,yo); c.stroke()
    if p['lash']>0: c.set_line_width(.040); c.move_to(xo-sx*.01,yo+.015); c.line_to(xo+sx*.055,yo+.075); c.stroke()
    if p['cils']>0:                      # deux cils de plus, en éventail
        c.set_line_width(.038)
        for a,b,dx,dy in ((.10,.42,.068,.052),(.27,.72,.056,.066)): c.move_to(xo-sx*w*a,yo+hu*b*.93); c.line_to(xo-sx*w*a+sx*dx,yo+hu*b*.93+dy); c.stroke()
def brow(c,p,sx,bz):
    z,a,l,w=p['brow'],p['ba'],p['blen'],p['bw']; cv=.05
    if bz: z=bz.get('z',z); a=bz.get('a',a); l=bz.get('l',l); cv=bz.get('c',cv)
    if l<=0: return
    x,y=sx*p['ex'],p['ey']+p['eh']+.17+z; ca=math.radians(a); xi,yi=x-sx*l*math.cos(ca),y-l*math.sin(ca); xo,yo=x+sx*l*math.cos(ca),y+l*math.sin(ca)     # a>0 : coin intérieur bas = fâché
    c.set_source_rgba(*hexa(p['browc'])); n=14; P=[]
    for i in range(n+1): t=i/n; P.append((lerp(xi,xo,t),lerp(yi,yo,t)+cv*4*t*(1-t),w*(1.0-.55*t)*(.75+.25*min(1,t*6))))
    c.new_path()
    for i,(X,Y,W) in enumerate(P): (c.move_to if i==0 else c.line_to)(X,Y+W/2)
    for X,Y,W in P[::-1]: c.line_to(X,Y-W/2)
    c.close_path(); c.fill_preserve(); c.set_line_width(.02); c.stroke()
def mouth(c,p,ink):
    k,o,w,x,y,sm=p['mouth'],p['mo'],p['mw'],p['mx'],p['my'],p['sm']; c.set_source_rgba(*ink); c.set_line_width(.040)
    if k=='none': return
    if k=='line' or (k in('open','big','smile') and o<.06): c.move_to(x-w,y+sm*.5*w); c.curve_to(x-w*.5,y-sm*.55*w,x+w*.5,y-sm*.55*w,x+w,y+sm*.5*w); c.stroke(); return
    if k=='wavy':
        c.move_to(x-w,y)
        for i in range(4): a=x-w+i*w/2; q=(1,-1)[i%2]*.055; c.curve_to(a+w*.16,y+q,a+w*.34,y+q,a+w*.5,y)
        c.stroke(); return
    if k=='o': c.save(); c.translate(x,y); c.scale(w*.55,max(.02,w*.55*(.5+o))); c.arc(0,0,1,0,7); c.restore(); c.set_source_rgba(.28,.05,.08,1); c.fill_preserve(); c.set_line_width(.032); c.set_source_rgba(*ink); c.stroke(); return
    if k=='teeth':
        h=.10+.10*o; r=.05; X0,Y0=x-w,y-h/2; c.new_sub_path(); c.arc(X0+2*w-r,Y0+r,r,-math.pi/2,0); c.arc(X0+2*w-r,Y0+h-r,r,0,math.pi/2); c.arc(X0+r,Y0+h-r,r,math.pi/2,math.pi); c.arc(X0+r,Y0+r,r,math.pi,1.5*math.pi); c.close_path(); c.set_source_rgba(1,.99,.96,1); c.fill_preserve(); c.set_line_width(.032); c.set_source_rgba(*ink); c.stroke_preserve(); c.save(); c.clip(); c.set_line_width(.012); c.set_source_rgba(.4,.3,.3,.7); c.move_to(x-w,y); c.line_to(x+w,y)
        for i in range(1,6): c.move_to(x-w+i*w/3,y-h); c.line_to(x-w+i*w/3,y+h)
        c.stroke(); c.restore(); return
    # ouverte : haut presque droit, bas arrondi ; langue et dents
    h=o*.46; u=.10*sm; c.move_to(x-w,y+u); c.curve_to(x-w*.5,y+.03+h*.16-u,x+w*.5,y+.03+h*.16-u,x+w,y+u); c.curve_to(x+w*.92,y-h*1.15,x-w*.92,y-h*1.15,x-w,y+u); c.close_path(); c.set_source_rgba(.30,.05,.09,1); c.fill_preserve(); c.save(); c.clip()
    c.set_source_rgba(.88,.34,.36,1); c.save(); c.translate(x,y-h*.92); c.scale(w*.62,h*.40+.001); c.arc(0,0,1,0,7); c.restore(); c.fill()
    if p['teeth'] and h>.10: c.set_source_rgba(1,.99,.96,1); c.rectangle(x-w,y+.03-min(.055,h*.22),2*w,.3); c.fill()
    c.restore(); c.move_to(x-w,y+u); c.curve_to(x-w*.5,y+.03+h*.16-u,x+w*.5,y+.03+h*.16-u,x+w,y+u); c.curve_to(x+w*.92,y-h*1.15,x-w*.92,y-h*1.15,x-w,y+u); c.close_path(); c.set_line_width(.034); c.set_source_rgba(*ink); c.stroke()
if __name__=='__main__':
    import cv2
    T=[dict(),dict(gx=.6,mouth='open',mo=.4,sm=.5),dict(shock=1,openL=1.18,openR=1.18,brow=.12,ba=-12,mouth='o',mo=.6),dict(tilt=.10,ba=22,brow=-.10,lid=.35,mouth='teeth',mw=.26),dict(happy=1,mouth='open',mo=.8,sm=1,mw=.30,blush=1,brow=.08),dict(openL=0,openR=0,lash=2,blush=1,mouth='o',mw=.10),dict(tear=.6,ba=-22,mouth='wavy',brow=.03),dict(soot=1,blen=0,mouth='line',openL=1.1,openR=1.1,shock=.6),dict(openL=.45,openR=.45,ba=4,brow=-.06,mouth='line',sm=-.6),dict(sweat=.3,gy=.6,mouth='wavy',mw=.14)]
    im=[]
    for t in T: a=face(420,**t); bg=np.array([.90,.62,.42]); im.append(a[...,:3]*a[...,3:]+bg*(1-a[...,3:]))
    im=np.concatenate([np.concatenate(im[:5],1),np.concatenate(im[5:],1)]); cv2.imwrite('/home/user/anime/tests/faces.png',(im[...,::-1]*255).astype(np.uint8))
