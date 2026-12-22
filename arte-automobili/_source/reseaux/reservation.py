"""Story Instagram « Réservez votre nettoyage », 1080 × 1920 px.

La photo de l'équipe (veste ARTE AUTOMOBILI devant la camionnette) occupe toute la story, sans filtre, comme le veut
le guide de marque. Deux dégradés Nero la fondent dans le noir de la marque : en haut pour le titre, en bas pour
les coordonnées. Le logo brodé sur la veste reste dégagé au milieu.
Textes en Archivo, coordonnées en DM Mono, comme la série partenaires. Aucun vert.
Horaires, téléphone et site viennent de _source/documents/donnees.json. Le contenu reste hors des zones couvertes
par l'interface d'Instagram (250 px en haut, 340 px en bas).
Sortie : 24_story-reservation/story-reservez-votre-nettoyage.png

    python3 reservation.py
"""
import json
import re
import subprocess
from pathlib import Path

BASE = Path(__file__).resolve().parents[2]  # dossier arte-automobili
SORTIE = BASE / "24_story-reservation"
PHOTO = "../_source/reseaux/photos/veste-camionnette.jpg"  # relatif au HTML écrit dans SORTIE
X = json.loads((BASE / "_source" / "documents" / "donnees.json").read_text())["entreprise"]
SW, SH, HAUT, BAS = 1080, 1920, 250, 340


def accroche():
    """« Nous venons chez vous, tous les jours, de 9 h à 18 h, sur rendez-vous. », d'après les horaires de donnees.json.
    La plage horaire ne se coupe jamais en fin de ligne."""
    h = X["horaires"].replace("uniquement sur", "sur")
    h = re.sub(r"(de \d+ h à \d+ h)", lambda m: f'<span class="insecable">{m.group(1)}</span>', h)
    return "Nous venons chez vous, " + h[0].lower() + h[1:]


PAGE = f"""<!doctype html><html lang="fr"><head><meta charset="utf-8"><style>
@font-face{{font-family:'Archivo';src:url('../03_typographie/polices/Archivo%5Bwdth,wght%5D.ttf') format('truetype');font-weight:100 900;font-stretch:62% 125%}}
@font-face{{font-family:'DM Mono';src:url('../03_typographie/polices/DMMono-Light.ttf') format('truetype');font-weight:300}}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:{SW}px;height:{SH}px;background:#0D0F0E;color:#EEEDE7;overflow:hidden}}
.photo{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 50%}}
.voile-haut{{position:absolute;left:0;right:0;top:0;height:760px;
  background:linear-gradient(180deg,rgba(13,15,14,.92) 0%,rgba(13,15,14,.82) 34%,rgba(13,15,14,.45) 62%,rgba(13,15,14,0) 100%)}}
.voile-bas{{position:absolute;left:0;right:0;bottom:0;height:720px;
  background:linear-gradient(0deg,#0D0F0E 0%,#0D0F0E 34%,rgba(13,15,14,.7) 62%,rgba(13,15,14,0) 100%)}}
header{{position:absolute;top:{HAUT + 34}px;left:96px;right:96px}}
.eyebrow{{font:600 19px/1 Archivo,sans-serif;font-stretch:125%;letter-spacing:.24em;text-transform:uppercase;color:#EEEDE7;opacity:.8;margin-bottom:34px}}
h1{{font:500 96px/1.02 Archivo,sans-serif;font-stretch:112%;letter-spacing:-.015em}}
h1 i{{font-style:normal}}
footer{{position:absolute;bottom:{BAS + 6}px;left:96px;right:96px}}
.texte{{font:400 40px/1.36 Archivo,sans-serif}}
.insecable{{white-space:nowrap}}
.contact{{margin-top:40px;padding-top:30px;border-top:1.5px solid #EEEDE7;display:flex;justify-content:space-between;
  font:300 34px/1 'DM Mono',monospace;letter-spacing:.02em}}
</style></head><body>
<img class="photo" src="{PHOTO}" alt="">
<div class="voile-haut"></div><div class="voile-bas"></div>
<header>
  <p class="eyebrow">Detailing automobile à domicile</p>
  <h1>Réservez votre<br>nettoyage<i>.</i></h1>
</header>
<footer>
  <p class="texte">{accroche()}</p>
  <div class="contact"><span>{X['site']}</span><span>{X['telephone']}</span></div>
</footer>
</body></html>"""

if __name__ == "__main__":
    SORTIE.mkdir(exist_ok=True)
    html = SORTIE / "_story-reservation.html"
    html.write_text(PAGE)
    jf = SORTIE / "_jobs.json"
    jf.write_text(json.dumps([{"in": str(html), "out": str(SORTIE / "story-reservez-votre-nettoyage.png"), "w": SW, "h": SH}]))
    try:
        subprocess.run(["node", str(BASE / "_source" / "render.mjs"), str(jf)], check=True, stdout=subprocess.DEVNULL)
    finally:
        for f in (html, jf):
            f.unlink()
    print("story :", SORTIE.relative_to(BASE) / "story-reservez-votre-nettoyage.png")
