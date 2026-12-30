"""sauver.py cles   : à lancer avant chaque envoi ; s'arrête si une clé, un fichier .env ou un fichier trop lourd partirait dans le dépôt (public)
   sauver.py        : le même contrôle, puis une archive ZIP de tout le projet dans retour_de_flamme/"""
import os,re,sys,zipfile,subprocess
R=os.path.realpath('/home/user/anime/..')+'/'; Z=R+'retour_de_flamme/sauvegarde_retour_de_flamme.zip'
L=[f for f in subprocess.run(['git','-C',R,'ls-files','-co','--exclude-standard','-z'],capture_output=True,text=True,check=True).stdout.split('\0') if f and os.path.isfile(R+f)]
CLE=re.compile(rb'sk[_-][0-9a-zA-Z_-]{20,}|gh[pousr]_[0-9A-Za-z]{30,}|github_pat_[0-9A-Za-z_]{30,}|AIza[0-9A-Za-z_-]{30,}|AKIA[0-9A-Z]{16}|xox[abprs]-[0-9A-Za-z-]{10,}|-----BEGIN [A-Z ]*PRIVATE KEY|[Bb]earer\s+[0-9A-Za-z._-]{20,}|xi-api-key["\']?\s*[:=,]\s*["\'][0-9a-zA-Z]{16,}|(?:API_KEY|TOKEN|SECRET|PASSWORD|MOT_DE_PASSE)["\']?\s*[:=]\s*["\']?[0-9a-zA-Z_-]{16,}')
BIN=('.mp3','.ttf','.otf','.jpg','.png'); sus=[f for f in L if not f.endswith(BIN) and CLE.search(open(R+f,'rb').read())]; env=[f for f in L if os.path.basename(f).startswith('.env') or f.endswith('.env')]; gros=[f for f in L if os.path.getsize(R+f)>50e6]
if sus or env or gros: sys.exit('REFUSÉ. Clé possible : %s ; fichier .env : %s ; plus de 50 Mo : %s'%(sus or 'non',env or 'non',gros or 'non'))
print(len(L),'fichiers, %.1f Mo, aucune clé'%(sum(os.path.getsize(R+f) for f in L)/1e6))
if 'cles' not in sys.argv:
    with zipfile.ZipFile(Z+'.tmp','w',zipfile.ZIP_DEFLATED,compresslevel=9) as z: [z.write(R+f,'retour_de_flamme/'+f) for f in L]
    os.replace(Z+'.tmp',Z); print('archive : %s, %.1f Mo'%(Z,os.path.getsize(Z)/1e6))
