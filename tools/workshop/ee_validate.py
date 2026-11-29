#!/usr/bin/env python3
"""Validate a synthetic workshop manifest; never emits game data."""
import argparse
import json
import sys
from collections import deque
from pathlib import Path

ACTS = ('I', 'II', 'III')
# Virtual registry IDs only. They must never be written to the game/save.
RANGES = {'flags': (1000000, 1099999), 'vars': (1100000, 1199999),
          'trainers': (1200000, 1299999), 'texts': (1300000, 1399999)}

class Invalid(ValueError):
    pass

def pairs_unique(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise Invalid(f'clé JSON dupliquée : {key}')
        obj[key] = value
    return obj

def fail(message):
    raise Invalid(message)

def obj(value, where):
    if not isinstance(value, dict):
        fail(f'{where} : objet attendu')
    return value

def arr(value, where, nonempty=False):
    if not isinstance(value, list) or (nonempty and not value):
        fail(f'{where} : liste {"non vide " if nonempty else ""}attendue')
    return value

def integer(value, lo, hi, where):
    if type(value) is not int or not lo <= value <= hi:
        fail(f'{where} : entier attendu dans [{lo}, {hi}]')
    return value

def string(value, where):
    if not isinstance(value, str) or not value.strip():
        fail(f'{where} : chaîne non vide attendue')
    return value

def unique(items, where):
    if len(items) != len(set(items)):
        fail(f'{where} : identifiant dupliqué')

def reach(start, graph):
    found = set(start)
    queue = deque(start)
    while queue:
        for target in graph[queue.popleft()]:
            if target not in found:
                found.add(target)
                queue.append(target)
    return found

def validate(data):
    obj(data, 'racine')
    if data.get('schema') != 1 or type(data.get('schema')) is not int:
        fail('schema : version 1 attendue')
    registry = obj(data.get('registry'), 'registry')
    for kind, (lo, hi) in RANGES.items():
        ids = arr(registry.get(kind), f'registry.{kind}')
        for ident in ids:
            integer(ident, lo, hi, f'registry.{kind}')
        unique(ids, f'registry.{kind}')
    maps = arr(data.get('maps'), 'maps', True)
    names, positions = [], []
    for m in maps:
        obj(m, 'map')
        names.append(string(m.get('id'), 'map.id'))
        # Virtual group+number; deliberately outside engine representation.
        group = integer(m.get('group'), 1000, 1999, 'map.group')
        num = integer(m.get('num'), 0, 999, 'map.num')
        positions.append((group, num))
    unique(names, 'map.id')
    unique(positions, 'map group/num')
    nodes = set(names)
    acts = obj(data.get('acts'), 'acts')
    if set(acts) != set(ACTS):
        fail('acts : les trois actes I, II et III sont obligatoires')
    for act in ACTS:
        state = obj(acts[act], f'acts.{act}')
        start = string(state.get('start'), f'{act}.start')
        safe = arr(state.get('safe'), f'{act}.safe', True)
        goals = arr(state.get('goals'), f'{act}.goals', True)
        for field, values in [('safe', safe), ('goals', goals)]:
            for value in values:
                string(value, f'{act}.{field}')
            unique(values, f'{act}.{field}')
        if not ({start} | set(safe) | set(goals)) <= nodes:
            fail(f'{act} : carte inconnue dans start, safe ou goals')
        edges = arr(state.get('connections'), f'{act}.connections')
        graph = {node: set() for node in nodes}
        reverse = {node: set() for node in nodes}
        seen = set()
        for edge in edges:
            obj(edge, f'{act}.connection')
            src = string(edge.get('from'), f'{act}.from')
            dst = string(edge.get('to'), f'{act}.to')
            if src not in nodes or dst not in nodes:
                fail(f'{act} : connexion vers carte inconnue : {src} -> {dst}')
            if (src, dst) in seen:
                fail(f'{act} : connexion dupliquée : {src} -> {dst}')
            seen.add((src, dst))
            graph[src].add(dst)
            reverse[dst].add(src)
        reached = reach([start], graph)
        missing = set(goals) - reached
        if missing:
            fail(f'{act} : objectifs inaccessibles : {", ".join(sorted(missing))}')
        trapped = reached - reach(safe, reverse)
        if trapped:
            fail(f'{act} : softlock possible, aucune sortie sûre depuis : {", ".join(sorted(trapped))}')
    return 'PASS : manifeste valide ; graphes statiques I/II/III vérifiés'

def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('manifest', type=Path)
    args = parser.parse_args(argv)
    try:
        with args.manifest.open(encoding='utf-8') as f:
            data = json.load(f, object_pairs_hook=pairs_unique)
        print(validate(data))
        return 0
    except (Invalid, OSError, UnicodeError, json.JSONDecodeError) as exc:
        print(f'FAIL : {exc}', file=sys.stderr)
        return 1

if __name__ == '__main__':
    sys.exit(main())
