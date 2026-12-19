"""Flocage simple de la camionnette Arte Automobili, un Renault Kangoo de 2011, posé sur les deux vitres
latérales arrière (côté gauche et côté droit) et sur la lunette du hayon. Aucun vert.

Version retenue : une plaque à fond blanc cassé (Bianco #EEEDE7) aux angles arrondis, lettrage noir (Nero #0D0F0E).
Variante gardée : le lettrage seul, découpé en Bianco, sans fond.
Contenu : logo, slogan de la carte de visite (sans « premium »), téléphone, pictogrammes Instagram et Facebook
avec le nom du compte. Tout le texte est vectorisé (aucune police à installer chez le poseur).

Sorties dans 23_flocage-camionnette/ (1:1, en millimètres) :
  fichiers-decoupe/vitre-laterale-arriere-fond-blanc.svg et .pdf — vitres latérales arrière, version retenue
  fichiers-decoupe/lunette-hayon-fond-blanc.svg et .pdf          — lunette du hayon, version retenue
  fichiers-decoupe/*-sans-fond.svg et .pdf                       — variante : lettrage seul, sans fond
  mise-en-situation.png                                           — côtés gauche et droit, et vue arrière
  apercu-fichiers.png                                             — les deux plaques sur fond de vitre teintée

    python3 flocage.py
"""
import sys
from pathlib import Path

import cairosvg

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from glyphs import font, text_path  # noqa: E402
from kit import ROOT, logo_box, logo_g  # noqa: E402

SORTIE = ROOT / "23_flocage-camionnette"
BIANCO = "#EEEDE7"          # blanc cassé de la marque : fond des plaques (ou vinyle de la variante sans fond)
NERO = "#0D0F0E"            # noir de la marque : lettrage des plaques à fond blanc
PLAQUE_MARGE, PLAQUE_RAYON = 20, 12  # mm ajoutés autour du lettrage, rayon des angles
FOND_APERCU = "#1B1B1B"     # vitre teintée, pour les aperçus seulement (gris neutre, sans vert)
ARCH_LARGE = font("archivo", wght=600, wdth=125)   # capitales espacées, comme « AUTOMOBILI » du logo
ARCH_TEXTE = font("archivo", wght=500, wdth=100)   # notes de la mise en situation

SLOGAN = ["DETAILING AUTOMOBILE", "À DOMICILE"]   # slogan de la carte de visite, sans « premium »
COMPTE = "arteautomobili"                          # nom des comptes Instagram et Facebook
TELEPHONE = "+32 492 53 42 30"                     # espacé pour se lire de loin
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


def ligne_reseaux(x, haut, S, cap_compte):
    """Pictogrammes Instagram et Facebook puis le nom du compte ; renvoie le tracé et sa largeur."""
    c = picto_instagram(x, haut, S) + picto_facebook(x + S + 9, haut, S)
    p, wc = texte(ARCH_TEXTE, COMPTE, x + 2 * S + 25, haut + S / 2 + cap_compte / 2, cap_compte, aligne="gauche")
    return c + p, 2 * S + 25 + wc


def cote():
    """Vitre latérale arrière du Kangoo (côtés gauche et droit) : logo, slogan sur deux lignes, téléphone, réseaux."""
    lw, sl = 340, 420                      # largeur du logo, largeur maxi du slogan
    _, _, vw, vh = logo_box("logo-principal")
    lh = lw * vh / vw
    inter = 0.22
    cap = cap_pour(ARCH_LARGE, SLOGAN[0], sl, 16, inter)
    ws = largeur_texte(ARCH_LARGE, SLOGAN[0], cap, inter)
    cap_tel = 22
    wt = largeur_texte(ARCH_TEXTE, TELEPHONE, cap_tel)
    S, cap_compte = 21, 15
    wr = 2 * S + 25 + largeur_texte(ARCH_TEXTE, COMPTE, cap_compte)
    W = max(lw, ws, wt, wr) + 2 * M
    c = logo_g("logo-principal", W / 2, M, width=lw, fill=BIANCO, anchor="tc")
    y = M + lh + 46
    for ligne in SLOGAN:
        c += texte(ARCH_LARGE, ligne, W / 2, y, cap, interlettre=inter)[0]
        y += cap * 2.1
    base = y - cap * 2.1
    c += f'<rect x="{W / 2 - 30:.2f}" y="{base + 18:.2f}" width="60" height="1.6" fill="{BIANCO}"/>'
    base_tel = base + 18 + 30 + cap_tel
    c += texte(ARCH_TEXTE, TELEPHONE, W / 2, base_tel, cap_tel)[0]
    haut = base_tel + 22
    p, _ = ligne_reseaux(W / 2 - wr / 2, haut, S, cap_compte)
    H = haut + S + M
    return W, H, c + p


def hayon():
    """Lunette du hayon : bandeau en haut de la vitre, hors de la course de l'essuie-glace.
    Le logo à gauche, un filet vertical, puis le téléphone et les réseaux à droite."""
    lw = 300
    _, _, vw, vh = logo_box("logo-principal")
    lh = lw * vh / vw
    H = lh + 2 * M + 24
    c = logo_g("logo-principal", M, H / 2, width=lw, fill=BIANCO, anchor="cl")
    x_filet = M + lw + 40
    c += f'<rect x="{x_filet:.1f}" y="{H / 2 - lh / 2:.1f}" width="2.5" height="{lh:.1f}" fill="{BIANCO}"/>'
    x = x_filet + 2.5 + 40
    cap_tel = 30
    p1, wt = texte(ARCH_TEXTE, TELEPHONE, x, H / 2 - 6, cap_tel, aligne="gauche")
    S, cap_compte = 21, 15
    p2, wr = ligne_reseaux(x, H / 2 + 14, S, cap_compte)
    return x + max(wt, wr) + M, H, c + p1 + p2


# ── Mise en situation : Renault Kangoo (2011), vue de côté, à l'échelle ────
KANGOO_L = 4213  # longueur hors tout en mm


def sur_fond_blanc(compo):
    """Plaque à fond blanc cassé, angles arrondis, lettrage passé en noir. Le bord de la plaque est la ligne de découpe."""
    W, H, corps = compo
    m = PLAQUE_MARGE
    Wp, Hp = W + 2 * m, H + 2 * m
    plaque = f'<path fill="{BIANCO}" d="{rect_arrondi(0, 0, Wp, Hp, PLAQUE_RAYON)}"/>'
    return Wp, Hp, plaque + f'<g transform="translate({m} {m})">{corps.replace(BIANCO, NERO)}</g>'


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


KANGOO_LARGEUR, KANGOO_HAUTEUR = 1830, 1820  # carrosserie, en mm


def kangoo_arriere(x, y, k, carrosserie, vitre="#141414"):
    """Kangoo II vu de dos, à l'échelle k (px par mm). (x, y) = coin bas-gauche au sol.
    Renvoie le dessin et la zone du lettrage : bandeau en haut de la lunette, au-dessus de l'essuie-glace."""
    W, H = KANGOO_LARGEUR * k, KANGOO_HAUTEUR * k
    X = lambda f: x + W * f  # noqa: E731
    Y = lambda f: y - H * f  # noqa: E731
    roue = 0.17 * H
    o = [f'<rect x="{X(.06):.1f}" y="{y - roue:.1f}" width="{W * .16:.1f}" height="{roue:.1f}" rx="6" fill="#080808"/>',
         f'<rect x="{X(.78):.1f}" y="{y - roue:.1f}" width="{W * .16:.1f}" height="{roue:.1f}" rx="6" fill="#080808"/>']
    corps = (f"M{X(.02):.1f} {Y(.12):.1f} L{X(.01):.1f} {Y(.55):.1f} Q{X(.03):.1f} {Y(.96):.1f} {X(.14):.1f} {Y(.99):.1f} "
             f"Q{X(.5):.1f} {Y(1.012):.1f} {X(.86):.1f} {Y(.99):.1f} Q{X(.97):.1f} {Y(.96):.1f} {X(.99):.1f} {Y(.55):.1f} "
             f"L{X(.98):.1f} {Y(.12):.1f} Z")
    o.append(f'<path d="{corps}" fill="{carrosserie}"/>')
    # lunette du hayon : trapèze aux angles arrondis
    hy, by = Y(.90), Y(.585)
    o.append(f'<path d="M{X(.19):.1f} {hy:.1f} L{X(.81):.1f} {hy:.1f} Q{X(.85):.1f} {hy:.1f} {X(.855):.1f} {hy + 14 * k:.1f} '
             f'L{X(.885):.1f} {by - 14 * k:.1f} Q{X(.888):.1f} {by:.1f} {X(.85):.1f} {by:.1f} L{X(.15):.1f} {by:.1f} '
             f'Q{X(.112):.1f} {by:.1f} {X(.115):.1f} {by - 14 * k:.1f} L{X(.145):.1f} {hy + 14 * k:.1f} Q{X(.15):.1f} {hy:.1f} {X(.19):.1f} {hy:.1f} Z" fill="{vitre}"/>')
    # essuie-glace au repos, pivot en bas au centre
    o.append(f'<rect x="{X(.22):.1f}" y="{by - 30 * k:.1f}" width="{W * .29:.1f}" height="{max(2, 14 * k):.1f}" rx="2" fill="#050505"/>')
    o.append(f'<circle cx="{X(.5):.1f}" cy="{by - 23 * k:.1f}" r="{max(3, 22 * k):.1f}" fill="#050505"/>')
    # feux verticaux (gris), poignée, plaque, pare-chocs
    for f in (.015, .925):
        o.append(f'<rect x="{X(f):.1f}" y="{Y(.86):.1f}" width="{W * .06:.1f}" height="{H * .30:.1f}" rx="5" fill="#4a4a4a"/>')
    o.append(f'<rect x="{X(.36):.1f}" y="{Y(.50):.1f}" width="{W * .28:.1f}" height="{H * .11:.1f}" rx="4" fill="#000" opacity=".25"/>')
    o.append(f'<rect x="{X(.40):.1f}" y="{Y(.48):.1f}" width="{W * .20:.1f}" height="{H * .065:.1f}" fill="#d9d9d9"/>')
    o.append(f'<rect x="{X(.005):.1f}" y="{Y(.25):.1f}" width="{W * .99:.1f}" height="{H * .12:.1f}" rx="8" fill="#111"/>')
    marge = 45 * k
    zone = (X(.19), hy + marge, W * .62, 0)  # hauteur nulle : le lettrage est calé en haut de la lunette
    return "".join(o), zone


def poser_echelle(compo, zone, px_par_mm):
    """Place une composition à sa vraie taille (px_par_mm) au centre de la zone vitrée."""
    W, H, corps = compo
    zx, zy, zw, zh = zone
    tx = zx + (zw - W * px_par_mm) / 2
    ty = zy if zh == 0 else zy + (zh - H * px_par_mm) / 2
    return f'<g transform="translate({tx:.2f} {ty:.2f}) scale({px_par_mm:.5f})">{corps}</g>'


def etiquette(x, y, chaine, cap=13, couleur="#1B1B1B", f=ARCH_LARGE, inter=0.22):
    return texte(f, chaine, x, y, cap, couleur=couleur, interlettre=inter, aligne="gauche")[0]


def mise_en_situation(cote_c, hayon_c):
    """Côté gauche (carrosserie sombre), côté droit (carrosserie claire) et vue arrière (hayon),
    chaque lettrage à sa vraie taille par rapport au Kangoo."""
    Wt, Ht, L, sol = 2400, 1700, 1060, 780
    k = L / KANGOO_L
    o = [f'<rect width="{Wt}" height="{Ht}" fill="#EEEDE7"/>']
    o.append(etiquette(120, 130, "FLOCAGE — RENAULT KANGOO (2011) — VITRES LATÉRALES ARRIÈRE ET HAYON", 22))
    o.append(etiquette(120, 178, "Plaques vinyle à fond blanc cassé (Bianco), lettrage noir (Nero), posées sur les vitres. Aucun vert.", 15, "#4a4a4a", ARCH_TEXTE, 0))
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
    # vue arrière, plus grande pour lire le lettrage du hayon
    sol2, k2 = 1560, 0.36
    corps3, zone3 = kangoo_arriere(110, sol2, k2, "#2B2B2B")
    o.append(corps3 + poser_echelle(hayon_c, zone3, k2))
    o.append(f'<rect x="60" y="{sol2:.0f}" width="{Wt - 120}" height="1.5" fill="#1B1B1B" opacity=".5"/>')
    tx = 110 + KANGOO_LARGEUR * k2 + 120
    o.append(etiquette(tx, sol2 - 560, "ARRIÈRE — LUNETTE DU HAYON", 14))
    notes = ["Bandeau posé en haut de la lunette, au-dessus de la course",
             "de l'essuie-glace : le vinyle ne s'use pas.",
             "",
             "Le fond blanc se détache sur la vitre teintée,",
             "quelle que soit la couleur de la carrosserie."]
    for i, n in enumerate(notes):
        if n:
            o.append(etiquette(tx, sol2 - 515 + i * 30, n, 14, "#4a4a4a", ARCH_TEXTE, 0))
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {Wt} {Ht}" width="{Wt}" height="{Ht}">{"".join(o)}</svg>'


def main():
    dossier = SORTIE / "fichiers-decoupe"
    dossier.mkdir(parents=True, exist_ok=True)
    lettrages = {"vitre-laterale-arriere": cote(), "lunette-hayon": hayon()}
    plaques = {nom: sur_fond_blanc(c) for nom, c in lettrages.items()}
    for suffixe, compos in (("fond-blanc", plaques), ("sans-fond", lettrages)):
        for nom, (W, H, corps) in compos.items():
            svg = svg_mm(W, H, corps)
            (dossier / f"{nom}-{suffixe}.svg").write_text(svg)
            cairosvg.svg2pdf(bytestring=svg.encode(), write_to=str(dossier / f"{nom}-{suffixe}.pdf"))
            print(f"{nom}-{suffixe} : {W:.0f} × {H:.0f} mm")
    # planche d'aperçu : les plaques retenues sur fond de vitre teintée
    s, y, morceaux = 1.25, 40, []
    for W, H, corps in plaques.values():
        cadre = f'<rect x="-30" y="-30" width="{W + 60}" height="{H + 60}" fill="{FOND_APERCU}"/>'
        morceaux.append(f'<g transform="translate(80 {y + 30 * s}) scale({s})">{cadre}{corps}</g>')
        y += (H + 60) * s + 50
    Wt = max(W for W, _, _ in plaques.values()) * s + 60 * s + 100
    planche = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {Wt:.0f} {y:.0f}" width="{Wt:.0f}" height="{y:.0f}"><rect width="{Wt:.0f}" height="{y:.0f}" fill="#EEEDE7"/>{"".join(morceaux)}</svg>'
    cairosvg.svg2png(bytestring=planche.encode(), write_to=str(SORTIE / "apercu-fichiers.png"), output_width=1600)
    situation = mise_en_situation(plaques["vitre-laterale-arriere"], plaques["lunette-hayon"])
    (SORTIE / "mise-en-situation.svg").write_text(situation)
    cairosvg.svg2png(bytestring=situation.encode(), write_to=str(SORTIE / "mise-en-situation.png"), output_width=2400)


if __name__ == "__main__":
    main()
