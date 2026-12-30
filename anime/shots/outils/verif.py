"""verif.py VIDEO : contrôle d'une vidéo finie (format, durée, volume, passages noirs ou figés)"""
import sys,subprocess,json,re,os
f=sys.argv[1]; q=lambda *a: subprocess.run(a,capture_output=True,text=True)
j=json.loads(q('ffprobe','-v','error','-print_format','json','-show_streams','-show_format',f).stdout); F=j['format']
for s in j['streams']:
    if s['codec_type']=='video': print('image : %s %dx%d %s i/s, %s, %s, %s, %.2f s, %s images, %.1f Mb/s'%(s['codec_name'],s['width'],s['height'],s['r_frame_rate'],s['pix_fmt'],s.get('color_space'),s.get('profile'),float(s['duration']),s.get('nb_frames'),int(s['bit_rate'])/1e6))
    else: print('son : %s %s Hz, %s voies, %.2f s, %d kb/s'%(s['codec_name'],s['sample_rate'],s['channels'],float(s['duration']),int(s['bit_rate'])//1000))
print('fichier : %.1f Mo (%.1f Mio), %.2f s'%(os.path.getsize(f)/1e6,os.path.getsize(f)/2**20,float(F['duration'])))
e=q('ffmpeg','-hide_banner','-nostats','-i',f,'-map','0:a','-af','ebur128=peak=true','-f','null','-').stderr; e=e[e.rfind('Summary'):]
print('volume : %s LUFS, écart %s LU, crête %s dBFS'%tuple(re.search(m,e).group(1) for m in (r'I:\s+(-?[\d.]+) LUFS',r'LRA:\s+([\d.]+) LU',r'Peak:\s+(-?[\d.]+) dBFS')))
e=q('ffmpeg','-hide_banner','-nostats','-i',f,'-map','0:v','-vf','scale=270:-2,blackdetect=d=0.05:pix_th=0.06,freezedetect=n=-58dB:d=0.25','-f','null','-').stderr
for l in e.splitlines():
    m=re.search(r'black_start:([\d.]+) black_end:([\d.]+)',l)
    if m: print('noir : %s à %s s'%m.groups())
    m=re.search(r'freeze_(start|end): ([\d.]+)',l)
    if m: print('figé %s : %s s'%({'start':'début','end':'fin'}[m.group(1)],m.group(2)))
print('erreurs de lecture :',q('ffmpeg','-v','error','-i',f,'-f','null','-').stderr.strip()[:400] or 'aucune')
