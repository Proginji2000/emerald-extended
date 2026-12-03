#!/usr/bin/env python3
"""Contrôles structurels reproductibles de l'exemplaire Anse, sans arbre moteur."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
WORKSHOP = HERE.parents[2]
sys.path.insert(0, str(WORKSHOP))
import ee_quest  # noqa: E402


def check(pack):
    errors = list(ee_quest.validate(pack).errors)
    m = pack['maps'][0]
    rows = m['rows']
    expected = {'A': ('B', 1, 0), 'B': ('A', -1, 0),
                'C': ('D', 1, 0), 'D': ('C', -1, 0)}
    for y, row in enumerate(rows):
        for x, ch in enumerate(row):
            if ch not in expected:
                continue
            other, dx, dy = expected[ch]
            ny = y + (1 if ch in 'AB' else -1)
            if not (0 <= x + dx < m['width'] and 0 <= ny < m['height'] and
                    rows[y][x + dx] == other and
                    rows[ny][x] == {'A': 'C', 'B': 'D', 'C': 'A', 'D': 'B'}[ch]):
                errors.append('arbre incomplet en (%d,%d)' % (x, y))
    for key, value in {'cap_alignment': 'flag:0x0110', 'cap_base': 'flag:0x0111'}.items():
        if pack['state']['flags'].get(key) != value:
            errors.append('clé inattendue : ' + key)
    if pack['state']['vars'] != {'inspections': 'var:0x0102'} or len(pack['state']['flags']) != 2:
        errors.append('état réservé inattendu')
    return errors


if __name__ == '__main__':
    problems = check(json.loads((HERE / 'pack.json').read_text(encoding='utf-8')))
    if problems:
        print('\n'.join(problems))
        sys.exit(1)
    print('PASS : état réservé, arbre complet et validation structurelle ; sans arbre moteur')
