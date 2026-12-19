# Flocage de la camionnette

C'est un flocage simple, posé sur les vitres arrière : les deux vitres latérales arrière (côtés gauche et droit) et le vitrage arrière. Il n'y a aucun vert.

![Mise en situation](mise-en-situation.png)

## Le principe

- **Une seule couleur :** Bianco (#EEEDE7), le blanc cassé de la marque, en vinyle découpé (lettres ajourées, sans fond ni aplat).
- **Posé sur les vitres :** les vitres arrière des camionnettes sont presque toujours teintées. Le lettrage clair s'y lit parfaitement, que la carrosserie soit noire, grise ou blanche.
- **Contenu :** c'est celui de ta carte de visite, le logo, « Detailing automobile premium à domicile », le téléphone et le site. Le numéro est espacé (+32 492 53 42 30) pour se lire de loin, depuis une voiture.
- **Typographie :** la police Archivo de la marque, la même que le mot « AUTOMOBILI » du logo. Tout le texte est vectorisé : le poseur n'a aucune police à installer.

## Les fichiers à envoyer au poseur

Dans `fichiers-decoupe/`, en SVG et en PDF, à l'échelle 1:1 et en millimètres :

| Fichier | Où le poser | Taille |
|---|---|---|
| `cote-vitre-custode` | Vitre latérale arrière, à gauche et à droite (le même fichier des deux côtés, non inversé) | 664 × 282 mm |
| `arriere-portes-battantes` | Arrière avec deux portes : le logo sur la vitre gauche, le téléphone et le site sur la vitre droite | 930 × 330 mm (deux moitiés de 390 mm) |
| `arriere-hayon` | Variante si l'arrière est un hayon à une seule vitre | 998 × 196 mm |

Il faut deux exemplaires du fichier de côté (gauche et droite) et un seul fichier arrière, selon le type de portes de la camionnette.

`apercu-fichiers.png` montre les trois fichiers sur fond sombre, comme sur une vitre teintée.

## Avant la pose

- **Mesure tes vitres :** les tailles ci-dessus conviennent à une camionnette type Trafic, Vito ou Transporter. Si tes vitres sont plus petites (Kangoo, Berlingo, Caddy…), le poseur réduit le fichier proportionnellement. Garde 4 à 5 cm de marge avec le joint de la vitre. Évite de réduire de plus d'un tiers : les fins détails du monogramme deviendraient difficiles à découper.
- **Portes battantes :** chaque moitié se pose sur sa propre vitre. L'écart de 150 mm entre les deux correspond au montant central, et le poseur l'ajuste à ta camionnette.
- **Lunette arrière :** évite la zone balayée par l'essuie-glace, s'il y en a un, pour que le vinyle dure. Le lettrage ajouré laisse passer la vue. Fais confirmer par le poseur les règles de visibilité arrière pour ton véhicule.
- **Vinyle :** demande un vinyle polymère ou coulé, adapté au verre et à l'extérieur, en blanc cassé. Si cette teinte n'existe pas chez lui, un blanc mat fonctionne aussi.

## Pour aller plus loin

Envoie-moi le modèle de ta camionnette et une photo de côté et de dos, avec si possible les dimensions des vitres. J'ajusterai les fichiers au millimètre près.

## Régénérer

```bash
python3 _source/vehicule/flocage.py
```
