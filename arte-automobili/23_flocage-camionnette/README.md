# Flocage de la camionnette (Renault Kangoo 2011)

C'est un flocage simple, posé uniquement sur des vitres : les deux vitres latérales arrière (côté gauche et côté droit) et la lunette du hayon. Aucun vert.

![Mise en situation](mise-en-situation.png)

## Le principe

- **Version retenue, à fond blanc :** chaque vitre reçoit une plaque blanc cassé (Bianco #EEEDE7, le blanc de la marque) aux angles arrondis, avec le lettrage en noir (Nero #0D0F0E). La plaque se détache nettement sur la vitre teintée, que la carrosserie soit noire, grise ou blanche.
- **Vitres latérales, de haut en bas :**
  - le logo ARTE AUTOMOBILI ;
  - « Detailing automobile à domicile » sur deux lignes : c'est le slogan de la carte de visite, sans « premium » ;
  - un petit filet ;
  - le téléphone, +32 492 53 42 30 ;
  - les pictogrammes Instagram et Facebook suivis de « arteautomobili ».
- **Lunette du hayon :** un bandeau horizontal, avec le logo à gauche, un filet vertical, puis le téléphone en grand et les réseaux à droite. Le slogan n'y figure pas, pour que le bandeau reste lisible de loin derrière la camionnette.
- **Typographie :** la police Archivo de la marque, la même que le mot « AUTOMOBILI » du logo. Tout est vectorisé : le poseur n'a aucune police à installer.
- **Pictogrammes :** ils sont dessinés en aplats pleins, avec au moins 1,5 mm entre les pièces.

## Les fichiers à envoyer au poseur

Ils sont à l'échelle 1:1, en millimètres, en PDF ou en SVG :

| Fichier | Taille | Quantité |
|---|---|---|
| `fichiers-decoupe/vitre-laterale-arriere-fond-blanc.pdf` | **484 × 360 mm** | 2, un par côté |
| `fichiers-decoupe/lunette-hayon-fond-blanc.pdf` | **785 × 182 mm** | 1 |

- **Fabrication :** impression sur vinyle blanc, puis découpe à la forme. **La ligne de découpe est le bord du rectangle arrondi** (rayon 12 mm). Si l'imprimeur demande un fond perdu, il l'ajoute de son côté (3 mm en général).
- **Fond :** le blanc cassé suit la direction artistique. Si l'imprimeur ne peut pas le reproduire fidèlement, un vinyle blanc pur non imprimé sous le noir convient aussi.
- **Les deux côtés** utilisent le même fichier, posé à l'endroit (il n'est pas inversé à droite).

`apercu-fichiers.png` montre les deux plaques sur fond de vitre teintée.

### Variante gardée : le lettrage seul, sans fond

`vitre-laterale-arriere-sans-fond.pdf` (444 × 320 mm) et `lunette-hayon-sans-fond.pdf` (745 × 142 mm) : le même contenu en lettres blanc cassé découpées, sans plaque, posées directement sur la vitre teintée. C'est plus discret et ça ne cache pas la vue.

## Avant la pose

- **Taille :** elle est calculée pour la vitre latérale arrière d'un Kangoo de deuxième génération (2008-2013). Le poseur doit mesurer la vitre et vérifier qu'il reste 4 à 5 cm de marge avec le joint, surtout du côté du bord arrière, qui est incliné. S'il faut réduire, évite de descendre sous les deux tiers de la taille : les fins détails du monogramme deviendraient trop petits.
- **Placement sur les côtés :** la plaque se centre dans la vitre, un peu plus près du bas que du haut.
- **Placement sur le hayon :** la plaque se centre en largeur, **en haut de la lunette**, à 4 ou 5 cm du joint supérieur. Elle reste ainsi hors de la course de l'essuie-glace, qui userait le vinyle et le décollerait. Le poseur doit vérifier la zone balayée sur la camionnette, essuie-glace en marche, avant de poser.
- **Visibilité arrière :** la plaque du hayon est opaque et masque le haut de la lunette sur 18 cm. Le bas de la lunette reste dégagé et le Kangoo a deux rétroviseurs extérieurs. Pour garder la vue à travers toute la lunette, le poseur peut imprimer cette plaque sur du **vinyle microperforé** : on voit au travers depuis l'intérieur.
- **Vinyle :** demande un vinyle polymère ou coulé, adapté au verre et à l'extérieur, avec un laminage anti-UV pour que le blanc ne jaunisse pas.

## Régénérer

```bash
python3 _source/vehicule/flocage.py
```
