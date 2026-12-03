#!/usr/bin/env python3
"""Contrôles structurels et preuves Gen III partielles, sans certification de légalité."""
import argparse
import json
import os
import re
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
        if mon.get('nature') != 'HARDY' or mon.get('iv') != 15 or mon.get('ev') != 0 or not isinstance(mon.get('ability'), str) or not mon['ability'] or mon['ability'] == 'auto_gen3':
            errors.append(f'profil non reconnu : {species}')
    return errors, coverage


def load_evidence(tree):
    """Lit les sources sur place ; les identifiants nationaux viennent du fichier local ordonné."""
    tree = Path(tree)
    base = tree / 'src/data/pokemon'
    names_path = ROOT.parents[3] / 'tools/locales/pt_br/src/data/pokemon/pokedex_entries.h.txt'
    names = re.findall(r'^\[NATIONAL_DEX_([A-Z0-9_]+)\]', names_path.read_text(encoding='utf-8'), re.M)
    if len(names) != 387 or (names[1], names[251], names[252], names[386]) != ('BULBASAUR', 'CELEBI', 'TREECKO', 'DEOXYS'):
        raise ValueError('index national local invalide')
    text = (base / 'species_info.h').read_text(encoding='utf-8')
    blocks = dict(re.findall(r'\[SPECIES_([A-Z0-9_]+)\]\s*=\s*\{(.*?)\n    \},', text, re.S))
    abilities = {}
    for number, name in enumerate(names[1:], 1):
        match = re.search(r'\.abilities\s*=\s*\{([^}]+)\}', blocks.get(name, ''))
        if match:
            abilities[number] = set(re.findall(r'ABILITY_([A-Z0-9_]+)', match.group(1))) - {'NONE'}
    pointers = dict(re.findall(r'\[SPECIES_([A-Z0-9_]+)\]\s*=\s*(s\w+LevelUpLearnset)', (base / 'level_up_learnset_pointers.h').read_text(encoding='utf-8')))
    learnsets = dict(re.findall(r'static const u16 (s\w+LevelUpLearnset)\[\] = \{(.*?)\};', (base / 'level_up_learnsets.h').read_text(encoding='utf-8'), re.S))
    moves = {}
    for number, name in enumerate(names[1:], 1):
        block = learnsets.get(pointers.get(name, ''))
        if block is not None:
            moves[number] = [(int(level), move) for level, move in re.findall(r'LEVEL_UP_MOVE\(\s*(\d+)\s*,\s*MOVE_([A-Z0-9_]+)\s*\)', block)]
    return abilities, moves


def move_id(move):
    return re.sub(r'[^A-Z0-9]+', '_', move.upper()).strip('_')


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


def audit_evidence(root, reference, tree):
    abilities, moves = load_evidence(tree)
    ranges = tiers([reference] * 6)['tiers']
    counts = {'slots': 0, 'ability_verified': 0, 'level_move_verified': 0,
              'move_not_proven': 0, 'fully_verified': 0, 'not_fully_verifiable': 0}
    errors, unknown = [], []
    for filename in ('gyms.json', 'league2.json', 'rematches.json'):
        data = json.loads((root / filename).read_text(encoding='utf-8'))['data']
        for entry in data:
            teams = [entry['champion']] + entry['trainers'] if filename == 'gyms.json' else [entry]
            for team in teams:
                for index, mon in enumerate(team['party'], 1):
                    counts['slots'] += 1
                    label = f"{team['id']}:{index}"
                    species = mon['species']
                    allowed = abilities.get(species)
                    if allowed is None:
                        unknown.append(f'{label}: talent sans source')
                    elif mon['ability'] not in allowed:
                        errors.append(f"{label}: talent {mon['ability']} incompatible avec {species}")
                    else:
                        counts['ability_verified'] += 1
                    lv = mon['level']
                    lo, hi = ranges[lv['tier']]
                    width = 4 if lv['tier'] == 'league' else 2
                    level = lo + (lv['position'] * (hi - lo) + width // 2) // width
                    for move in mon['moves']:
                        known = moves.get(species, [])
                        if any(name == move_id(move) and learned <= level for learned, name in known):
                            counts['level_move_verified'] += 1
                        else:
                            counts['move_not_proven'] += 1
                            unknown.append(f'{label}: {move} non prouvé par niveau à {level} ; autres voies non vérifiées')
                    # Évolutions, héritage pré-évolution et combinaisons nécessitent d'autres tables.
                    counts['not_fully_verifiable'] += 1
    return counts, errors, unknown


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--reference', type=int, default=60)
    parser.add_argument('--tree', default=os.environ.get('EE_GEN3_TREE'), help='arbre Gen III en lecture seule')
    args = parser.parse_args()
    try:
        errors, reports = validate(reference=args.reference)
    except (ValueError, KeyError, TypeError, OSError, json.JSONDecodeError) as exc:
        parser.exit(2, f'Erreur de données : {exc}\n')
    counts, unknown = None, []
    if args.tree and not errors:
        try:
            counts, evidence_errors, unknown = audit_evidence(ROOT, args.reference, args.tree)
            errors.extend(evidence_errors)
        except (ValueError, KeyError, TypeError, OSError) as exc:
            parser.exit(2, f'Sources Gen III indisponibles ou invalides : {exc}\n')
    print(json.dumps({'status': 'FAIL' if errors else 'PARTIAL' if counts else 'STRUCTURE_ONLY', 'teams': len(reports), 'errors': errors, 'evidence': counts, 'unproven': unknown, 'coverage': reports,
                      'not_measured': ['CT/CS, tuteurs et reproduction', 'évolutions et combinaisons de capacités', 'provenance et compatibilité PKHeX', 'efficacité des capacités et couverture offensive', 'équilibrage en jeu']}, ensure_ascii=False, indent=2))
    return bool(errors)

if __name__ == '__main__':
    raise SystemExit(main())
