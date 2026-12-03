#!/usr/bin/env python3
"""Contrôle structurel de l'inventaire Acte II, sans valider la légalité."""
import argparse
import csv
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_MATRIX = ROOT / 'docs/act2/ecosystem/species_matrix_act2.csv'
DEFAULT_REFERENCE = ROOT / 'tools/qualification/species_matrix.csv'
REQUIRED = {'national_dex', 'species_id', 'source_emerald_methode',
            'source_emerald_lieux_niveaux', 'source_emerald_niveaux', 'source_emerald_prerequis',
            'origine_langue_rng', 'evolution', 'autres_sources_gen3',
            'statut', 'phase', 'zone', 'periode', 'proposition_type',
            'proposition', 'blocage', 'preuve'}
STATUSES = {'démontré', 'à démontrer', 'exception à soumettre'}
KINDS = {'acces_vanilla', 'evolution', 'exception'}
# Liste de signaux explicites, volontairement limitée : pas une analyse sémantique.
FORBIDDEN = (r'\bmodifi(?:er|cation|e)\s+(?:le\s+)?pid\b',
             r'\b(?:falsifier|forger|maquiller)\s+(?:la\s+)?provenance\b',
             r'\bevolution\s+(?:par\s+)?niveau\s*40\b',
             r'\bretour\s+(?:du\s+)?pokemon\s+donne\b',
             r'\brencontre\s+gen\s*iv\b')

def norm(value):
    return ''.join(c for c in unicodedata.normalize('NFKD', value.lower())
                   if not unicodedata.combining(c))

def read_csv(path):
    with open(path, encoding='utf-8-sig', newline='') as f:
        reader = csv.DictReader(f, strict=True)
        fields = reader.fieldnames or []
        rows = list(reader)
    return fields, rows

def check(matrix, reference):
    errors = []
    try:
        fields, rows = read_csv(matrix)
        _, expected = read_csv(reference)
    except (OSError, UnicodeError, csv.Error) as exc:
        return [f'lecture impossible : {exc}']
    missing = REQUIRED - set(fields)
    if missing:
        return ['colonnes absentes : ' + ', '.join(sorted(missing))]
    if len(fields) != len(set(fields)):
        errors.append('colonnes dupliquées')
    if len(rows) != 386:
        errors.append(f'nombre de lignes : {len(rows)}, attendu 386')
    if len(expected) != 386:
        errors.append('référence : nombre de lignes différent de 386')
    expected_ids = {(r.get('national_dex'), r.get('species_id')) for r in expected}
    seen = set()
    for number, row in enumerate(rows, 2):
        label = f'ligne {number}'
        if None in row:
            errors.append(f'{label} : colonnes supplémentaires')
        empty = sorted(k for k in REQUIRED if not (row.get(k) or '').strip())
        if empty:
            errors.append(f'{label} : champs vides : {", ".join(empty)}')
        pair = (row.get('national_dex'), row.get('species_id'))
        if pair in seen:
            errors.append(f'{label} : espèce dupliquée {pair}')
        seen.add(pair)
        if pair not in expected_ids:
            errors.append(f'{label} : identité hors référence {pair}')
        if row.get('statut') not in STATUSES:
            errors.append(f'{label} : statut invalide')
        if row.get('proposition_type') not in KINDS:
            errors.append(f'{label} : méthode non autorisée')
        if (row.get('statut') == 'exception à soumettre') != (row.get('proposition_type') == 'exception'):
            errors.append(f'{label} : statut et exception incohérents')
        text = norm(row.get('proposition') or '')
        if any(re.search(pattern, text) for pattern in FORBIDDEN):
            errors.append(f'{label} : méthode interdite détectée')
    if seen != expected_ids:
        errors.append(f'identités manquantes : {len(expected_ids - seen)}')
    return errors

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('matrix', nargs='?', type=Path, default=DEFAULT_MATRIX)
    parser.add_argument('--reference', type=Path, default=DEFAULT_REFERENCE)
    args = parser.parse_args()
    errors = check(args.matrix, args.reference)
    if errors:
        print('\n'.join(errors), file=sys.stderr)
        print(f'FAIL : {len(errors)} erreur(s)', file=sys.stderr)
        return 1
    print('PASS structurel : 386 identités, champs et types contrôlés ; légalité non vérifiée')
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
