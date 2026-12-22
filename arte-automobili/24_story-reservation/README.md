# Story Instagram « Réservez votre nettoyage »

Une story 1080 × 1920 px, prête à publier.

![Story](story-reservez-votre-nettoyage.png)

- **Photo :** ta photo, la veste ARTE AUTOMOBILI devant la camionnette, en plein écran et sans filtre, comme le demande le guide de marque. Le logo de la veste reste dégagé au milieu.
- **En haut :** un dégradé noir, « Detailing automobile à domicile », puis le titre « Réservez votre nettoyage. ».
- **En bas, sur le noir de la veste :** « Nous venons chez vous, tous les jours, de 9 h à 18 h, sur rendez-vous. », puis le site et le téléphone.
- **Polices :** Archivo pour les textes et DM Mono pour les coordonnées, comme la série partenaires. Aucun vert.
- **Zones d'Instagram :** tout le contenu reste hors des zones couvertes par l'interface (250 px en haut, 340 px en bas).

## Avant de publier

Dans Instagram, ajoute un **sticker « Lien »** vers arteautomobili.be. La place est libre juste sous le téléphone, sur le fond noir. Les gens peuvent alors réserver en un geste.

## Régénérer

Les horaires, le téléphone et le site viennent de `_source/documents/donnees.json`. La photo est rangée, sans ses métadonnées, dans `_source/reseaux/photos/veste-camionnette.jpg`.

```bash
python3 _source/reseaux/reservation.py
```
