# Référentiel chauffage, ECS & refroidissement

**Version 3.0.0 — 20 décembre 2026**

Un référentiel ouvert pour retrouver et comparer les données techniques, économiques et environnementales des systèmes énergétiques des bâtiments en France.

## Consulter les données en ligne

Après activation de GitHub Pages (Settings → Pages → `main` / `(root)`), ouvrez l’URL du site : la page `index.html` affiche un catalogue interactif. Sélectionnez une famille puis un jeu de données pour consulter et filtrer les lignes directement dans le navigateur. Les tableaux sont chargés depuis les CSV du dossier `data/` : ces fichiers restent la source de référence et peuvent aussi être ouverts séparément.

> Si la page est hébergée sur GitHub Pages, utilisez la racine du dépôt comme dossier de publication afin que `index.html` et `data/` soient servis ensemble.

## Commencer en 2 minutes

1. Ouvrez la [page d'exploration](site/index.html) pour trouver le bon jeu de données.
2. Ouvrez le fichier CSV correspondant dans Excel, LibreOffice, Python ou R.
3. Avant d'utiliser une valeur, vérifiez son **unité**, sa **période**, son **périmètre**, son **statut de validation** et sa **source**.

**Vous cherchez plutôt…**

| Votre besoin | Fichier |
|---|---|
| Besoin de chauffage | [`heating_needs.csv`](data/heating_needs.csv) |
| Besoin d'eau chaude sanitaire | [`dhw_needs.csv`](data/dhw_needs.csv) |
| Besoin de refroidissement | [`cooling_needs.csv`](data/cooling_needs.csv) |
| COP, SCOP, rendement, SEER | [`equipment_performance.csv`](data/equipment_performance.csv) |
| Durée de vie | [`equipment_lifetime.csv`](data/equipment_lifetime.csv) |
| Coût d'investissement | [`investment_costs.csv`](data/investment_costs.csv) |
| Prix de l'énergie récents | [`energy_prices_official.csv`](data/energy_prices_official.csv) |
| Entretien et maintenance | [`maintenance_costs.csv`](data/maintenance_costs.csv) |
| Émissions et scopes | [`emissions_factors.csv`](data/emissions_factors.csv) |
| Sources et références | [`sources.csv`](data/sources.csv) |

## Trois règles avant d'utiliser une valeur

- **Vérifier le statut.** `review_required` signifie qu'une vérification est nécessaire ; `historical` signale une référence ancienne ; une valeur indicative n'est pas une garantie de performance.
- **Comparer des périmètres identiques.** Vérifier notamment HT/TTC, PCI/PCS, énergie utile/finale, surface de référence, climat, période, durée de vie et frontières d'analyse.
- **Citer la source.** Chaque ligne doit être reliée à une source ou être explicitement identifiée comme hypothèse. Voir le [registre des sources](data/sources.csv).

> **Important :** ce référentiel est un outil documentaire d'aide à la comparaison. Il n'est ni un moteur réglementaire, ni un audit énergétique, ni une étude de dimensionnement. Les données héritées de la version précédente ne sont pas toutes validées. Les facteurs d'émission marqués `review_required` ne doivent pas être utilisés tels quels pour un bilan GES publié.

## Utiliser les données en Python

```python
import pandas as pd

prix = pd.read_csv("data/energy_prices_official.csv")
print(prix.head())

performances = pd.read_csv("data/equipment_performance.csv")
print(performances.head())
```

Les fonctions de calcul sont disponibles dans [`src/calculations.py`](src/calculations.py). Exécuter les tests avec `python -m unittest discover -s tests -v` et contrôler les fichiers avec `python scripts/validate_data.py`.

## Naviguer dans le dépôt

- [Explorer les données](site/index.html) — recherche et filtre par famille.
- [Méthodologie](docs/methodology.md) — hypothèses, calculs et limites.
- [Dictionnaire des données](docs/data_dictionary.md) — définition des colonnes et unités.
- [Qualité et gouvernance](docs/governance.md) — statuts, validation et mises à jour.
- [Scopes carbone](docs/scope_mapping.md) — lecture des périmètres d'émissions.
- [Expérience utilisateur](docs/ux_github.md) — principes d'ergonomie et tests.
- [Contribuer](CONTRIBUTING.md) — proposer une donnée ou une correction.
- [Accessibilité](ACCESSIBILITY.md) — engagements et signalement des obstacles.

## Sources de référence

Le registre détaillé est dans [`data/sources.csv`](data/sources.csv). Il inclut notamment la note méthodologique AMORCE/Elcimaï fournie pour ce projet, les méthodes réglementaires Th-BCE, les publications statistiques du SDES et la Base Empreinte de l'ADEME. Les sources officielles doivent être privilégiées pour les usages réglementaires, les bilans GES et les décisions contractuelles.

## Version et licence

Les changements sont consignés dans [`CHANGELOG.md`](CHANGELOG.md). Les données et le code sont publiés sous les termes indiqués dans [`LICENSE`](LICENSE) ; vérifier les conditions propres à chaque source avant redistribution.


## Consulter une fiche détaillée

Sur la page GitHub Pages, ouvrez un jeu de données puis cliquez sur **Voir la fiche** sur la ligne souhaitée. La fiche présente les champs d’origine, les statuts, les précautions et, lorsque la référence est reconnue, le lien vers la source. Les fiches sont construites directement depuis les CSV ; ceux-ci restent la source unique des données. Voir aussi [`docs/fiche-donnee-et-tracabilite.md`](docs/fiche-donnee-et-tracabilite.md).
