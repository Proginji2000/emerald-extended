#!/usr/bin/env python3
"""Contrôles du modèle abstrait ; ne certifie pas le graphe moteur G0."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def reachable(graph, act, facts, start=None, flight=False, visited=()):
    nodes = {n['key']: n for n in graph['nodes']}
    seen = {start or graph['start']}
    while True:
        previous = len(seen)
        for edge in graph['edges']:
            if (act in edge['acts'] and edge['source'] in seen
                    and set(edge['requires']) <= facts):
                seen.add(edge['destination'])
        if flight and 'cs_vol' in facts:
            seen.update(k for k in visited if k in nodes and nodes[k]['fly_destination']
                        and k in reachable(graph, act, facts, flight=False))
        if len(seen) == previous:
            return seen


def check(graph):
    errors = []
    nodes = graph['nodes']
    keys = [n['key'] for n in nodes]
    ids = [n['virtual_location_id'] for n in nodes if n['virtual_location_id']]
    edge_ids = [e['id'] for e in graph['edges']]
    if len(keys) != len(set(keys)) or len(ids) != len(set(ids)) or len(edge_ids) != len(set(edge_ids)):
        errors.append('identifiants dupliqués')
    for node in nodes:
        if node['kind'] == 'extended':
            try:
                value = int(node['virtual_location_id'].split(':0x')[1], 16)
                if not 0x100 <= value <= 0x7ff:
                    raise ValueError()
            except (ValueError, IndexError, AttributeError):
                errors.append('ID virtuel hors registre : ' + node['key'])
            if node['states'] != {'I': 'absent', 'II': 'extended'}:
                errors.append('états incorrects : ' + node['key'])
            if node['fly_destination']:
                errors.append('Vol directement vers une zone de mission : ' + node['key'])
    for e in graph['edges']:
        if e['source'] not in keys or e['destination'] not in keys:
            errors.append('arête vers un nœud inconnu : ' + e['id'])
        if e['mode'] not in {'terre', 'mer', 'vol', 'script'}:
            errors.append('mode inconnu : ' + e['id'])
        if e['origin'] == 'extended' and 'I' in e['acts']:
            errors.append('modification Extended en acte I : ' + e['id'])
        if e['mode'] == 'vol':
            errors.append('Vol explicite interdit : règle dynamique obligatoire')
    if errors:
        return errors
    facts = {r for e in graph['edges'] for r in e['requires']} | {'cs_vol'}
    for act in ('I', 'II'):
        seen = reachable(graph, act, facts)
        required = {n['key'] for n in nodes if n['states'][act] != 'absent'}
        if required - seen:
            errors.append(f'{act} inatteignables : {sorted(required - seen)}')
    # Vérifie chaque sortie Extended sans conserver aucun prérequis consommable ou scénaristique.
    for n in nodes:
        if n['kind'] == 'extended':
            seen = reachable(graph, 'II', set(), n['key'])
            if not any(x['key'] in seen and x['kind'] == 'vanilla' for x in nodes):
                errors.append('aucun retour gratuit vers le réseau vanilla : ' + n['key'])
    for milestone in graph['milestones']:
        for requirement in milestone['requires']:
            if milestone['place'] in reachable(graph, 'II', facts - {requirement}):
                errors.append('garde de mission contournable : ' + str(milestone['phase']) + ' / ' + requirement)
        assumed = facts - {milestone['produces']}
        before = reachable(graph, 'II', assumed)
        with_flight = reachable(graph, 'II', assumed, flight=True, visited=keys)
        if with_flight - before:
            errors.append('Vol contourne une garde : ' + str(milestone['phase']))
    # Contrats de progression : la garde de remise ne ferme pas le lieu d'enquête.
    milestones = {m['phase']: m for m in graph['milestones']}
    m5 = milestones[5]
    if 'badge_4' not in m5.get('award_requires', []):
        errors.append('remise M5 sans garde M4')
    if 'relais' not in reachable(graph, 'II', facts - {'badge_4'}):
        errors.append('enquête M5 inaccessible sans M4')
    if 'mission_aurore' not in reachable(graph, 'II', facts - {'vanilla_acces_aurore'}):
        errors.append('preuve principale Aurore dépend de l’île')
    if 'anse' not in reachable(graph, 'II', facts - {'cs_surf'}):
        errors.append('enquête C2 inaccessible sans Surf')
    contract = graph['vanilla_contract']
    if not contract.get('act_I', '').startswith('G0(v) inchangé'):
        errors.append('contrat G0 acte I absent')
    return errors


def main():
    graph = json.loads((HERE / 'world_graph.json').read_text(encoding='utf-8'))
    errors = check(graph)
    for error in errors:
        print('FAIL:', error)
    if not errors:
        print('PASS : contrôles du modèle abstrait')
    print('NOT MEASURED : exhaustivité G0, gardes vanilla, collisions, ancres réelles et parcours en jeu')
    return bool(errors)


if __name__ == '__main__':
    raise SystemExit(main())
