#!/usr/bin/env python3
"""Contrôles structurels locaux ; ne remplace ni l'arbre ni une revue en jeu."""
import itertools
import sys
from pathlib import Path

WORKSHOP = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(WORKSHOP))
import ee_pack
import ee_quest


def check():
    p = ee_pack.load(Path(__file__).with_name('pack.json'))
    errors = ee_quest.validate(p).errors
    if errors:
        raise AssertionError(errors)
    names = ee_quest.Names(p)
    gallery = p['maps'][1]
    signs = {s['id']: s for s in gallery['signs']}
    for order in itertools.permutations(('pierre', 'bride', 'rigole')):
        state = ee_quest.State()
        for item in order:
            state = ee_quest.run(signs[item + '_inspection']['script'], state, p, names)[0]
        assert all(state.flag(item) for item in order)
    return p


if __name__ == '__main__':
    check()
    print('PASS : structure et six ordres d’inspection')
