#!/bin/bash
# installer.sh : prépare une machine neuve pour continuer le projet. Peut être relancé sans risque : ce qui est déjà fait est sauté.
#   ./installer.sh          tout : raccourcis, Python avec Blender (environ 2 Go), pistes de voix
#   ./installer.sh liens    seulement les raccourcis et les dossiers de travail
# Le code cherche ses fichiers dans /home/user/anime et /home/user/retour_de_flamme : ce sont des raccourcis vers ce dépôt.
set -e
ICI="$(cd "$(dirname "$(readlink -f "$0")")" && pwd)"; PY=/home/user/bvenv/bin/python; mkdir -p /home/user
for d in anime retour_de_flamme; do
  if [ -L "/home/user/$d" ] || [ ! -e "/home/user/$d" ]; then ln -sfn "$ICI/$d" "/home/user/$d"
  else echo "ARRÊT : /home/user/$d existe déjà et n'est pas un raccourci. Le renommer, puis relancer."; exit 1; fi
done
mkdir -p "$ICI"/anime/{out/final,out/ctl,out/visages,cache,brouillon,tests,kit/cache}
echo "raccourcis : ok"; [ "$1" = liens ] && exit 0
command -v ffmpeg >/dev/null || { echo "ARRÊT : il manque ffmpeg (apt-get install ffmpeg)."; exit 1; }
if ! "$PY" -c "import bpy,cv2,numba,cairo,OpenEXR,soundfile" 2>/dev/null; then
  if command -v python3.13 >/dev/null; then python3.13 -m venv /home/user/bvenv; "$PY" -m pip install -q --disable-pip-version-check -r "$ICI/requirements.txt"
  else command -v uv >/dev/null || { echo "ARRÊT : il faut Python 3.13 (ou uv, qui sait l'installer)."; exit 1; }; uv venv -q --python 3.13 /home/user/bvenv; uv pip install -q --python "$PY" -r "$ICI/requirements.txt"; fi
fi
"$PY" -c "import bpy; print('Blender', bpy.app.version_string, ': ok')"
cd "$ICI/anime/audio"; "$PY" voix_reelle.py construire | grep total; "$PY" voix_ep2.py construire | grep total
echo "Prêt. Essai : cd /home/user/anime/shots && $PY run.py o38 essai 30   (images dans /home/user/anime/out/o38_essai)"
