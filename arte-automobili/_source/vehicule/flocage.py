"""Flocage simple de la camionnette Arte Automobili : lettrage découpé posé uniquement sur les deux vitres
latérales arrière (vitres de custode, côté gauche et côté droit). Rien à l'arrière. Aucun vert.

Une seule couleur de vinyle : Bianco (#EEEDE7), le blanc cassé de la marque, lisible sur vitre teintée
quelle que soit la couleur de la carrosserie. Textes repris de la carte de visite de l'entreprise.
Tout le texte est vectorisé (aucune police à installer chez le poseur).

Sorties dans 23_flocage-camionnette/ :
  fichiers-decoupe/vitre-laterale-arriere.svg et .pdf — à l'échelle 1:1, en millimètres, une seule couleur
  mise-en-situation.png                                — côté gauche et côté droit de la camionnette
  apercu-fichier.png                                   — le lettrage sur fond de vitre teintée

    python3 flocage.py
"""
import sys
from pathlib import Path

import cairosvg

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from glyphs import font, text_path  # noqa: E402
from kit import ROOT, logo_box, logo_g  # noqa: E402

SORTIE = ROOT / "23_flocage-camionnette"
BIANCO = "#EEEDE7"          # vinyle : blanc cassé de la marque
FOND_APERCU = "#1B1B1B"     # vitre teintée, pour les aperçus seulement (gris neutre, sans vert)
ARCH_LARGE = font("archivo", wght=600, wdth=125)   # capitales espacées, comme « AUTOMOBILI » du logo
ARCH_TEXTE = font("archivo", wght=500, wdth=100)   # notes de la mise en situation

SLOGAN = ["DETAILING AUTOMOBILE PREMIUM", "À DOMICILE"]   # carte de visite, sur deux lignes


def texte(f, chaine, cx, base, hauteur_cap, couleur=BIANCO, interlettre=0.0, aligne="centre"):
    """Texte vectorisé dont la hauteur des capitales vaut hauteur_cap (mm), centré sur cx."""
    cap = f["OS/2"].sCapHeight / f["head"].unitsPerEm
    taille = hauteur_cap / cap
    d, largeur = text_path(f, chaine, taille, tracking=interlettre)
    x = cx - largeur / 2 if aligne == "centre" else cx
    return f'<path transform="translate({x:.2f} {base:.2f})" fill="{couleur}" d="{d}"/>', largeur


def largeur_texte(f, chaine, hauteur_cap, interlettre=0.0):
    cap = f["OS/2"].sCapHeight / f["head"].unitsPerEm
    return text_path(f, chaine, hauteur_cap / cap, tracking=interlettre)[1]


def svg_mm(w, h, corps, fond=None):
    f = f'<rect width="{w}" height="{h}" fill="{fond}"/>' if fond else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}mm" height="{h}mm">'
            f'{f}{corps}</svg>')


# ── La composition, en millimètres ───────────────────────────────────
M = 12  # marge autour du lettrage, en mm


def cap_pour(f, chaine, largeur, cap_max, interlettre=0.0):
    """Hauteur de capitales la plus grande possible, sans dépasser la largeur voulue."""
    return min(cap_max, cap_max * largeur / largeur_texte(f, chaine, cap_max, interlettre))


def cote():
    """Vitre de custode (côtés gauche et droit) : logo, puis le slogan sur deux lignes."""
    lw, sl = 520, 640                      # largeur du logo, largeur maxi du slogan
    _, _, vw, vh = logo_box("logo-principal")
    lh = lw * vh / vw
    inter = 0.22
    cap = cap_pour(ARCH_LARGE, SLOGAN[0], sl, 22, inter)
    W = max(lw, largeur_texte(ARCH_LARGE, SLOGAN[0], cap, inter)) + 2 * M
    c = logo_g("logo-principal", W / 2, M, width=lw, fill=BIANCO, anchor="tc")
    y = M + lh + 62
    for ligne in SLOGAN:
        c += texte(ARCH_LARGE, ligne, W / 2, y, cap, interlettre=inter)[0]
        y += cap * 2.1
    H = y - cap * 2.1 + M
    return W, H, c


# ── Mise en situation : camionnette générique, vue de côté ─────────────────
def camionnette_cote(x, y, L, carrosserie, vitre="#141414", deco=""):
    """Camionnette compacte (type fourgon court vitré, ~4,9 m) vue de côté, avant à gauche.
    (x, y) = point au sol à l'avant ; la vitre de custode reçoit `deco` (déjà mis à l'échelle)."""
    H = L * 0.40
    wr = L * 0.066
    bas = y - wr * 0.55
    toit = y - H
    capot = x + L * 0.10
    pare_brise = x + L * 0.215
    corps = (f"M{x + L * 0.01:.1f} {bas:.1f} L{x:.1f} {y - H * 0.42:.1f} "
             f"Q{x:.1f} {y - H * 0.50:.1f} {x + L * 0.035:.1f} {y - H * 0.53:.1f} "
             f"L{capot:.1f} {y - H * 0.60:.1f} L{pare_brise:.1f} {toit + H * 0.07:.1f} "
             f"Q{pare_brise + L * 0.012:.1f} {toit:.1f} {pare_brise + L * 0.05:.1f} {toit:.1f} "
             f"L{x + L * 0.975:.1f} {toit:.1f} Q{x + L:.1f} {toit:.1f} {x + L:.1f} {toit + H * 0.06:.1f} "
             f"L{x + L:.1f} {bas:.1f} Z")
    o = [f'<path d="{corps}" fill="{carrosserie}"/>']
    # pare-brise (profil) et vitre de porte avant
    o.append(f'<path d="M{capot + L * 0.012:.1f} {y - H * 0.61:.1f} L{pare_brise + L * 0.004:.1f} {toit + H * 0.085:.1f} '
             f'L{x + L * 0.245:.1f} {toit + H * 0.085:.1f} L{x + L * 0.245:.1f} {y - H * 0.60:.1f} Z" fill="{vitre}"/>')
    o.append(f'<rect x="{x + L * 0.255:.1f}" y="{toit + H * 0.085:.1f}" width="{L * 0.085:.1f}" height="{H * 0.315:.1f}" rx="{L * 0.006:.1f}" fill="{vitre}"/>')
    # porte coulissante vitrée et vitre de custode (celle qui reçoit le flocage)
    o.append(f'<rect x="{x + L * 0.365:.1f}" y="{toit + H * 0.085:.1f}" width="{L * 0.215:.1f}" height="{H * 0.315:.1f}" rx="{L * 0.008:.1f}" fill="{vitre}"/>')
    cx0, cw = x + L * 0.605, L * 0.335
    o.append(f'<rect x="{cx0:.1f}" y="{toit + H * 0.085:.1f}" width="{cw:.1f}" height="{H * 0.315:.1f}" rx="{L * 0.008:.1f}" fill="{vitre}"/>')
    # lignes d'ouvrants, rail, bas de caisse
    for xx in (0.35, 0.595, 0.95):
        o.append(f'<rect x="{x + L * xx:.1f}" y="{toit + H * 0.03:.1f}" width="1.3" height="{bas - toit - H * 0.03:.1f}" fill="#000" opacity=".35"/>')
    o.append(f'<rect x="{x + L * 0.01:.1f}" y="{bas - H * 0.12:.1f}" width="{L * 0.99:.1f}" height="{H * 0.12:.1f}" fill="#000" opacity=".22"/>')
    for cxr in (x + L * 0.175, x + L * 0.80):
        o.append(f'<circle cx="{cxr:.1f}" cy="{y - wr:.1f}" r="{wr * 1.2:.1f}" fill="#0c0c0c"/>')
        o.append(f'<circle cx="{cxr:.1f}" cy="{y - wr:.1f}" r="{wr:.1f}" fill="#080808"/>')
        o.append(f'<circle cx="{cxr:.1f}" cy="{y - wr:.1f}" r="{wr * 0.58:.1f}" fill="#8a8a8a"/>')
        o.append(f'<circle cx="{cxr:.1f}" cy="{y - wr:.1f}" r="{wr * 0.2:.1f}" fill="#2a2a2a"/>')
    o.append(f'<rect x="{x + L * 0.004:.1f}" y="{y - H * 0.49:.1f}" width="{L * 0.04:.1f}" height="{H * 0.05:.1f}" fill="#dcdcdc" opacity=".9"/>')
    o.append(f'<rect x="{x + L * 0.245:.1f}" y="{y - H * 0.62:.1f}" width="{L * 0.02:.1f}" height="{H * 0.09:.1f}" fill="#060606"/>')
    o.append(f'<rect x="{x + L * 0.985:.1f}" y="{y - H * 0.55:.1f}" width="{L * 0.012:.1f}" height="{H * 0.14:.1f}" fill="#6b6b6b"/>')
    zone = (cx0, toit + H * 0.085, cw, H * 0.315)
    return "".join(o), zone


def poser(compo, zone, marge=0.06):
    """Place une composition (W, H, corps en mm) au centre d'une zone vitrée (x, y, w, h en px)."""
    W, H, corps = compo
    zx, zy, zw, zh = zone
    s = min(zw * (1 - 2 * marge) / W, zh * (1 - 2 * marge) / H)
    tx, ty = zx + (zw - W * s) / 2, zy + (zh - H * s) / 2
    return f'<g transform="translate({tx:.2f} {ty:.2f}) scale({s:.5f})">{corps}</g>'


def etiquette(x, y, chaine, cap=13, couleur="#1B1B1B", f=ARCH_LARGE, inter=0.22):
    return texte(f, chaine, x, y, cap, couleur=couleur, interlettre=inter, aligne="gauche")[0]


def mise_en_situation(cote_c):
    """Côté gauche (carrosserie sombre) et côté droit (carrosserie claire) : le même lettrage, non inversé."""
    Wt, Ht, L, sol = 2400, 1000, 1050, 760
    o = [f'<rect width="{Wt}" height="{Ht}" fill="#EEEDE7"/>']
    o.append(etiquette(120, 130, "FLOCAGE CAMIONNETTE — VITRES LATÉRALES ARRIÈRE", 22))
    o.append(etiquette(120, 178, "Lettrage vinyle découpé blanc cassé (Bianco), posé seulement sur les deux vitres latérales arrière. Aucun aplat, aucun vert.", 15, "#4a4a4a", ARCH_TEXTE, 0))
    # côté gauche : avant à gauche
    x1 = 110
    corps, zone = camionnette_cote(x1, sol, L, "#2B2B2B")
    o.append(corps + poser(cote_c, zone, 0.07))
    o.append(etiquette(x1, sol + 80, "CÔTÉ GAUCHE", 14))
    # côté droit : même dessin retourné (avant à droite), lettrage remis à l'endroit
    x2 = 1240
    corps2, zone2 = camionnette_cote(x2, sol, L, "#E3E3E1")
    miroir = f'<g transform="translate({2 * x2 + L:.1f} 0) scale(-1 1)">{corps2}</g>'
    zx, zy, zw, zh = zone2
    zone_miroir = (2 * x2 + L - (zx + zw), zy, zw, zh)
    o.append(miroir + poser(cote_c, zone_miroir, 0.07))
    o.append(etiquette(x2, sol + 80, "CÔTÉ DROIT", 14))
    o.append(f'<rect x="60" y="{sol:.0f}" width="{Wt - 120}" height="1.5" fill="#1B1B1B" opacity=".5"/>')
    o.append(etiquette(x2, sol + 122, "Sur la vitre teintée, le lettrage reste lisible quelle que soit la couleur de la carrosserie.", 14, "#4a4a4a", ARCH_TEXTE, 0))
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {Wt} {Ht}" width="{Wt}" height="{Ht}">{"".join(o)}</svg>'


def main():
    dossier = SORTIE / "fichiers-decoupe"
    dossier.mkdir(parents=True, exist_ok=True)
    W, H, corps = compo = cote()
    svg = svg_mm(W, H, corps)
    (dossier / "vitre-laterale-arriere.svg").write_text(svg)
    cairosvg.svg2pdf(bytestring=svg.encode(), write_to=str(dossier / "vitre-laterale-arriere.pdf"))
    print(f"vitre latérale arrière : {W:.0f} × {H:.0f} mm")
    cairosvg.svg2png(bytestring=svg_mm(W, H, corps, FOND_APERCU).encode(), write_to=str(SORTIE / "apercu-fichier.png"), output_width=1600)
    situation = mise_en_situation(compo)
    (SORTIE / "mise-en-situation.svg").write_text(situation)
    cairosvg.svg2png(bytestring=situation.encode(), write_to=str(SORTIE / "mise-en-situation.png"), output_width=2400)


if __name__ == "__main__":
    main()
