"""Story Instagram « Prenez votre rendez-vous dès aujourd’hui », 1080 × 1920 px.

La photo de l'équipe (veste ARTE AUTOMOBILI devant la camionnette) occupe toute la story, sans filtre, comme le veut
le guide de marque. Un seul texte : le titre « Prenez votre rendez-vous dès aujourd’hui. » en Archivo, posé en haut sur un dégradé
Nero. Le logo de la veste reste dégagé au milieu. Aucun vert.
Le titre reste hors de la zone couverte par l'interface d'Instagram (250 px en haut).
Sortie : 24_story-reservation/story-prenez-votre-rendez-vous.png

    python3 reservation.py
"""
import json
import subprocess
from pathlib import Path

BASE = Path(__file__).resolve().parents[2]  # dossier arte-automobili
SORTIE = BASE / "24_story-reservation"
PHOTO = "../_source/reseaux/photos/veste-camionnette.jpg"  # relatif au HTML écrit dans SORTIE
SW, SH, HAUT = 1080, 1920, 250


PAGE = f"""<!doctype html><html lang="fr"><head><meta charset="utf-8"><style>
@font-face{{font-family:'Archivo';src:url('../03_typographie/polices/Archivo%5Bwdth,wght%5D.ttf') format('truetype');font-weight:100 900;font-stretch:62% 125%}}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:{SW}px;height:{SH}px;background:#0D0F0E;color:#EEEDE7;overflow:hidden}}
.photo{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 50%}}
.voile-haut{{position:absolute;left:0;right:0;top:0;height:760px;
  background:linear-gradient(180deg,rgba(13,15,14,.92) 0%,rgba(13,15,14,.82) 34%,rgba(13,15,14,.45) 62%,rgba(13,15,14,0) 100%)}}
header{{position:absolute;top:{HAUT + 34}px;left:96px;right:96px}}
h1{{font:500 96px/1.02 Archivo,sans-serif;font-stretch:112%;letter-spacing:-.015em}}
h1 i{{font-style:normal}}
</style></head><body>
<img class="photo" src="{PHOTO}" alt="">
<div class="voile-haut"></div>
<header>
  <h1>Prenez votre<br>rendez-vous<br>dès aujourd’hui<i>.</i></h1>
</header>
</body></html>"""

if __name__ == "__main__":
    SORTIE.mkdir(exist_ok=True)
    html = SORTIE / "_story-reservation.html"
    html.write_text(PAGE)
    jf = SORTIE / "_jobs.json"
    jf.write_text(json.dumps([{"in": str(html), "out": str(SORTIE / "story-prenez-votre-rendez-vous.png"), "w": SW, "h": SH}]))
    try:
        subprocess.run(["node", str(BASE / "_source" / "render.mjs"), str(jf)], check=True, stdout=subprocess.DEVNULL)
    finally:
        for f in (html, jf):
            f.unlink()
    print("story :", SORTIE.relative_to(BASE) / "story-prenez-votre-rendez-vous.png")
