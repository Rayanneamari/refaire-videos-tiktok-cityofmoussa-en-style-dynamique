# Retour de flamme

Une saga animée en 3D, verticale et racontée à toute vitesse. Dans ce monde, chacun naît avec une bougie au-dessus de la tête, et tant qu'elle brûle, il a un pouvoir. Celle de Plume n'a pas de mèche.

<p>
<img src="retour_de_flamme/images/2_plume.jpg" width="24%" alt="Plume et sa bougie sans mèche">
<img src="retour_de_flamme/images/3_retour_de_flamme.jpg" width="24%" alt="Plume lève sa bougie allumée au milieu d'une tornade de feu">
<img src="retour_de_flamme/images/combat_apercu_plume.jpg" width="24%" alt="Plume se bat avec sa plume en feu">
</p>

| Vidéo | Épisode | Durée | Plans |
|---|---|---|---|
| Partie 1 | 1. Retour de flamme | 1 min 11 | 37 |
| Partie 2 | 1. Retour de flamme | 1 min 08 | 41 |
| Partie 3 | 2. La ville à l'envers | 1 min 25 | 43 |
| Partie 4 | 2. La ville à l'envers | 1 min 41 | 48 |

Les personnages, les décors, les combats, la musique et les bruitages sont fabriqués par le code de ce dépôt (Blender et Python). Les voix sont des voix de synthèse ElevenLabs.

## Où est quoi

- `retour_de_flamme/` : les deux scripts, quelques images, et **`LISEZMOI_REPRISE.md`, à lire en premier pour continuer le projet**.
- `anime/eng/` : le moteur (personnages, visages, décors, feu, vent, lumière, finition de l'image, instruments, bruitages).
- `anime/shots/` : l'animation de chaque plan, le découpage (`montage.py`), le calcul (`run.py`, `fin.sh`), le son (`bande.py`, `bande3.py`, `bande4.py`), le montage (`assemble.py`) et les contrôles (`outils/`).
- `anime/audio/` : les prises de voix, la place de chaque mot, et le code qui assemble les pistes.
- `anime/kit/` : neuf fichiers d'un kit plus ancien dont le projet se sert.
- `anime/fonts/` : cinq polices sous licence libre SIL OFL, indiquée dans chaque fichier.
- `anime/tests/` : petites scènes pour voir un personnage ou un décor seul.

## Continuer le projet

```bash
./installer.sh        # raccourcis, Python 3.13 avec Blender 5.3.1 (environ 2 Go), pistes de voix
cd /home/user/anime/shots
/home/user/bvenv/bin/python run.py o38 essai 30     # quelques images d'un plan, en petit
```

Prévu pour Linux avec ffmpeg. Le calcul se fait sur le processeur : compter 8 à 13 heures par vidéo en qualité finale sur quatre cœurs.

## Ce qui n'est pas ici

- **Aucune clé.** La clé ElevenLabs se donne à part (variable `ELEVENLABS_API_KEY`, ou fichier `.env` que Git ignore). Avant chaque envoi : `python anime/shots/sauver.py cles`.
- Les vidéos finies : de 142 à 224 Mo chacune, GitHub s'arrête à 100 Mo par fichier.
- Les images calculées et les caches (45 Go) et les pistes son montées : le code les refait.
