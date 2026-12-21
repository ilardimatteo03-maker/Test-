"""Carte de visite Arte Automobili, 85 × 55 mm, version noire : la carte de la société (sans nom de personne).

Même mise en page que la proposition blanche (carte.py), sur fond noir de la marque (Nero) avec le texte
en blanc cassé (Bianco). Aucun vert. Tout le texte est en Archivo, la police des stories (série partenaires).
  Recto : le logo principal, centré.
  Verso : « Detailing automobile à domicile » (le slogan de la marque, sans « premium »), le monogramme,
          un filet, puis le téléphone et l'e-mail à gauche, le site et le compte Instagram à droite. Pas d'adresse.
Coordonnées lues dans _source/documents/donnees.json. PDF recto-verso avec 3 mm de fonds perdus,
texte vectorisé (aucune police à installer chez l'imprimeur), aperçus PNG au format fini.

    python3 carte_noire.py
"""
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from carte import BL, CH, CW, D, M, POLICES, PT, ROOT, logo_g, trace  # noqa: E402
from glyphs import font  # noqa: E402

SORTIE = ROOT / "19_carte-de-visite" / "proposition-noire"
NERO, BIANCO = "#0D0F0E", "#EEEDE7"
TRAIT = "#3A3C39"   # filet gris anthracite, en aplat (pas de transparence à l'impression)
# Archivo, réglée comme dans les stories : titres en 500 légèrement élargie, texte courant en 400
POLICES["titre"] = font("archivo", wght=500, wdth=112)
POLICES["texte"] = font("archivo", wght=400, wdth=100)
COMPTE = "@arteautomobili"
T_COORD = 7         # pt : le texte clair sur noir « s'affine » à l'impression, on le garde confortable


def svg(corps, fond_perdu=True):
    b = BL if fond_perdu else 0
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{-b} {-b} {CW + 2 * b} {CH + 2 * b}" '
            f'width="{CW + 2 * b}mm" height="{CH + 2 * b}mm"><rect x="{-BL}" y="{-BL}" width="{CW + 2 * BL}" '
            f'height="{CH + 2 * BL}" fill="{NERO}"/>{corps}</svg>')


def recto():
    return logo_g("logo-principal", CW / 2, CH / 2, width=40, fill=BIANCO, anchor="cc")


def verso():
    x = D["entreprise"]
    c = logo_g("monogramme", CW - M, M + 0.5, height=8, fill=BIANCO, anchor="tr")
    c += trace("Detailing automobile", M, 13.4, 10.5, "titre", BIANCO, interlettre=-0.015)
    c += trace("à domicile", M, 18.3, 10.5, "titre", BIANCO, interlettre=-0.015)
    ligne = CH * 0.618  # même proportion que la carte d'origine et la proposition blanche
    c += f'<rect x="{M}" y="{ligne - 0.1:.2f}" width="{CW - 2 * M}" height="0.2" fill="{TRAIT}"/>'
    pas, y0 = T_COORD * PT * 1.62, ligne + 8.4  # deux lignes, centrées sous le filet
    for i, s in enumerate([x["telephone"], x["email"]]):
        c += trace(s, M, y0 + i * pas, T_COORD, "texte", BIANCO)
    for i, s in enumerate([x["site"], COMPTE]):
        c += trace(s, CW - M, y0 + i * pas, T_COORD, "texte", BIANCO, fin=True)
    return c


def main():
    SORTIE.mkdir(exist_ok=True)
    faces = {"recto": recto(), "verso": verso()}
    pages = [svg(c) for c in faces.values()]
    for face, s in zip(faces, pages):
        (SORTIE / f"carte-noire-{face}.svg").write_text(s)
    w, h = CW + 2 * BL, CH + 2 * BL
    temp = []
    html = SORTIE / "_pdf.html"
    html.write_text(f"<!doctype html><meta charset=utf-8><style>@page{{size:{w}mm {h}mm;margin:0}}html,body{{margin:0;background:{NERO}}}"
                    f"section{{width:{w}mm;height:{h}mm;overflow:hidden;break-after:page}}svg{{display:block}}</style>"
                    + "".join(f"<section>{s}</section>" for s in pages))
    temp.append(html)
    jobs = [{"in": str(html), "out": str(SORTIE / "carte-de-visite-noire-85x55-fonds-perdus-3mm.pdf"),
             "w": 800, "h": 600, "pdf": {"width": f"{w}mm", "height": f"{h}mm"}}]
    for face, corps in faces.items():  # aperçus au format fini, sans fonds perdus
        s = svg(corps, fond_perdu=False).replace(f'width="{CW}mm" height="{CH}mm"', 'width="1700" height="1100"')
        html = SORTIE / f"_png-{face}.html"
        html.write_text(f"<!doctype html><meta charset=utf-8><style>html,body{{margin:0}}svg{{display:block}}</style>{s}")
        temp.append(html)
        jobs.append({"in": str(html), "out": str(SORTIE / f"apercu-carte-noire-{face}.png"), "w": 1700, "h": 1100})
    jf = SORTIE / "_jobs.json"
    jf.write_text(json.dumps(jobs))
    try:
        subprocess.run(["node", str(ROOT / "_source" / "render.mjs"), str(jf)], check=True, stdout=subprocess.DEVNULL)
    finally:
        for f in temp + [jf]:
            f.unlink()
    print("carte noire :", SORTIE.relative_to(ROOT))


if __name__ == "__main__":
    main()
