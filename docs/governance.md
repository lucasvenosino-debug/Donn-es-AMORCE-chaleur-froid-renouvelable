# Gouvernance et qualité

## Statuts
- `validated`: source primaire, périmètre, unité et date contrôlés.
- `provisional`: source crédible mais hypothèse à confirmer.
- `legacy_reference_check_against_current_ademe`: donnée héritée à recouper.
- `review_required`: ne pas utiliser automatiquement avant vérification.

Chaque donnée doit porter un identifiant, une valeur, une unité, un segment, une géographie, une période, une source, une date, une méthode et un statut qualité.

Conserver strictement les distinctions PCI/PCS, HT/HTVA/TTC, besoin utile/énergie finale, performance nominale/saisonnière. Toute mise à jour passe par Pull Request et revue des facteurs carbone/réglementaires.
