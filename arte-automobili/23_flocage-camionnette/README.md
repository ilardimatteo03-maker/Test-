# Flocage de la camionnette (Renault Kangoo 2011)

C'est un flocage simple, posé uniquement sur les deux vitres latérales arrière (côté gauche et côté droit). Rien à l'arrière, et aucun vert.

![Mise en situation](mise-en-situation.png)

## Le principe

- **Une seule couleur :** Bianco (#EEEDE7), le blanc cassé de la marque, en vinyle découpé (lettres ajourées, sans fond ni aplat).
- **Posé sur les vitres :** les vitres arrière sont teintées sur la plupart des Kangoo. Le lettrage clair s'y lit parfaitement, que la carrosserie soit noire, grise ou blanche.
- **Contenu, de haut en bas :**
  - le logo ARTE AUTOMOBILI ;
  - « Detailing automobile à domicile » sur deux lignes : c'est le slogan de la carte de visite, sans « premium » ;
  - un petit filet ;
  - les pictogrammes Instagram et Facebook suivis de « arteautomobili ».
- **Typographie :** la police Archivo de la marque, la même que le mot « AUTOMOBILI » du logo. Tout est vectorisé : le poseur n'a aucune police à installer.
- **Pictogrammes :** ils sont dessinés en aplats pleins, avec au moins 1,5 mm entre les pièces, pour se découper et s'écheniller proprement.

## Le fichier à envoyer au poseur

`fichiers-decoupe/vitre-laterale-arriere.pdf` (ou `.svg`), à l'échelle 1:1 et en millimètres : **444 × 266 mm**.

Il faut **deux exemplaires**, un par côté. C'est le même fichier des deux côtés, posé à l'endroit (il n'est pas inversé à droite).

`apercu-fichier.png` montre le lettrage sur fond sombre, comme sur une vitre teintée.

## Avant la pose

- **Taille :** elle est calculée pour la vitre latérale arrière d'un Kangoo de deuxième génération (2008-2013). Le poseur doit mesurer la vitre et vérifier qu'il reste 4 à 5 cm de marge avec le joint, surtout du côté du bord arrière, qui est incliné. S'il faut réduire, évite de descendre sous les deux tiers de la taille : les fins détails du monogramme deviendraient difficiles à découper.
- **Placement :** le lettrage se centre dans la vitre, un peu plus près du bas que du haut.
- **Vinyle :** demande un vinyle polymère ou coulé, adapté au verre et à l'extérieur, en blanc cassé. Si cette teinte n'existe pas chez le poseur, un blanc mat fonctionne aussi.

## Régénérer

```bash
python3 _source/vehicule/flocage.py
```
