#!/usr/bin/env python3
"""Contrôles structurels des propositions ; ne certifie pas la légalité Gen III."""
import argparse
import json
from pathlib import Path
from act2_tiers import tiers

ROOT = Path(__file__).parent
SPECIES_TYPES = json.loads((ROOT / 'species_types.json').read_text(encoding='utf-8'))
ITEMS = {'ORAN_BERRY', 'SITRUS_BERRY', 'PECHA_BERRY', 'CHERI_BERRY', 'CHESTO_BERRY', 'PERSIM_BERRY'}


def check_party(trainer, tier, ranges):
    errors = []
    coverage = set()
    seen = set()
    party = trainer.get('party', [])
    if not isinstance(party, list) or not 1 <= len(party) <= 6:
        return ['équipe : taille invalide'], coverage
    for mon in party:
        species = mon.get('species')
        if type(species) is not int or not 1 <= species <= 386:
            errors.append('espèce hors 1..386')
        elif species in seen:
            errors.append(f'espèce répétée : {species}')
        else:
            seen.add(species)
        known_types = SPECIES_TYPES.get(str(species))
        if not known_types or mon.get('types') != known_types:
            errors.append(f'types absents ou incohérents : {species}')
        else:
            coverage.update(known_types)
        moves = mon.get('moves')
        if not isinstance(moves, list) or not 1 <= len(moves) <= 4 or any(not isinstance(m, str) or not m for m in moves):
            errors.append(f'capacités invalides : {species}')
        elif len(set(moves)) != len(moves):
            errors.append(f'capacités répétées : {species}')
        if mon.get('item') not in ITEMS:
            errors.append(f'objet non reconnu : {species}')
        lv = mon.get('level', {})
        if not isinstance(lv, dict) or lv.get('tier') != tier or type(lv.get('position')) is not int or tier not in ranges:
            errors.append(f'palier invalide : {species}')
        else:
            lo, hi = ranges[tier]
            width = 4 if tier == 'league' else 2
            position = lv['position']
            if not 0 <= position <= width:
                errors.append(f'niveau hors palier : {species}')
            else:
                actual = lo + (position * (hi - lo) + width // 2) // width
                if not 1 <= actual <= 100:
                    errors.append(f'niveau hors palier : {species}')
        if mon.get('nature') != 'HARDY' or mon.get('iv') != 15 or mon.get('ev') != 0 or mon.get('ability') != 'auto_gen3':
            errors.append(f'profil non reconnu : {species}')
    return errors, coverage


def validate(root=ROOT, reference=60):
    ranges = tiers([reference] * 6)['tiers']
    errors, reports = [], []
    gyms = json.loads((root / 'gyms.json').read_text(encoding='utf-8'))['data']
    league = json.loads((root / 'league2.json').read_text(encoding='utf-8'))['data']
    rematches = json.loads((root / 'rematches.json').read_text(encoding='utf-8'))['data']
    if len(gyms) != 8 or len({g['badge_mastery'] for g in gyms}) != 8:
        errors.append('huit arènes et badges distincts requis')
    entries = []
    for i, gym in enumerate(gyms, 1):
        if gym['phase'] != i or not 4 <= len(gym['trainers']) <= 6:
            errors.append(f'arène {i} : phase ou nombre de dresseurs invalide')
        entries.extend((t, 'gym'+str(i)) for t in [gym['champion']] + gym['trainers'])
    if len(league) != 6:
        errors.append('Conseil 4, Marc et finale attendus')
    entries.extend((t, 'league') for t in league)
    entries.extend((t, 'gym'+str(t['phase'])) for t in rematches)
    ids = set()
    for trainer, tier in entries:
        tid = trainer['id']
        if tid in ids:
            errors.append(f'identifiant répété : {tid}')
        ids.add(tid)
        found, coverage = check_party(trainer, tier, ranges)
        errors.extend(f'{tid}: {e}' for e in found)
        reports.append({'id': tid, 'types_species': sorted(coverage)})
    return errors, reports


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--reference', type=int, default=60)
    args = parser.parse_args()
    try:
        errors, reports = validate(reference=args.reference)
    except (ValueError, KeyError, TypeError, OSError, json.JSONDecodeError) as exc:
        parser.exit(2, f'Erreur de données : {exc}\n')
    print(json.dumps({'status': 'FAIL' if errors else 'STRUCTURE_ONLY', 'teams': len(reports), 'errors': errors, 'coverage': reports,
                      'not_measured': ['apprentissage et niveau des capacités', 'talents par espèce', 'provenance et compatibilité PKHeX', 'efficacité des capacités et couverture offensive', 'équilibrage en jeu']}, ensure_ascii=False, indent=2))
    return bool(errors)

if __name__ == '__main__':
    raise SystemExit(main())
