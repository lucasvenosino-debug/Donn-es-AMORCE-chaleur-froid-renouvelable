# Contribuer
1. Créer une branche.
2. Modifier les CSV sans supprimer les colonnes.
3. Ajouter la source dans `data/sources.csv`.
4. Renseigner date, géographie, unité, segment et statut qualité.
5. Lancer `python scripts/validate_data.py` et `python -m unittest discover -s tests -v`.
6. Ouvrir une Pull Request décrivant les changements.
