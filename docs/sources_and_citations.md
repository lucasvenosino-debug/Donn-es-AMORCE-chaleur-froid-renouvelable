# Sources et règles de citation

## Hiérarchie des sources

1. Source primaire officielle ou texte réglementaire en vigueur.
2. Publication statistique publique, avec période et population clairement identifiées.
3. Étude technique documentée, avec méthode et hypothèses accessibles.
4. Valeur issue d'un document de travail ou d'une source secondaire : à recouper avant usage.

## Informations minimales à conserver

Pour chaque donnée : identifiant stable, valeur, unité, périmètre, territoire, période, méthode, source, date de consultation ou version, statut de validation, incertitude si disponible et commentaire de prudence.

## Sources externes relatives à l'ergonomie

- GitHub recommande un README qui présente l'utilité du projet et le démarrage, et des documents organisés selon les besoins des lecteurs : [About READMEs](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes) et [Best practices for GitHub Docs](https://docs.github.com/en/contributing/writing-for-github-docs/best-practices-for-github-docs).
- Le Système de Design de l'État rappelle qu'un tableau doit faciliter l'analyse et la comparaison, sans devenir trop complexe : [Composant tableau](https://www.systeme-de-design.gouv.fr/version-courante/fr/composants/tableau).
- DesignGouv recommande de tester les formulaires et parcours auprès d'utilisateurs représentatifs : [Bonnes pratiques pour les formulaires](https://design.numerique.gouv.fr/outils/checklist-forms/).
- GitHub permet de rendre une déclaration d'accessibilité visible depuis la page du dépôt grâce à `ACCESSIBILITY.md` : [Adding an accessibility page](https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/adding-an-accessibility-page-to-your-repository).

## Sources techniques et environnementales

Les sources techniques et économiques sont enregistrées dans `data/sources.csv`. Pour les facteurs d'émission, privilégier la Base Empreinte de l'ADEME et reprendre le facteur exact, sa version, son périmètre et ses unités. La Base Empreinte agrège des facteurs GES et des jeux de données multicritères ; les modalités de consultation et d'export sont celles indiquées par l'ADEME.
