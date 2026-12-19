# Flocage de la camionnette

C'est un flocage simple, posé uniquement sur les deux vitres latérales arrière (côté gauche et côté droit). Rien à l'arrière, et aucun vert.

![Mise en situation](mise-en-situation.png)

## Le principe

- **Une seule couleur :** Bianco (#EEEDE7), le blanc cassé de la marque, en vinyle découpé (lettres ajourées, sans fond ni aplat).
- **Posé sur les vitres :** les vitres arrière des camionnettes sont presque toujours teintées. Le lettrage clair s'y lit parfaitement, que la carrosserie soit noire, grise ou blanche.
- **Contenu :** le logo ARTE AUTOMOBILI, puis « Detailing automobile premium à domicile » sur deux lignes, comme sur la carte de visite.
- **Typographie :** la police Archivo de la marque, la même que le mot « AUTOMOBILI » du logo. Tout le texte est vectorisé : le poseur n'a aucune police à installer.

## Le fichier à envoyer au poseur

`fichiers-decoupe/vitre-laterale-arriere.pdf` (ou `.svg`), à l'échelle 1:1 et en millimètres : **664 × 282 mm**.

Il faut **deux exemplaires**, un par côté. C'est le même fichier des deux côtés, posé à l'endroit (il n'est pas inversé à droite).

`apercu-fichier.png` montre le lettrage sur fond sombre, comme sur une vitre teintée.

## Avant la pose

- **Mesure tes vitres :** la taille convient aux vitres latérales arrière d'une camionnette type Trafic, Vito ou Transporter. Si elles sont plus petites (Kangoo, Berlingo, Caddy…), le poseur réduit le fichier proportionnellement.
- **Marge :** garde 4 à 5 cm entre le lettrage et le joint de la vitre.
- **Taille minimale :** évite de réduire le fichier de plus d'un tiers. Au-delà, les fins détails du monogramme deviennent difficiles à découper.
- **Vinyle :** demande un vinyle polymère ou coulé, adapté au verre et à l'extérieur, en blanc cassé. Si cette teinte n'existe pas chez le poseur, un blanc mat fonctionne aussi.

## Pour aller plus loin

Envoie-moi le modèle de ta camionnette et une photo de côté, avec si possible les dimensions des vitres. J'ajusterai le fichier au millimètre près.

## Régénérer

```bash
python3 _source/vehicule/flocage.py
```
