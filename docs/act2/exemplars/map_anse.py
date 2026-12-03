"""Dessine la grille éditoriale ; ce n'est pas un rendu de tuiles du jeu."""
from pathlib import Path
import html
import re

root = Path(__file__).resolve().parent
source = (root / '01_anse.md').read_text(encoding='utf-8')
rows = re.findall(r'^\d\d  ([\^rfst~.12IMPQABC]+)', source, re.M)
if len(rows) != 14 or any(len(row) != 20 for row in rows):
    raise SystemExit('Grille invalide : 14 lignes de 20 cases attendues')
colors = {'^':'#575864','r':'#88818a','f':'#cabd91','s':'#ead5a2',
          't':'#557660','~':'#4c8692','.':'#d9c79e'}
size = 32
parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="640" height="448" viewBox="0 0 640 448">',
         '<title>Anse des Balises : schéma conceptuel, pas un rendu moteur</title>']
for y,row in enumerate(rows):
    for x,c in enumerate(row):
        base = colors.get(c, '#4c8692' if c in 'ABC' else '#cabd91')
        parts.append(f'<rect x="{x*size}" y="{y*size}" width="32" height="32" fill="{base}" stroke="#ffffff" stroke-opacity=".14"/>')
        if c not in colors:
            parts.append(f'<text x="{x*size+16}" y="{y*size+22}" text-anchor="middle" font-family="sans-serif" font-size="18" fill="#202b31">{html.escape(c)}</text>')
parts.append('</svg>')
(root / 'map_anse.svg').write_text('\n'.join(parts)+'\n', encoding='utf-8')
