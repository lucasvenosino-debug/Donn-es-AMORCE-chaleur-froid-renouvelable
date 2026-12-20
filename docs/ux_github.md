# Expérience utilisateur du référentiel

## Objectif
Permettre à une personne qui découvre le dépôt de trouver une donnée, d'en comprendre le sens, d'évaluer sa qualité et de l'utiliser sans connaître la structure technique du projet.

## Parcours recommandés
1. **Je découvre** : le README répond en premier lieu à « à quoi sert ce dépôt ? », « que contient-il ? » et « comment commencer ? ».
2. **Je cherche** : la page `site/index.html` propose une recherche textuelle et un filtre par famille.
3. **Je vérifie** : chaque fichier conserve unités, périmètres, périodes, statut, source et précautions d'emploi lorsque ces informations sont disponibles.
4. **J'utilise** : les CSV sont ouverts dans un tableur ou lus par un script Python/R.
5. **Je contribue** : le guide CONTRIBUTING explique comment proposer une donnée ou corriger une ligne.

## Principes d'interface
- Vocabulaire courant, titres descriptifs et paragraphes courts.
- Un seul objectif principal par section.
- Recherche tolérante au vocabulaire métier courant ; filtres simples et réversibles.
- Tableaux lisibles, avec en-têtes explicites ; pas de cellules fusionnées dans les données sources.
- Affichage mobile, navigation clavier, focus visible, contrastes et libellés associés aux champs.
- Le statut d'une donnée est écrit en toutes lettres : ne pas se reposer uniquement sur une couleur.
- Distinguer clairement valeur mesurée, valeur calculée, hypothèse, valeur historique et valeur à vérifier.

## Déploiement de la page GitHub
Dans GitHub : **Settings → Pages → Build and deployment → Deploy from a branch**. Choisir la branche `main` et le dossier `/site` si l'interface le permet. Si GitHub Pages ne permet pas de choisir ce sous-dossier, déplacer le contenu de `site/` à la racine d'une branche `gh-pages`, ou utiliser un workflow de publication dédié. La page est un index de navigation ; les CSV restent les fichiers de référence.

## Limites
La page actuelle est volontairement légère : elle ne modifie pas les données, ne réalise pas de calcul et ne remplace pas un outil métier. Elle ne masque pas les statuts de qualité. Un futur développement pourra ajouter des fiches de détail, des graphiques et des exports filtrés après tests utilisateurs.

## Tests UX à réaliser
Faire tester le dépôt à au moins trois profils : bureau d'études, collectivité/gestionnaire de patrimoine et développeur/data analyst. Leur demander de trouver un prix d'énergie, un rendement de PAC et un facteur d'émission ; de dire s'ils peuvent utiliser ces valeurs ; puis de retrouver la source. Noter le temps, les erreurs et les hésitations, puis simplifier les libellés qui posent problème.
