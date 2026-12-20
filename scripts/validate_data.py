from pathlib import Path
import csv,sys
ROOT=Path(__file__).resolve().parents[1]; errors=[]
for p in sorted((ROOT/'data').glob('*.csv')):
 with p.open(encoding='utf-8-sig',newline='') as f: rows=list(csv.DictReader(f))
 if not rows: errors.append(f'{p.name}: fichier vide'); continue
 for n,r in enumerate(rows,2):
  if 'unit' in r and not r['unit']: errors.append(f'{p.name}:{n}: unité absente')
  if r.get('value') not in (None,'','None'):
   try: float(r['value'])
   except ValueError: errors.append(f'{p.name}:{n}: valeur non numérique')
  if r.get('source_url') and not r['source_url'].startswith('https://'): errors.append(f'{p.name}:{n}: URL non HTTPS')
if errors: print('\n'.join(errors)); sys.exit(1)
print('Validation CSV terminée : aucune erreur structurelle détectée.')
