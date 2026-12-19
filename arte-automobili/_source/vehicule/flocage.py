"""Flocage simple de la camionnette Arte Automobili, un Renault Kangoo de 2011 : lettrage découpé posé
uniquement sur les deux vitres latérales arrière (côté gauche et côté droit). Rien à l'arrière. Aucun vert.

Une seule couleur de vinyle : Bianco (#EEEDE7), le blanc cassé de la marque, lisible sur vitre teintée
quelle que soit la couleur de la carrosserie. Logo, slogan de la carte de visite (sans « premium »),
pictogrammes Instagram et Facebook avec le nom du compte.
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

SLOGAN = ["DETAILING AUTOMOBILE", "À DOMICILE"]   # slogan de la carte de visite, sans « premium »
COMPTE = "arteautomobili"                          # nom des comptes Instagram et Facebook
ARCH_GRAS = font("archivo", wght=800, wdth=100)     # le « f » évidé du pictogramme Facebook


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


def cercle(cx, cy, r):
    return f"M{cx - r:.3f} {cy:.3f}a{r:.3f} {r:.3f} 0 1 0 {2 * r:.3f} 0a{r:.3f} {r:.3f} 0 1 0 {-2 * r:.3f} 0Z"


def rect_arrondi(x, y, w, h, r):
    return (f"M{x + r:.3f} {y:.3f}H{x + w - r:.3f}A{r:.3f} {r:.3f} 0 0 1 {x + w:.3f} {y + r:.3f}V{y + h - r:.3f}"
            f"A{r:.3f} {r:.3f} 0 0 1 {x + w - r:.3f} {y + h:.3f}H{x + r:.3f}A{r:.3f} {r:.3f} 0 0 1 {x:.3f} {y + h - r:.3f}"
            f"V{y + r:.3f}A{r:.3f} {r:.3f} 0 0 1 {x + r:.3f} {y:.3f}Z")


def picto_instagram(x, y, S):
    """Pictogramme Instagram en aplats découpables (cadre arrondi, objectif, viseur), carré de S mm."""
    u, t = S / 16, S / 16 * 1.7     # unité de la grille, épaisseur des traits
    cadre = rect_arrondi(x, y, S, S, 4.5 * u) + rect_arrondi(x + t, y + t, S - 2 * t, S - 2 * t, 4.5 * u - t)
    objectif = cercle(x + 8 * u, y + 8 * u, 3.6 * u + t / 2) + cercle(x + 8 * u, y + 8 * u, 3.6 * u - t / 2)
    return (f'<path fill-rule="evenodd" fill="{BIANCO}" d="{cadre}"/><path fill-rule="evenodd" fill="{BIANCO}" d="{objectif}"/>'
            f'<path fill="{BIANCO}" d="{cercle(x + 12.1 * u, y + 3.9 * u, 1.05 * u)}"/>')  # viseur : 1,5 mm d'écart pour la découpe


def picto_facebook(x, y, S):
    """Pictogramme Facebook en aplat découpable : disque plein, « f » évidé, carré de S mm."""
    from fontTools.pens.boundsPen import BoundsPen
    r = S / 2
    taille = S * 0.82
    _, lf = text_path(ARCH_GRAS, "f", taille)
    fx = x + r - lf / 2 + S * 0.05
    # le pied du « f » doit rester dans le disque : on cale sa base sur le cercle, à l'aplomb du fût
    gs = ARCH_GRAS.getGlyphSet(); bp = BoundsPen(gs); gs[ARCH_GRAS.getBestCmap()[ord("f")]].draw(bp)
    upm = ARCH_GRAS["head"].unitsPerEm
    xmin, _, xmax, _ = (v * taille / upm for v in bp.bounds)
    fut = fx + (xmin + xmax) / 2 - (x + r)              # écart horizontal du fût au centre
    fy = y + r + (r * r - fut * fut) ** 0.5 - S * 0.07   # base du « f », juste à l'intérieur du cercle
    return f'<path fill-rule="evenodd" fill="{BIANCO}" d="{cercle(x + r, y + r, r)} {text_path(ARCH_GRAS, "f", taille, fx, fy)[0]}"/>'


def cote():
    """Vitre latérale arrière du Kangoo (côtés gauche et droit) : logo, slogan sur deux lignes, réseaux."""
    lw, sl = 340, 420                      # largeur du logo, largeur maxi du slogan
    _, _, vw, vh = logo_box("logo-principal")
    lh = lw * vh / vw
    inter = 0.22
    cap = cap_pour(ARCH_LARGE, SLOGAN[0], sl, 16, inter)
    ws = largeur_texte(ARCH_LARGE, SLOGAN[0], cap, inter)
    # ligne des réseaux : deux pictogrammes, puis le nom du compte
    S, cap_compte = 21, 15
    wc = largeur_texte(ARCH_TEXTE, COMPTE, cap_compte)
    wr = S + 9 + S + 16 + wc
    W = max(lw, ws, wr) + 2 * M
    c = logo_g("logo-principal", W / 2, M, width=lw, fill=BIANCO, anchor="tc")
    y = M + lh + 46
    for ligne in SLOGAN:
        c += texte(ARCH_LARGE, ligne, W / 2, y, cap, interlettre=inter)[0]
        y += cap * 2.1
    y += 4
    c += f'<rect x="{W / 2 - 30:.2f}" y="{y - cap * 2.1 + 14:.2f}" width="60" height="1.6" fill="{BIANCO}"/>'
    haut = y - cap * 2.1 + 34
    x = W / 2 - wr / 2
    c += picto_instagram(x, haut, S) + picto_facebook(x + S + 9, haut, S)
    c += texte(ARCH_TEXTE, COMPTE, x + 2 * S + 25, haut + S / 2 + cap_compte / 2, cap_compte, aligne="gauche")[0]
    H = haut + S + M
    return W, H, c


# ── Mise en situation : Renault Kangoo (2011), vue de côté, à l'échelle ────
KANGOO_L = 4213  # longueur hors tout en mm


def kangoo(x, y, L, carrosserie, vitre="#141414"):
    """Renault Kangoo II (2011) vu de côté, avant à gauche. (x, y) = point au sol à l'avant, L = longueur en px.
    Renvoie le dessin et le rectangle utile de la vitre latérale arrière (x, y, w, h en px)."""
    H = L * 0.432
    wr = L * 0.076
    bas = y - H * 0.20
    X = lambda f: x + L * f  # noqa: E731
    Y = lambda f: y - H * f  # noqa: E731
    corps = (f"M{X(.006):.1f} {bas:.1f} L{X(0):.1f} {Y(.40):.1f} Q{X(.002):.1f} {Y(.49):.1f} {X(.04):.1f} {Y(.52):.1f} "
             f"L{X(.20):.1f} {Y(.585):.1f} L{X(.34):.1f} {Y(.95):.1f} Q{X(.355):.1f} {Y(1):.1f} {X(.40):.1f} {Y(1):.1f} "
             f"L{X(.955):.1f} {Y(1):.1f} Q{X(.995):.1f} {Y(1):.1f} {X(.997):.1f} {Y(.94):.1f} L{X(1):.1f} {Y(.30):.1f} "
             f"L{X(.995):.1f} {bas:.1f} Z")
    o = [f'<path d="{corps}" fill="{carrosserie}"/>']
    ceinture, haut = Y(.62), Y(.885)
    # pare-brise (profil), vitre de porte avant, vitre de porte coulissante
    o.append(f'<path d="M{X(.215):.1f} {Y(.60):.1f} L{X(.332):.1f} {Y(.93):.1f} L{X(.35):.1f} {Y(.93):.1f} L{X(.248):.1f} {Y(.60):.1f} Z" fill="{vitre}"/>')
    o.append(f'<path d="M{X(.27):.1f} {ceinture:.1f} L{X(.345):.1f} {haut:.1f} L{X(.47):.1f} {haut:.1f} L{X(.47):.1f} {ceinture:.1f} Z" fill="{vitre}"/>')
    o.append(f'<rect x="{X(.495):.1f}" y="{haut:.1f}" width="{L * .225:.1f}" height="{ceinture - haut:.1f}" rx="{L * .006:.1f}" fill="{vitre}"/>')
    # vitre latérale arrière (reçoit le flocage) : bord arrière incliné
    g, dr_h, dr_b = X(.745), X(.925), X(.948)
    o.append(f'<path d="M{g:.1f} {haut:.1f} L{dr_h:.1f} {haut:.1f} Q{dr_h + L * .012:.1f} {haut:.1f} {dr_h + L * .014:.1f} {haut + L * .01:.1f} '
             f'L{dr_b:.1f} {ceinture:.1f} L{g:.1f} {ceinture:.1f} Z" fill="{vitre}"/>')
    # ouvrants, rail de la porte coulissante, baguette de protection
    for f in (.482, .728, .985):
        o.append(f'<rect x="{X(f):.1f}" y="{Y(.92):.1f}" width="1.3" height="{bas - Y(.92):.1f}" fill="#000" opacity=".35"/>')
    o.append(f'<rect x="{X(.49):.1f}" y="{ceinture + (bas - ceinture) * .05:.1f}" width="{L * .245:.1f}" height="1.4" fill="#000" opacity=".3"/>')
    o.append(f'<rect x="{X(.06):.1f}" y="{Y(.33):.1f}" width="{L * .92:.1f}" height="{H * .055:.1f}" rx="3" fill="#000" opacity=".55"/>')
    for f in (.204, .844):
        cx, cy = X(f), y - wr
        o.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{wr * 1.18:.1f}" fill="#0c0c0c"/>')
        o.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{wr:.1f}" fill="#080808"/>')
        o.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{wr * .6:.1f}" fill="#8a8a8a"/>')
        o.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{wr * .2:.1f}" fill="#2a2a2a"/>')
    o.append(f'<path d="M{X(.004):.1f} {Y(.47):.1f} L{X(.07):.1f} {Y(.50):.1f} L{X(.07):.1f} {Y(.44):.1f} L{X(.003):.1f} {Y(.42):.1f} Z" fill="#dcdcdc" opacity=".9"/>')
    o.append(f'<rect x="{X(.25):.1f}" y="{Y(.64):.1f}" width="{L * .022:.1f}" height="{H * .085:.1f}" rx="3" fill="#060606"/>')
    o.append(f'<rect x="{X(.982):.1f}" y="{Y(.62):.1f}" width="{L * .014:.1f}" height="{H * .18:.1f}" rx="2" fill="#6b6b6b"/>')
    zone = (g, haut, dr_h - g, ceinture - haut)
    return "".join(o), zone


def poser_echelle(compo, zone, px_par_mm):
    """Place une composition à sa vraie taille (px_par_mm) au centre de la zone vitrée."""
    W, H, corps = compo
    zx, zy, zw, zh = zone
    tx, ty = zx + (zw - W * px_par_mm) / 2, zy + (zh - H * px_par_mm) / 2
    return f'<g transform="translate({tx:.2f} {ty:.2f}) scale({px_par_mm:.5f})">{corps}</g>'


def etiquette(x, y, chaine, cap=13, couleur="#1B1B1B", f=ARCH_LARGE, inter=0.22):
    return texte(f, chaine, x, y, cap, couleur=couleur, interlettre=inter, aligne="gauche")[0]


def mise_en_situation(cote_c):
    """Côté gauche (carrosserie sombre) et côté droit (carrosserie claire) : le même lettrage, non inversé,
    à sa vraie taille par rapport au Kangoo."""
    Wt, Ht, L, sol = 2400, 1000, 1060, 780
    k = L / KANGOO_L
    o = [f'<rect width="{Wt}" height="{Ht}" fill="#EEEDE7"/>']
    o.append(etiquette(120, 130, "FLOCAGE — RENAULT KANGOO (2011) — VITRES LATÉRALES ARRIÈRE", 22))
    o.append(etiquette(120, 178, "Lettrage vinyle découpé blanc cassé (Bianco), posé seulement sur les deux vitres latérales arrière. Aucun aplat, aucun vert.", 15, "#4a4a4a", ARCH_TEXTE, 0))
    x1 = 110
    corps, zone = kangoo(x1, sol, L, "#2B2B2B")
    o.append(corps + poser_echelle(cote_c, zone, k))
    o.append(etiquette(x1, sol + 80, "CÔTÉ GAUCHE", 14))
    x2 = 1240
    corps2, (zx, zy, zw, zh) = kangoo(x2, sol, L, "#E3E3E1")
    o.append(f'<g transform="translate({2 * x2 + L:.1f} 0) scale(-1 1)">{corps2}</g>')
    o.append(poser_echelle(cote_c, (2 * x2 + L - (zx + zw), zy, zw, zh), k))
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
