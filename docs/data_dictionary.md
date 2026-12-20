# Dictionnaire des données

| Fichier | Contenu | Grain |
|---|---|---|
| heating_needs.csv | Ratios chauffage | type bâtiment × classe × zone |
| dhw_needs.csv | Ratios ECS | type bâtiment × profil |
| cooling_needs.csv | Ratios froid | type bâtiment × zone |
| equipment_performance.csv | Rendements, COP/SEER | équipement × segment × service |
| equipment_lifetime.csv | Durées de vie | équipement × segment |
| energy_prices.csv | Prix historiques AMORCE/Elcimaï | énergie × segment × poste |
| energy_prices_official.csv | Prix SDES datés | énergie × segment × période |
| investment_costs.csv | Investissements | technologie × segment × puissance |
| maintenance_costs.csv | P2/P3 | technologie × segment × type |
| emissions_factors.csv | Facteurs hérités avec statut de vérification | facteur × scope déclaré |
| sources.csv | Registre des sources | source_id |
| data_catalog.csv | Catalogue qualité | nom de fichier |

CSV UTF-8, nombres à point décimal. Champ vide = non renseigné, jamais zéro.
