# Flocage de la camionnette (Renault Kangoo 2011)

C'est un flocage simple, posé uniquement sur des vitres : les deux vitres latérales arrière (côté gauche et côté droit) et la lunette du hayon. Aucun vert.

![Mise en situation](mise-en-situation.png)

## Le principe

- **Une seule couleur :** Bianco (#EEEDE7), le blanc cassé de la marque, en vinyle découpé (lettres ajourées, sans fond ni aplat).
- **Posé sur les vitres :** les vitres arrière sont teintées sur la plupart des Kangoo. Le lettrage clair s'y lit parfaitement, que la carrosserie soit noire, grise ou blanche.
- **Vitres latérales, de haut en bas :**
  - le logo ARTE AUTOMOBILI ;
  - « Detailing automobile à domicile » sur deux lignes : c'est le slogan de la carte de visite, sans « premium » ;
  - un petit filet ;
  - le téléphone, +32 492 53 42 30 ;
  - les pictogrammes Instagram et Facebook suivis de « arteautomobili ».
- **Lunette du hayon :** un bandeau horizontal, avec le logo à gauche, un filet vertical, puis le téléphone en grand et les réseaux à droite. Le slogan n'y figure pas, pour que le bandeau reste lisible de loin derrière la camionnette.
- **Typographie :** la police Archivo de la marque, la même que le mot « AUTOMOBILI » du logo. Tout est vectorisé : le poseur n'a aucune police à installer.
- **Pictogrammes :** ils sont dessinés en aplats pleins, avec au moins 1,5 mm entre les pièces, pour se découper et s'écheniller proprement.

## Les fichiers à envoyer au poseur

Ils sont à l'échelle 1:1, en millimètres, en PDF ou en SVG :

| Fichier | Taille | Quantité |
|---|---|---|
| `fichiers-decoupe/vitre-laterale-arriere.pdf` | **444 × 320 mm** | 2, un par côté |
| `fichiers-decoupe/lunette-hayon.pdf` | **745 × 142 mm** | 1 |

Les côtés utilisent le même fichier, posé à l'endroit (il n'est pas inversé à droite).

`apercu-fichiers.png` montre les deux lettrages sur fond sombre, comme sur une vitre teintée.

## Avant la pose

- **Taille :** elle est calculée pour la vitre latérale arrière d'un Kangoo de deuxième génération (2008-2013). Le poseur doit mesurer la vitre et vérifier qu'il reste 4 à 5 cm de marge avec le joint, surtout du côté du bord arrière, qui est incliné. S'il faut réduire, évite de descendre sous les deux tiers de la taille : les fins détails du monogramme deviendraient difficiles à découper.
- **Placement sur les côtés :** le lettrage se centre dans la vitre, un peu plus près du bas que du haut.
- **Placement sur le hayon :** le bandeau se centre en largeur, **en haut de la lunette**, à 4 ou 5 cm du joint supérieur. Il reste ainsi hors de la course de l'essuie-glace, qui userait le vinyle et le décollerait. Le poseur doit vérifier la zone balayée sur la camionnette, essuie-glace en marche, avant de poser.
- **Visibilité arrière :** le lettrage est ajouré et posé hors de la zone balayée, donc il ne gêne pas la vue dans le rétroviseur intérieur.
- **Vinyle :** demande un vinyle polymère ou coulé, adapté au verre et à l'extérieur, en blanc cassé. Si cette teinte n'existe pas chez le poseur, un blanc mat fonctionne aussi.

## Régénérer

```bash
python3 _source/vehicule/flocage.py
```
