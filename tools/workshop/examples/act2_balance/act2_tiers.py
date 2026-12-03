#!/usr/bin/env python3
"""Paliers figés à l'acceptation ; aucune dépendance externe."""
import argparse
import json
from pathlib import Path

SPEC = json.loads((Path(__file__).parent / 'level_tiers.json').read_text(encoding='utf-8'))


def tiers(levels):
    if not 1 <= len(levels) <= 6 or any(type(n) is not int or not 1 <= n <= 100 for n in levels):
        raise ValueError('équipe : 1 à 6 niveaux entiers compris entre 1 et 100')
    raw = sorted(levels)[(len(levels) - 1) // 2]
    ref = max(40, min(92, raw))
    # Compression uniquement si le dernier écart dépasserait 100.
    numerator = min(32, 100 - ref)
    def level(offset):
        return ref + (offset * numerator + 16) // 32
    return {'raw_reference': raw, 'reference': ref, 'party_size': len(levels),
            'warnings': (['équipe incomplète : difficulté à évaluer en jeu'] if len(levels) < 6 else []) +
                        (['référence bornée'] if raw != ref else []),
            'tiers': {name: [level(lo), level(hi)] for name, lo, hi in SPEC['offsets']}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('levels', type=int, nargs='+')
    args = parser.parse_args()
    try:
        print(json.dumps(tiers(args.levels), ensure_ascii=False, indent=2))
    except ValueError as exc:
        parser.error(str(exc))

if __name__ == '__main__':
    main()
