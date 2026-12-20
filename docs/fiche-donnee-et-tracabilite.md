# Fiches détaillées et traçabilité des données

## Parcours utilisateur

Dans le catalogue web, choisir un jeu de données, filtrer les lignes puis cliquer sur **Voir la fiche**. La fiche restitue tous les champs de la ligne CSV, met en évidence les champs de statut et de précaution, puis tente de relier les références à `data/sources.csv`.

## Principes de lecture

- **Valeur** : toujours interpréter avec son unité et son périmètre.
- **Année / période** : distinguer année de publication, année de référence et période de validité.
- **Source** : le registre des sources fournit éditeur, titre, version, URL et précautions.
- **Statut** : une valeur historique ou `review_required` n'est pas une valeur de référence actuelle validée.
- **Limites** : une fiche n'est pas une validation scientifique. En cas de source non rapprochée automatiquement, consulter le registre des sources et le document d'origine.

## Mise à jour

Les fiches sont générées dans le navigateur à partir des CSV du dépôt. Ne pas modifier les fiches HTML pour corriger une valeur : modifier le CSV concerné et, si nécessaire, compléter `sources.csv` et `data_catalog.csv`.

## Accessibilité et tests utilisateurs

Le lien d'ouverture de fiche est un bouton clavier-accessible, la zone de détail est annoncée par `aria-live`, les tableaux conservent leurs en-têtes et les liens externes utilisent `rel="noopener"`. À tester avec clavier seul, lecteur d'écran, écran mobile et utilisateurs non spécialistes.
