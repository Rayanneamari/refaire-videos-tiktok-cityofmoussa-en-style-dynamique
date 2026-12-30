"""Texte des deux vidéos, ligne de temps (voix réelle si elle existe, sinon provisoire) et découpage en plans."""
import json,os,re
LIG1=[('a01','plume',"Dans ce monde, chacun naît avec une bougie.",.45),('a02','plume',"Tant qu'elle brûle, t'as un pouvoir.",.18),('a03','plume',"Lui, il soulève des maisons.",.16),('a04','plume',"Elle, c'est la foudre. Elle s'en sert pour le café.",.16),('a05','plume',"Et lui, c'est Yvon. Il retourne les crêpes. Toutes les crêpes.",.18),
('a06','plume',"Moi, c'est Plume. Et ma bougie… elle a pas de mèche.",.40),('a07','plume',"J'ai essayé au lance-flammes. Elle a rien senti. Mes sourcils, si.",.22),('a08','plume',"Personne voulait de moi. Sauf Yvon.",.30),('y01','yvon',"Quand ça marche pas d'un côté, petit… tu retournes.",.40),('a09','plume',"Il parlait des crêpes. Enfin… je croyais.",.35),
('b01','plume',"Et ici, y a une seule règle. On souffle pas. Jamais.",.35),('b02','plume',"Même sur sa soupe.",.16),('b03','plume',"Le prof de flûte est en prison.",.18),('b04','plume',"Parce que si ta bougie s'éteint… tu deviens une statue de cire.",.22),('b05','plume',"Alors on a tout interdit. Même le vent.",.28),('b06','plume',"Et ce soir… la girouette a tourné.",.45),
('v01','souffleur',"Bonsoir. … Bonne nuit.",1.1),('c01','plume',"Un Souffleur. Il éteignait les gens… comme on éteint un couloir.",.55),('k01','plume',"Le costaud lui a jeté une maison. Il a fait… un pas.",.40),('k02','plume',"Mamie a envoyé toute la foudre du quartier. Il a même pas ouvert les yeux.",3.0),
('v02','souffleur',"Bonne nuit. … Bonne nuit, madame.",.95),('c02','plume',"Elle est déjà éteinte, monsieur.",1.5),('v03','souffleur',"Une bougie sans mèche… ça ne sert à rien.",.45)]
LIG2=[('y02','yvon',"Hé ! Touche pas à mon apprenti !",.42),('k03','plume',"Un crêpier contre un Souffleur. Et… il gagnait.",.50),('y03','yvon',"Petit… tu retournes.",1.65),('v04','souffleur',"Bonne nuit.",.55),
('c03','plume',"Quinze ans… que je la regardais à l'envers.",2.3),('v05','souffleur',"Qui… qui l'a allumée ?",1.9),('c04','plume',"Ben… vous.",.40),('c05','plume',"Allez-y. Soufflez.",17.55),('c06','plume',"Retour… de flamme !",2.9),
('d01','plume',"Et chaque flamme est rentrée chez elle.",5.3),('y04','yvon',"Voilà. Cuite des deux côtés.",.95),('d02','plume',"Ma bougie avait dix anneaux. Il en reste neuf.",.45),('d03','plume',"Et en dessous… y avait un mot.",.62),('d04','plume',"Ne retourne jamais cette bougie. Signé, Maman.",.50),('d05','plume',"Oups.",.75)]
# ---------------------------------------------------------------- épisode 2 ; pause = silence avant la ligne, ou ('fin',ligne,écart) : début à écart secondes de la fin de cette ligne
C2=(1.15,2.25,3.35,4.55,5.75,6.85,8.05,9.55)                                     # combat 2 : instants des huit coups, depuis la fin de e12
LIG3=[('e01','plume',"Maman m'avait écrit : ne retourne jamais cette bougie.",.40),('e02','plume',"Je l'ai retournée.",.28),('e03','plume',"Je l'ai vite remise à l'envers.",.62),('e04','plume',"Trop tard.",.42),('e05','plume',"Dix Souffleurs. S'ils éteignent ta bougie, t'es une statue.",.30),
('y05','yvon',"Tout le monde dedans !",.35),('e06','plume',"Deux cents personnes. Douze chaises.",1.10),('u01','suie',"Bravo pour la porte. Et la cheminée ?",3.35),('e07','plume',"Elle, c'est Suie. Elle brûle sa bougie par les deux bouts.",.30),('u02','suie',"Je vais deux fois plus vite. Je dure deux fois moins.",.30),
('x01','bete',"Ah… ah… ah…",.95),('u03','suie',"Lui, s'il éternue, y a plus de quartier.",.50),('u04','suie',"Et l'autre… le regardez surtout pas.",.22),('x02','bete',"Haaaaah…",.25),('e08','plume',"Un bâillement, ça s'attrape. Et bâiller… c'est souffler.",.12),
('e09','plume',"J'ai bâillé aussi. Mais une bougie à l'envers, ça s'éteint pas.",1.9),('u05','suie',"Raté. J'en ai deux.",1.0),('u06','suie',"Ferme les yeux. Et tape !",.28),('u07','suie',"Aïe !",2.6),('e10','plume',"Pardon !",.10),
('e11','plume',"Chaque retour de flamme me coûte un anneau. À zéro, la statue, c'est moi.",5.2),('e12','plume',"Neuf anneaux. Neuf Souffleurs. Ça tombe juste.",.18)]+[('e13%d'%k,'plume',m+' !',('fin','e12',C2[k]-.06)) for k,m in enumerate(('Huit','Sept','Six','Cinq','Quatre','Trois','Deux','Un'))]+[
('e14','plume',"Un anneau. Un Souffleur. J'adore les maths.",('fin','e12',10.8)),('v06','souffleur',"Re-bonsoir.",1.6),('e15','plume',"Ils se regonflent.",2.4)]
LIG4=[('v07','souffleur',"Vous avez un anneau. Nous avons toute la nuit.",.45),('u08','suie',"Cours. Je les occupe.",1.55),('g01','plume',"Tu vas t'éteindre !",.12),('u09','suie',"Une bougie, c'est pas fait pour durer. C'est fait pour éclairer.",.25),('u140','suie',"Ha !",('fin','u09',.95)),('u141','suie',"Hop !",('fin','u09',2.15)),('u142','suie',"Yaah !",('fin','u09',4.10)),('u10','suie',"Raté ! J'en ai…",('fin','u09',5.95)),
('g02','plume',"Un par un, ils se regonflent. Il me les fallait tous, d'un coup.",1.95),('z01','maman',"Retourne-les. Tous.",.55),('y06','yvon',"Quand ça marche pas d'un côté, petit…",2.75),('g03','plume',"On retourne toute la ville.",.18),('y07','yvon',"Et toi ? Il te reste qu'un anneau.",.35),('g04','plume',"Une bougie, c'est pas fait pour durer.",.45),
('g05','plume',"On s'est passé le mot. À l'envers, une bougie, ça s'éteint pas.",.60),('y09','yvon',"Retourne ta bougie.",.35),('g06','plume',"Mille personnes, de la cire chaude sur la tête. Et interdit de crier.",4.15),('g07','plume',"Bonsoir.",3.0),('v08','souffleur',"Bonne nuit, petit.",1.45),('g08','plume',"Maintenant !",.35),('g09','plume',"Retour de flamme !",.45),
('u12','suie',"Deux ! … J'ai raté quoi ?",7.3),('g10','plume',"Neuf Souffleurs sur la lune. Et plus personne pour les regonfler.",.45),('x04','bete',"Ah… ah… Atchoum !",.45),('g11','plume',"Il a éteint la lune.",.75),('u13','suie',"Attends… ils étaient pas dix ?",.95),('g12','plume',"Zéro.",3.1),
('z02','maman',"Je t'avais écrit… de ne jamais la retourner.",3.0),('g13','plume',"Maman ?",.9),('g14','plume',"C'est toi… qui m'as soufflé la réponse.",3.2),('z03','maman',"Bonne nuit, mon cœur.",.9)]
PARTIES=dict(p1=LIG1,p2=LIG2,p3=LIG3,p4=LIG4); FINS=dict(p1=2.15,p2=3.6,p3=2.1,p4=4.2); CAD=dict(plume=16.5,yvon=14.,souffleur=10.5,suie=17.,maman=10.5,bete=6.5)
LIG=LIG1; FIN=FINS['p1']
TL=os.environ.get('CHRONO') or '/home/user/anime/audio/timeline_%s.json'          # CHRONO : autre ligne de temps, pour les essais
def _mots(txt,t0,cad):
    out=[]; t=t0
    for w in txt.split():
        if not re.sub(r'\W','',w): t+=.35 if w=='…' else .0; continue
        d=max(.10,len(re.sub(r'\W','',w))/cad); out.append([w,round(t,3),round(t+d,3)]); t+=d+.02+(.38 if w.endswith('…') else .24 if w[-1:] in '.!?' else .12 if w[-1:]==',' else 0)
    return out
def provisoire(part='p1'):
    L={}; t=0
    for i,q,tx,p in PARTIES[part]: t=L[p[1]]['t1']+p[2] if isinstance(p,tuple) else t+p; W=_mots(tx,t,CAD[q]); L[i]=dict(t0=W[0][1],t1=W[-1][2],words=W,sp=q,text=tx); t=W[-1][2]
    return dict(lines=L,total=t+FINS[part],prov=True)
def ligne_temps(part='p1'): return json.load(open(TL%part)) if os.path.exists(TL%part) else provisoire(part)
N_=lambda x: re.sub(r"[^\w']",'',x.lower().replace('’',"'"))
class Temps:
    def __init__(s,part='p1'): s.part=part; s.d=ligne_temps(part); s.L=s.d['lines']; s.total=s.d['total']
    def w(s,l,mot=None,off=0.,n=0,end=False):
        q=s.L[l]
        if mot is None: return (q['t1'] if end else q['t0'])+off
        k=[a for a in q['words'] if N_(mot)==N_(a[0])] or [a for a in q['words'] if N_(mot) in N_(a[0])]
        if not k: raise KeyError((l,mot,[a[0] for a in q['words']]))
        return k[min(n,len(k)-1)][2 if end else 1]+off
D1=[('s01',lambda w:0.),('s02',lambda w:w('a02')-.12),('s04',lambda w:w('a03')-.10),('s05',lambda w:w('a04')-.10),('s06',lambda w:w('a04','Elle',-.06,1)),('s07',lambda w:w('a05')-.12),('s08',lambda w:w('a05','Toutes',-.08)),('s09',lambda w:w('a06')-.28),('s10',lambda w:w('a07')-.12),('s11',lambda w:w('a07','Elle',-.16)),
('s12',lambda w:w('a08')-.14),('s14',lambda w:w('y01')-.32),('s15',lambda w:w('a09')-.14),('s16',lambda w:w('b01')-.28),('s17',lambda w:w('b02')-.10),('s18',lambda w:w('b03')-.10),('s19',lambda w:w('b04')-.12),('s20',lambda w:w('b05')-.14),('s21',lambda w:w('b06')-.30),
('s22',lambda w:w('v01')-.95),('s23',lambda w:w('v01','Bonne',-.30)),('s24',lambda w:w('c01')-.30),('s25',lambda w:w('c01','Il',-.10)),
('k1',lambda w:w('k01')-.14),('k2',lambda w:w('k01','une',-.05)),('k3',lambda w:w('k01','Il',-.12)),('k4',lambda w:w('k01',None,.25,end=True)),('k5',lambda w:w('k01',None,1.25,end=True)),('k6',lambda w:w('k02')-.14),('k7',lambda w:w('k02','foudre',-.10)),('k8',lambda w:w('k02','pas',-.10)),
('s26',lambda w:w('v02')-.28),('s27',lambda w:w('v02','Bonne',-.20,1)),('s28',lambda w:w('c02')-1.35),('s29',lambda w:w('v03')-.32),('s29b',lambda w:w('v03','ça',-.22)),('s29c',lambda w:w('v03',None,.46,end=True))]
DUEL=[('f1',1.40),('f2',1.70),('f3',1.30),('f4',1.10),('f5',1.20),('f6',1.10),('f7',1.00),('g1',1.60),('g2',1.30),('f8',1.55),('f9',1.20),('h1',1.05),('h2',1.55)]
D2=[('s30',lambda w:0.),('m1',lambda w:w('k03')-.28),('m2',lambda w:w('k03','Souffleur',.20,end=True)),('m3',lambda w:w('k03','Souffleur',1.50,end=True)),('m4',lambda w:w('k03','Et',-.16)),('m5',lambda w:w('k03',None,.20,end=True)),('s31',lambda w:w('y03')-.55),
('s32',lambda w:w('v04')-.30),('s33',lambda w:w('v04',None,.75,end=True)),('s34',lambda w:w('c03')-.35),('s35',lambda w:w('c03',None,.10,end=True)),('s36',lambda w:w('v05')-.30),('s37',lambda w:w('c04')-.16),*[(n,(lambda q: lambda w:w('c04',None,.22+q,end=True))(sum(d for _,d in DUEL[:k]))) for k,(n,_) in enumerate(DUEL)],('s38',lambda w:w('c05')-.14),('s39',lambda w:w('c05',None,.12,end=True)),('s40',lambda w:w('c06')-1.35),('s41',lambda w:w('c06')-.18),
('s42',lambda w:w('c06','de',-.33)),('s43',lambda w:w('d01')-3.35),('s44',lambda w:w('d01')-1.85),('s45',lambda w:w('d01')-.25),('s46',lambda w:w('d01','rentrée',-.12)),('s47',lambda w:w('y04')-.72),('s48',lambda w:w('d02')-.18),('s49',lambda w:w('d03')-.14),('s50',lambda w:w('d04')-.18),('s51',lambda w:w('d05')-.45),('s52',lambda w:w('d05',None,.28,end=True))]
# partie 3 : le siège, la crêperie, Suie, les bâillements, combat 1 les yeux fermés, combat 2 le compte à rebours
K1=lambda q: (lambda w: w('u06',None,.18+q,end=True)); K2=lambda q: (lambda w: w('e12',None,q,end=True))
D3=[('n01',lambda w:0.),('n02',lambda w:w('e02')-.14),('n03',lambda w:w('e03')-.40),('n04',lambda w:w('e04')-.22),('n05',lambda w:w('e05')-.14),('n06',lambda w:w('e05','ta',-.10)),('n07',lambda w:w('y05')-.22),('n08',lambda w:w('y05',None,.12,end=True)),('n09',lambda w:w('e06')-.16),('n10',lambda w:w('u01')-3.05),('n11',lambda w:w('u01')-.30),('n12',lambda w:w('e07')-.12),('n13',lambda w:w('u02')-.12),
('n15',lambda w:w('x01')-.55),('n16',lambda w:w('u03')-.16),('n17',lambda w:w('u04')-.10),('n18',lambda w:w('e08')-.16),('n19',lambda w:w('e08',None,.10,end=True)),('n20',lambda w:w('e09')-.72),('n21',lambda w:w('u05')-1.16),('n22',lambda w:w('u06')-.12),
('n23',K1(0.)),('n24',K1(1.15)),('n25',lambda w:w('u07')-.42),('n26',lambda w:w('e10',None,.16,end=True)),('n27',lambda w:w('e10',None,1.46,end=True)),('n28',lambda w:w('e10',None,2.46,end=True)),('n29',lambda w:w('e10',None,3.36,end=True)),('n30',lambda w:w('e11')-.55),('n31',lambda w:w('e12')-.10),
*[('n%d'%(32+k),K2(.12 if k==0 else C2[k-1]+.34)) for k in range(8)],('n40',lambda w:w('e14')-.16),('n41',lambda w:w('e14',None,.14,end=True)),('n42',lambda w:w('v06')-.34),('n43',lambda w:w('v06',None,.30,end=True)),('n44',lambda w:w('e15')-.12)]
# partie 4 : le cercle, Suie contre neuf, la voix, la ville à l'envers, la vague, Maman
D4=[('o01',lambda w:0.),('o02',lambda w:w('v07','Nous')-.14),('o03',lambda w:w('v07',None,.12,end=True)),('o04',lambda w:w('u08')-.30),('o05',lambda w:w('g01')-.08),('o06',lambda w:w('u09')-.14),('o07',lambda w:w('u09',None,.28,end=True)),('o08',lambda w:w('u10',None,.34,end=True)),
('o09',lambda w:w('g02')-.62),('o10',lambda w:w('z01')-.34),('o11',lambda w:w('z01',None,.30,end=True)),('o12',lambda w:w('y06')-1.55),('o13',lambda w:w('y06')-.16),('o14',lambda w:w('g03')-.10),('o15',lambda w:w('y07')-.18),('o16',lambda w:w('g04')-.24),
('o17',lambda w:w('g05')-.34),('o18',lambda w:w('y09')-.20),('o19',lambda w:w('y09',None,.12,end=True)),('o20',lambda w:w('g06')-2.80),('o21',lambda w:w('g06')-.14),('o22',lambda w:w('g06','Et')-.12),('o23',lambda w:w('g06',None,.22,end=True)),('o24',lambda w:w('g06',None,1.36,end=True)),
('o25',lambda w:w('g07')-.62),('o26',lambda w:w('v08')-1.10),('o27',lambda w:w('g08')-.12),('o28',lambda w:w('g09')-.24),*[('o%d'%(29+k),(lambda q: lambda w:w('g09',None,q,end=True))(q)) for k,q in enumerate((.30,1.75,2.95,4.25,5.65))],
('o34',lambda w:w('u12')-.50),('o35',lambda w:w('g10')-.16),('o36',lambda w:w('g10','Et')-.12),('o37',lambda w:w('x04')-.30),('o38',lambda w:w('g11')-.24),('o39',lambda w:w('u13')-.34),('o40',lambda w:w('g12')-2.55),('o41',lambda w:w('g12')-.36),
('o42',lambda w:w('z02')-2.10),('o43',lambda w:w('z02')-.12),('o44',lambda w:w('g13')-.40),('o45',lambda w:w('g13',None,.42,end=True)),('o46',lambda w:w('g14')-.34),('o47',lambda w:w('z03')-.36),('o48',lambda w:w('z03',None,.40,end=True))]
DECOUPES=dict(p1=D1,p2=D2,p3=D3,p4=D4)
FIGE=dict(n08=25,n23=35,n24=25,n26=39,n27=30,n28=27,n29=38,o08=30,o11=27,o12=42,o19=37,o23=34,o24=31,o29=44,o30=36,o31=39,o32=42,o33=34,o40=66,o42=59,o45=74)      # plans déjà calculés avant les voix : leur nombre d'images ne bouge plus, le plan suivant absorbe l'écart (une image au plus)
FPS=30
def partie(nom): return next((k for k,D in DECOUPES.items() if nom in dict(D)),'p2')
def decoupage(part='p1'):
    T=Temps(part); s=[(n,round(f(T.w)*FPS)/FPS) for n,f in DECOUPES[part]]; s.append(('fin',round(T.total*FPS)/FPS))
    if not os.environ.get('CHRONO'):
        for i,(n,t) in enumerate(s[:-1]):
            if n in FIGE and abs(round((s[i+1][1]-s[i][1])*FPS)-FIGE[n])<=1: s[i+1]=(s[i+1][0],s[i][1]+FIGE[n]/FPS)
    return T,[(s[i][0],s[i][1],s[i+1][1]) for i in range(len(s)-1)]
class Ctx:
    """un plan : durée, et temps des mots relatifs à son début"""
    def __init__(s,nom):
        s.T,P=decoupage(partie(nom)); s.nom=nom; q=[p for p in P if p[0]==nom][0]; s.a,s.b=q[1],q[2]; s.dur=s.b-s.a
    def w(s,l,mot=None,off=0.,n=0,end=False): return s.T.w(l,mot,off,n,end)-s.a
    def mots(s,*L): return [(w,a-s.a,b-s.a) for l in L for w,a,b in s.T.L[l]['words'] if b>s.a-.1 and a<s.b+.1]
if __name__=='__main__':
    for part in DECOUPES:
        T,P=decoupage(part); print(part,'total %.1f s, %d plans, moyenne %.2f s'%(T.total,len(P),T.total/len(P))); print('  '.join('%s %.2f(%.2f)%s'%(n,a,b-a,' <<<' if b-a<.7 else '') for n,a,b in P))
