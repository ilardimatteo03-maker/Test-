"""Flocage simple de la camionnette Arte Automobili : lettrage découpé posé sur les vitres arrière
(vitres latérales de custode, à gauche et à droite, et vitrage arrière). Aucun vert.

Une seule couleur de vinyle : Bianco (#EEEDE7), le blanc cassé de la marque, lisible sur vitre teintée
quelle que soit la couleur de la carrosserie. Textes repris de la carte de visite de l'entreprise.
Tout le texte est vectorisé (aucune police à installer chez le poseur).

Sorties dans 23_flocage-camionnette/ :
  fichiers-decoupe/*.svg et *.pdf  — à l'échelle 1:1, en millimètres, une seule couleur
  mise-en-situation.png            — la camionnette de côté et de dos, avec le flocage
  apercu-fichiers.png              — les trois fichiers sur fond sombre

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
ARCH_TEXTE = font("archivo", wght=500, wdth=100)   # téléphone et site : lisibilité maximale

SLOGAN = ["DETAILING AUTOMOBILE PREMIUM", "À DOMICILE"]   # carte de visite, sur deux lignes
TELEPHONE = "+32 492 53 42 30"
SITE = "arteautomobili.be"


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


# ── Les trois compositions, en millimètres ───────────────────────────────────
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


def arriere_hayon():
    """Vitrage arrière d'un hayon (une seule vitre) : logo à gauche, filet, téléphone et site à droite."""
    lw = 420
    _, _, vw, vh = logo_box("logo-principal")
    lh = lw * vh / vw
    H = lh + 2 * M + 40
    c = logo_g("logo-principal", M, H / 2, width=lw, fill=BIANCO, anchor="cl")
    x_filet = M + lw + 50
    c += f'<rect x="{x_filet:.1f}" y="{H / 2 - lh / 2:.1f}" width="3" height="{lh:.1f}" fill="{BIANCO}"/>'
    x = x_filet + 3 + 50
    p1, w1 = texte(ARCH_TEXTE, TELEPHONE, x, H / 2 - 6, 40, aligne="gauche")
    cap_site = cap_pour(ARCH_LARGE, SITE.upper(), w1, 19, 0.2)
    p2, w2 = texte(ARCH_LARGE, SITE.upper(), x, H / 2 + 60, cap_site, interlettre=0.2, aligne="gauche")
    return x + max(w1, w2) + M, H, c + p1 + p2


def arriere_portes():
    """Portes battantes (deux vitres) : le logo à gauche, le téléphone et le site à droite.
    Chaque moitié se pose sur sa propre vitre ; l'écart correspond au montant entre les deux portes."""
    zone, ecart, H = 390, 150, 330
    W = 2 * zone + ecart
    c = logo_g("logo-vertical", zone / 2, H / 2, height=H - 2 * M - 20, fill=BIANCO, anchor="cc")
    cx = zone + ecart + zone / 2
    utile = zone - 2 * M - 20
    cap_tel = cap_pour(ARCH_TEXTE, TELEPHONE, utile, 34)
    cap_site = cap_pour(ARCH_LARGE, SITE.upper(), utile, 15, 0.2)
    c += texte(ARCH_TEXTE, TELEPHONE, cx, H / 2 - 8, cap_tel)[0]
    c += f'<rect x="{cx - 50:.1f}" y="{H / 2 + 16:.1f}" width="100" height="2.5" fill="{BIANCO}"/>'
    c += texte(ARCH_LARGE, SITE.upper(), cx, H / 2 + 54, cap_site, interlettre=0.2)[0]
    return W, H, c


# ── Mise en situation : camionnette générique, de côté et de dos ────────────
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


def camionnette_dos(x, y, Wv, carrosserie, vitre="#141414", portes=True):
    """Vue arrière, (x, y) = coin bas-gauche au sol ; renvoie les zones vitrées."""
    H = Wv * 1.02
    wr = Wv * 0.10
    toit = y - H
    o = [f'<rect x="{x:.1f}" y="{toit:.1f}" width="{Wv:.1f}" height="{H - wr * 0.7:.1f}" rx="{Wv * 0.05:.1f}" fill="{carrosserie}"/>']
    o.append(f'<rect x="{x - Wv * 0.02:.1f}" y="{y - wr * 1.5:.1f}" width="{Wv * 1.04:.1f}" height="{wr * 0.55:.1f}" rx="4" fill="#111"/>')
    for xx in (x + Wv * 0.06, x + Wv * 0.80):
        o.append(f'<rect x="{xx:.1f}" y="{y - wr * 0.95:.1f}" width="{Wv * 0.14:.1f}" height="{wr * 0.95:.1f}" rx="5" fill="#080808"/>')
    for xx in (x + Wv * 0.03, x + Wv * 0.93):   # feux (gris : aucune couleur vive dans la mise en situation)
        o.append(f'<rect x="{xx:.1f}" y="{toit + H * 0.38:.1f}" width="{Wv * 0.04:.1f}" height="{H * 0.22:.1f}" rx="3" fill="#4a4a4a"/>')
    vy, vh = toit + H * 0.07, H * 0.30
    zones = []
    if portes:
        g = Wv * 0.035
        lw = (Wv - 2 * Wv * 0.09 - g) / 2
        for k in range(2):
            vx = x + Wv * 0.09 + k * (lw + g)
            o.append(f'<rect x="{vx:.1f}" y="{vy:.1f}" width="{lw:.1f}" height="{vh:.1f}" rx="{Wv * 0.012:.1f}" fill="{vitre}"/>')
            zones.append((vx, vy, lw, vh))
        o.append(f'<rect x="{x + Wv / 2 - 0.7:.1f}" y="{toit + H * 0.03:.1f}" width="1.4" height="{H * 0.78:.1f}" fill="#000" opacity=".4"/>')
    else:
        vx, vw = x + Wv * 0.09, Wv * 0.82
        o.append(f'<rect x="{vx:.1f}" y="{vy:.1f}" width="{vw:.1f}" height="{vh:.1f}" rx="{Wv * 0.015:.1f}" fill="{vitre}"/>')
        zones.append((vx, vy, vw, vh))
    o.append(f'<rect x="{x + Wv * 0.44:.1f}" y="{toit + H * 0.52:.1f}" width="{Wv * 0.12:.1f}" height="{H * 0.012:.1f}" fill="#000" opacity=".5"/>')
    return "".join(o), zones


def poser(compo, zone, marge=0.06):
    """Place une composition (W, H, corps en mm) au centre d'une zone vitrée (x, y, w, h en px)."""
    W, H, corps = compo
    zx, zy, zw, zh = zone
    s = min(zw * (1 - 2 * marge) / W, zh * (1 - 2 * marge) / H)
    tx, ty = zx + (zw - W * s) / 2, zy + (zh - H * s) / 2
    return f'<g transform="translate({tx:.2f} {ty:.2f}) scale({s:.5f})">{corps}</g>'


def etiquette(x, y, chaine, cap=13, couleur="#1B1B1B", f=ARCH_LARGE, inter=0.22):
    return texte(f, chaine, x, y, cap, couleur=couleur, interlettre=inter, aligne="gauche")[0]


def mise_en_situation(cote_c, hayon_c, portes_c):
    Wt, Ht = 2400, 1500
    o = [f'<rect width="{Wt}" height="{Ht}" fill="#EEEDE7"/>']
    o.append(etiquette(120, 140, "FLOCAGE CAMIONNETTE — VITRES ARRIÈRE", 22))
    o.append(etiquette(120, 190, "Lettrage vinyle découpé blanc cassé (Bianco), posé sur les vitres. Aucun aplat, aucun vert.", 15, "#4a4a4a", ARCH_TEXTE, 0))
    # camionnette sombre, de côté
    sol = 900
    corps, zone = camionnette_cote(160, sol, 1500, "#2B2B2B")
    o.append(corps + poser(cote_c, zone, 0.07))
    o.append(f'<rect x="80" y="{sol:.0f}" width="1700" height="1.5" fill="#1B1B1B" opacity=".5"/>')
    o.append(etiquette(160, sol + 70, "CÔTÉS GAUCHE ET DROIT — VITRE DE CUSTODE", 13))
    # vues arrière : portes battantes et hayon
    dos1, zones1 = camionnette_dos(1870, sol, 400, "#2B2B2B", portes=True)
    W, H, corps1 = portes_c
    zone_tot = (zones1[0][0], zones1[0][1], zones1[1][0] + zones1[1][2] - zones1[0][0], zones1[0][3])
    o.append(dos1 + poser(portes_c, zone_tot, 0.02))
    o.append(etiquette(1870, sol + 70, "ARRIÈRE — PORTES BATTANTES", 13))
    # rangée basse : camionnette claire (la vitre teintée garde le lettrage lisible) et hayon
    sol2 = 1400
    corps2, zone2 = camionnette_cote(160, sol2, 900, "#E3E3E1")
    o.append(corps2 + poser(cote_c, zone2, 0.07))
    o.append(etiquette(1100, sol2 - 220, "SUR CARROSSERIE CLAIRE AUSSI", 13))
    o.append(etiquette(1100, sol2 - 185, "Le lettrage est posé sur la vitre teintée :", 14, "#4a4a4a", ARCH_TEXTE, 0))
    o.append(etiquette(1100, sol2 - 160, "il reste lisible, quelle que soit la couleur du véhicule.", 14, "#4a4a4a", ARCH_TEXTE, 0))
    dos2, zones2 = camionnette_dos(1870, sol2, 400, "#2B2B2B", portes=False)
    o.append(dos2 + poser(hayon_c, zones2[0], 0.05))
    o.append(etiquette(1870, sol2 + 50, "ARRIÈRE — HAYON (VARIANTE)", 13))
    o.append(f'<rect x="80" y="{sol2:.0f}" width="2240" height="1.5" fill="#1B1B1B" opacity=".5"/>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {Wt} {Ht}" width="{Wt}" height="{Ht}">{"".join(o)}</svg>'


def main():
    dossier = SORTIE / "fichiers-decoupe"
    dossier.mkdir(parents=True, exist_ok=True)
    compos = {"cote-vitre-custode": cote(), "arriere-portes-battantes": arriere_portes(), "arriere-hayon": arriere_hayon()}
    apercus = []
    for nom, (W, H, corps) in compos.items():
        svg = svg_mm(W, H, corps)
        (dossier / f"{nom}.svg").write_text(svg)
        cairosvg.svg2pdf(bytestring=svg.encode(), write_to=str(dossier / f"{nom}.pdf"))
        apercus.append((nom, W, H, svg_mm(W, H, corps, FOND_APERCU)))
        print(f"{nom} : {W:.0f} × {H:.0f} mm")
    # planche d'aperçu des fichiers (fond sombre = vitre teintée)
    Wt, y, morceaux = 1100, 40, []
    for nom, W, H, svg in apercus:
        s = 1000 / max(W, 900)
        morceaux.append(f'<g transform="translate(50 {y}) scale({s:.4f})">{svg.split(">", 1)[1].rsplit("</svg>", 1)[0]}</g>')
        y += H * s + 60
    planche = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {Wt} {y}" width="{Wt}" height="{y:.0f}"><rect width="{Wt}" height="{y}" fill="#EEEDE7"/>{"".join(morceaux)}</svg>'
    cairosvg.svg2png(bytestring=planche.encode(), write_to=str(SORTIE / "apercu-fichiers.png"), output_width=1650)
    situation = mise_en_situation(compos["cote-vitre-custode"], compos["arriere-hayon"], compos["arriere-portes-battantes"])
    (SORTIE / "mise-en-situation.svg").write_text(situation)
    cairosvg.svg2png(bytestring=situation.encode(), write_to=str(SORTIE / "mise-en-situation.png"), output_width=2400)


if __name__ == "__main__":
    main()
