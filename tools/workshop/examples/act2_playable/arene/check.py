#!/usr/bin/env python3
"""Qualification locale de l'arène. Sources du dépôt seulement, aucune ROM.

Le solveur lit les collisions du pack. Les contrôles des sets complètent le
validateur ee-pack/2 actuel, qui ignore ces champs. Aucun label PASS ci-dessous
ne certifie une exécution en jeu ou la légalité des équipes.
"""
import argparse
import copy
import importlib
import itertools
import json
import re
import sys
import unittest
from collections import deque
from pathlib import Path

HERE = Path(__file__).resolve().parent
WORKSHOP = HERE.parents[2]
ROOT = WORKSHOP.parents[1]
sys.path.insert(0, str(WORKSHOP))
ee_pack = importlib.import_module('ee_pack')
ee_quest = importlib.import_module('ee_quest')
ee_tree = importlib.import_module('ee_tree')
ee_apply = importlib.import_module('ee_apply')
PACK_PATH = HERE / 'pack.json'
LOCALE = ROOT / 'tools/locales/pt_br/src/data'


def load():
    return ee_pack.load(PACK_PATH)


def arena(pack):
    return next(m for m in pack['maps'] if m['name'] == 'EeAreneAppui')


def object_by_id(pack, oid):
    return next(o for m in pack['maps'] for k in ('npcs', 'signs')
                for o in m.get(k, []) if o['id'] == oid)


def symbols(path):
    """Existence dans un index local de traduction, pas légalité ni effet natif."""
    return set(re.findall(r'^\[([A-Z0-9_]+)\]', path.read_text(encoding='utf-8'), re.M))


def candidates():
    gym = json.loads((WORKSHOP / 'examples/act2_balance/gyms.json').read_text(encoding='utf-8'))['data'][1]
    return {t['id']: t for t in [gym['champion']] + gym['trainers'][:2]}


def expected_party(trainer):
    dex = re.findall(r'^\[NATIONAL_DEX_([A-Z0-9_]+)\]',
                     (LOCALE / 'pokemon/pokedex_entries.h.txt').read_text(encoding='utf-8'), re.M)
    if len(dex) != 387 or dex[68] != 'MACHAMP' or dex[386] != 'DEOXYS':
        raise ValueError('index national local invalide')
    return [dict(species='SPECIES_' + dex[m['species']],
                 level={'ref_offset': 7 + m['level']['position']},
                 moves=['MOVE_' + re.sub(r'[^A-Z0-9]+', '_', move.upper()) for move in m['moves']],
                 ability='ABILITY_' + m['ability'], item='ITEM_' + m['item'],
                 iv=m['iv'], ev=m['ev'], nature='NATURE_' + m['nature']) for m in trainer['party']]


def validate_teams(pack, tree=None):
    errors = []
    known = {
        'moves': symbols(LOCALE / 'text/move_names.h.txt'),
        'ability': symbols(LOCALE / 'text/abilities.h.txt'),
        'item': symbols(LOCALE / 'items.h.txt'),
    }
    native = ee_tree.all_constants(tree) if tree else None
    source = candidates()
    trainers = pack.get('battle_trainers', [])
    if len(trainers) != 3 or {t['id'] for t in trainers} != set(source):
        errors.append('équipes : champion_2, gym2_t1 et gym2_t2 requis, sans doublon')
    for trainer in trainers:
        tid = trainer['id']
        if tid not in source:
            continue
        if trainer.get('party') != expected_party(source[tid]):
            errors.append(tid + ' : écart aux candidats (espèces, niveaux ou profil riche)')
        for i, mon in enumerate(trainer.get('party', [])):
            at = '%s:%d' % (tid, i + 1)
            moves = mon.get('moves', [])
            if not isinstance(moves, list) or not 1 <= len(moves) <= 4 or len(set(moves)) != len(moves):
                errors.append(at + ' : 1..4 attaques distinctes requises')
            for field, names in known.items():
                values = moves if field == 'moves' else [mon.get(field)]
                for name in values:
                    if name not in names:
                        errors.append('%s : %s non reconnu : %s' % (at, field, name))
                    if native is not None and name not in native:
                        errors.append('%s : %s absent de l’arbre : %s' % (at, field, name))
            if native is not None and mon.get('species') not in native:
                errors.append(at + ' : espèce absente de l’arbre')
    return errors


def validate_primitives(pack):
    catalogue = json.loads((WORKSHOP / 'data/primitives_catalog.json').read_text(encoding='utf-8'))
    known = {p['id']: p for p in catalogue['primitives']}
    reference = ee_pack.load(WORKSHOP / 'examples/passage/pack_v2.json')
    configurations = {
        (m['primary'], m['secondary'], t['metatile'], t['collision'], t['elevation'])
        for m in reference['maps'] for t in m['legend'].values()
    }
    errors = []
    for primitive in ('commande_script', 'objet_script', 'tuiles_conditionnelles',
                      'flags_reserves', 'vars_reservees'):
        if known.get(primitive, {}).get('statut') != 'verified':
            errors.append('primitive de script non vérifiée : ' + primitive)
    for m in pack['maps']:
        peers = [r for r in reference['maps']
                 if (r['primary'], r['secondary']) == (m['primary'], m['secondary'])]
        for field in ('map_type', 'weather', 'music'):
            if m[field] not in {r[field] for r in peers}:
                errors.append('%s : %s sans exemple dans cette paire de tilesets' % (m['name'], field))
        for ch, t in m['legend'].items():
            if known.get(t.get('primitive'), {}).get('statut') != 'verified':
                errors.append('%s/%s : primitive non vérifiée' % (m['name'], ch))
            signature = (m['primary'], m['secondary'], t['metatile'], t['collision'], t['elevation'])
            if signature not in configurations:
                errors.append('%s/%s : configuration sans exemple vérifié' % (m['name'], ch))
        metatiles = {t['metatile'] for t in m['legend'].values()}
        if not set(m['border']) <= metatiles:
            errors.append(m['name'] + ' : bordure hors primitives utilisées')
    return errors


def flood(m, start, bounds=None, blocked=()):
    """Graphe de collisions 4-voisins ; plateaux de même élévation dans les parcours."""
    x0, y0, x1, y1 = bounds or (0, 0, m['width'] - 1, m['height'] - 1)
    blocked = set(blocked)

    def open_tile(p):
        x, y = p
        return (x0 <= x <= x1 and y0 <= y <= y1 and p not in blocked
                and m['legend'][m['rows'][y][x]]['collision'] == 0)
    if not open_tile(tuple(start)):
        return set()
    seen, queue = {tuple(start)}, deque([tuple(start)])
    while queue:
        x, y = queue.popleft()
        for dx, dy in ee_pack.DIRS.values():
            p = (x + dx, y + dy)
            if p not in seen and open_tile(p):
                seen.add(p)
                queue.append(p)
    return seen


def solve(pack):
    """Dérive les deux issues de chaque parcours depuis rows + legend, sans texte PNJ."""
    m = arena(pack)
    report = {}
    for name, lane in pack['arena_contract']['lanes'].items():
        reached = flood(m, lane['entry'], lane['bounds'])
        report[name] = {end: tuple(lane[end]) in reached for end in ('north', 'side')}
    return report, {name for name, exits in report.items() if all(exits.values())}


def validate_local(pack, tree=None):
    errors = list(ee_pack.validate(copy.deepcopy(pack)).errors)
    errors += validate_primitives(pack) + validate_teams(pack, tree)
    flags = list(pack['state']['flags'].values())
    variables = list(pack['state']['vars'].values())
    if len(set(flags)) != len(flags) or any(f not in {'flag:0x%04X' % i for i in range(0x130, 0x140)} for f in flags):
        errors.append('flags : collision ou clé hors 0x0130..0x013F')
    if set(variables) != {'var:0x0106', 'var:0x0004'}:
        errors.append('variables : journal 0x0106 + référence commune 0x0004 seulement')
    for where, _, _, actions in ee_quest.iter_scripts(pack):
        for action in walk_actions(actions):
            for key in ('setvar', 'addvar'):
                if key in action and action[key][0] != 'step':
                    errors.append(where + ' : écriture hors variable locale')
            if 'difficulty_freeze' in action:
                errors.append(where + ' : la référence commune doit rester en lecture seule')
    _, solution = solve(pack)
    if solution != {'Q'}:
        errors.append('géométrie : solution non unique Q : ' + repr(sorted(solution)))
    for key, pages in pack['dialogues'].items():
        for page in pages:
            if len(page) != 2:
                errors.append(key + ' : deux lignes par page requises')
            for line in page:
                if not line or len(line) * 8 > 216:
                    errors.append(key + ' : borne prudente de 216 px dépassée')
    if tree:
        rep = ee_pack.Report()
        ee_pack.check_texts(pack, tree, rep)
        errors += rep.errors
    return errors


def walk_actions(actions):
    for action in actions:
        yield action
        for value in action.values():
            if isinstance(value, dict):
                for k in ('then', 'else', 'yes', 'no', 'after', 'already'):
                    yield from walk_actions(value.get(k, []))


def paths(pack, actions, state, lost=False):
    """Modèle borné des interactions, avec défaite qui termine le script.

    Ce modèle explicite le contrat de trainerbattle_single ; il ne remplace
    pas une mesure de la défaite et de la sauvegarde dans le moteur.
    """
    states = [(state.copy(), lost)]
    names = ee_quest.Names(pack)
    for action in actions:
        out = []
        for state, halted in states:
            if halted:
                out.append((state, True))
                continue
            key, value = next(iter(action.items()))
            if key == 'if':
                branch = value.get('then', []) if ee_quest.eval_cond(value['cond'], state, names) else value.get('else', [])
                out += paths(pack, branch, state)
            elif key == 'ask':
                for branch in ('yes', 'no'):
                    out += paths(pack, value.get(branch, []), state)
            elif key == 'call':
                out += paths(pack, pack['scripts'][value], state)
            elif key == 'battle':
                loss = state.copy()
                loss.events.append(('loss', value['trainer']))
                out.append((loss, True))
                victory = state.copy()
                victory.events.append(('win', value['trainer']))
                out += paths(pack, value.get('after', []), victory)
            elif key == 'stop':
                out.append((state, True))
            else:
                out += [(s, False) for s in ee_quest.run([action], state, pack, names)]
        states = out
    return states


def generated_party(pack, trainer):
    t = copy.deepcopy(trainer)
    t['_pack'] = pack['id']
    for mon in t['party']:
        mon['level'] = ee_quest.RELATIVE_LEVEL_BASE + mon['level']['ref_offset']
    charmap = {c: bytes([ord(c)]) for c in t['name']}
    party, _ = ee_apply.trainer_struct(t, 'TRAINER_PROBE', charmap)
    return party


def generated_probe(pack):
    """Inspecte le C produit en mémoire. Aucun apply, aucun arbre écrit."""
    missing, ivs = set(), set()
    for trainer in pack['battle_trainers']:
        party = generated_party(pack, trainer)
        for mon in trainer['party']:
            for field in ('moves', 'ability', 'item'):
                values = mon[field] if field == 'moves' else [mon[field]]
                if any(value not in party for value in values):
                    missing.add(field)
        ivs.update(re.findall(r'\.iv\s*=\s*(\d+)', party))
    return sorted(missing), sorted(ivs)


class ArenaChecks(unittest.TestCase):
    def setUp(self):
        self.pack = load()

    def test_pack_and_verified_primitives(self):
        self.assertEqual(validate_local(self.pack), [])
        p = copy.deepcopy(self.pack)
        arena(p)['legend']['#']['primitive'] = 'cordage'
        self.assertTrue(validate_primitives(p))

    def test_every_move_ability_and_item_is_recognized_and_invalid_value_rejected(self):
        self.assertEqual(validate_teams(self.pack), [])
        for ti, trainer in enumerate(self.pack['battle_trainers']):
            for mi, mon in enumerate(trainer['party']):
                fields = [('moves', i) for i in range(len(mon['moves']))] + [('ability', None), ('item', None)]
                for field, index in fields:
                    with self.subTest(trainer=trainer['id'], mon=mi, field=field, index=index):
                        p = copy.deepcopy(self.pack)
                        target = p['battle_trainers'][ti]['party'][mi]
                        if index is None:
                            target[field] = 'UNKNOWN_ARENA_SENTINEL'
                        else:
                            target[field][index] = 'UNKNOWN_ARENA_SENTINEL'
                        self.assertTrue(any('non reconnu' in e for e in validate_teams(p)))

    def test_relative_levels_and_species_match_candidates(self):
        for trainer in self.pack['battle_trainers']:
            self.assertEqual(trainer['party'], expected_party(candidates()[trainer['id']]))
            self.assertEqual([min(100, 60 + m['level']['ref_offset']) for m in trainer['party']],
                             [67, 68] if trainer['id'] != 'champion_2' else [67, 67, 67, 67, 67, 69])
            emitted = generated_party(self.pack, trainer)
            self.assertEqual(re.findall(r'\.species\s*=\s*(SPECIES_[A-Z0-9_]+)', emitted),
                             [m['species'] for m in trainer['party']])
            self.assertEqual([int(n) for n in re.findall(r'\.lvl\s*=\s*(\d+)', emitted)],
                             [ee_quest.RELATIVE_LEVEL_BASE + m['level']['ref_offset'] for m in trainer['party']])

    def test_solver_uses_material_collisions_and_no_npc(self):
        report, possible = solve(self.pack)
        self.assertEqual(report, {'P': {'north': True, 'side': False}, 'Q': {'north': True, 'side': True}})
        self.assertEqual(possible, {'Q'})
        p = copy.deepcopy(self.pack)
        arena(p)['npcs'] = []
        self.assertEqual(solve(p), (report, possible))
        for x, y, tile in ((11, 17, '.'), (23, 13, '#')):
            p = copy.deepcopy(self.pack)
            row = list(arena(p)['rows'][y])
            row[x] = tile
            arena(p)['rows'][y] = ''.join(row)
            self.assertNotEqual(solve(p)[1], {'Q'})

    def test_missing_observations_and_wrong_choice_never_open(self):
        for north, side in itertools.product((False, True), repeat=2):
            for control in ('select_p', 'select_q'):
                st = ee_quest.State({'obs_north': north, 'obs_side': side})
                results = ee_quest.run(object_by_id(self.pack, control)['script'], st,
                                       self.pack, ee_quest.Names(self.pack))
                self.assertEqual(any(s.flag('trial_complete') for s in results),
                                 north and side and control == 'select_q')
                for s in results:
                    self.assertFalse(any(isinstance(e, tuple) and e[0] == 'reward' for e in s.events))
        # Observations are collected only by inspecting the physical marks.
        for oid, flag in (('north_view', 'obs_north'), ('side_view', 'obs_side')):
            out = ee_quest.run(object_by_id(self.pack, oid)['script'], ee_quest.State(),
                               self.pack, ee_quest.Names(self.pack))
            self.assertTrue(all(s.flag(flag) for s in out))
        for npc in arena(self.pack)['npcs']:
            for action in walk_actions(npc.get('script', [])):
                self.assertNotIn(action.get('set'), ('obs_north', 'obs_side', 'trial_complete'))
        # A later interaction cannot reset the gate or roll the journal back.
        st = ee_quest.State({'trial_complete': True, 'selected_q': True}, {'step': 3})
        for control in ('select_p', 'select_q'):
            for s in ee_quest.run(object_by_id(self.pack, control)['script'], st,
                                  self.pack, ee_quest.Names(self.pack)):
                self.assertTrue(s.flag('trial_complete'))
                self.assertEqual(s.var('step'), 3)

    def test_real_gate_blocks_champion_and_npcs_do_not_block_exits(self):
        m = arena(self.pack)
        blocked = {(n['x'], n['y']) for n in m['npcs']}
        for bits, rows in ee_quest.scenarios(m, ee_quest.Names(self.pack)):
            state_map = dict(m, rows=rows)
            reached = flood(state_map, (15, 25), blocked=blocked)
            self.assertEqual((15, 5) in reached, all(bits))
            for obj in m['signs'] + m['npcs']:
                if obj['id'] == 'bastien' and not all(bits):
                    continue
                neighbours = [(obj['x'] + dx, obj['y'] + dy) for dx, dy in ee_pack.DIRS.values()]
                self.assertTrue(any(p in reached for p in neighbours), obj['id'])
            # Every reached tile has a return in this undirected plateau model.
            for lane in self.pack['arena_contract']['lanes'].values():
                self.assertIn(tuple(lane['entry']), reached)
            # Native elevation model independently confirms terrain return paths.
            terrain, back = ee_quest.reach_z(state_map, [(15, 25)])
            self.assertEqual(terrain, back)

    def test_warps_are_reciprocal_and_compiled(self):
        names = ee_quest.Names(self.pack)
        for m in self.pack['maps']:
            out = ee_quest.map_json_v2(self.pack, m, names)
            self.assertEqual(len(out['warp_events']), 1)
            self.assertEqual(out['warp_events'][0]['dest_warp_id'], '0')
            wp = m['warps'][0]
            destination = next(x for x in self.pack['maps'] if x['name'] == wp['to']['map'])
            back = destination['warps'][0]
            self.assertEqual(back['to'], {'map': m['name'], 'warp': wp['id']})
            # On arrival a neighbouring walkable square permits leaving the warp.
            self.assertGreater(len(flood(m, (wp['x'], wp['y']))), 1)

    def test_duels_are_opt_in_and_reference_is_read_only(self):
        self.assertFalse(any(m.get('trainers') for m in self.pack['maps']))
        for oid in ('noe', 'salome', 'bastien'):
            obj = object_by_id(self.pack, oid)
            for ref in (0, 39, 93, 101):
                st = ee_quest.State({'trial_complete': True}, {'difficulty_ref': ref}, {'FLAG_SYS_GAME_CLEAR': True})
                self.assertFalse(any(e[0] in ('win', 'loss') for s, _ in paths(self.pack, obj['script'], st)
                                     for e in s.events if isinstance(e, tuple)))
            st = ee_quest.State({'trial_complete': True}, {'difficulty_ref': 60}, {'FLAG_SYS_GAME_CLEAR': True})
            outcomes = paths(self.pack, obj['script'], st)
            self.assertTrue(any(not s.flag(oid + '_won') and not halted for s, halted in outcomes))
            self.assertTrue(any(s.flag(oid + '_won') for s, _ in outcomes))
            self.assertTrue(all(s.var('difficulty_ref') == 60 for s, _ in outcomes))
            pre_league = ee_quest.State({'trial_complete': True}, {'difficulty_ref': 60})
            self.assertFalse(any(s.flag(oid + '_won') for s, _ in paths(self.pack, obj['script'], pre_league)))
        st = ee_quest.State(vars_={'difficulty_ref': 60}, world={'FLAG_SYS_GAME_CLEAR': True})
        self.assertFalse(any(s.flag('bastien_won') for s, _ in paths(self.pack, object_by_id(self.pack, 'bastien')['script'], st)))

    def test_defeat_model_preserves_puzzle_and_awards_nothing(self):
        for oid in ('noe', 'salome', 'bastien'):
            st = ee_quest.State({'trial_complete': True, 'selected_q': True}, {'step': 1, 'difficulty_ref': 60}, {'FLAG_SYS_GAME_CLEAR': True})
            loss = [(s, halted) for s, halted in paths(self.pack, object_by_id(self.pack, oid)['script'], st)
                    if any(isinstance(e, tuple) and e[0] == 'loss' for e in s.events)]
            self.assertEqual(len(loss), 1)
            s, halted = loss[0]
            self.assertTrue(halted)
            self.assertTrue(s.flag('trial_complete'))
            self.assertFalse(s.flag(oid + '_won'))
            self.assertFalse(s.flag('mastery_reward'))
            self.assertEqual(s.var('step'), 1)

    def test_champion_reward_unique_and_resume(self):
        obj = object_by_id(self.pack, 'bastien')
        st = ee_quest.State({'trial_complete': True}, {'step': 1, 'difficulty_ref': 60}, {'FLAG_SYS_GAME_CLEAR': True})
        victories = [s for s, _ in paths(self.pack, obj['script'], st) if s.flag('bastien_won')]
        self.assertEqual(len(victories), 1)
        won = victories[0]
        self.assertTrue(won.flag('mastery_reward'))
        self.assertEqual(won.var('step'), 3)
        self.assertEqual(won.events.count(('reward', 'mastery_appui')), 1)
        for _ in range(3):
            won = paths(self.pack, obj['script'], won)[0][0]
        self.assertEqual(won.events.count(('reward', 'mastery_appui')), 1)
        # Simulated serialization between victory and annotation; no new battle.
        saved = json.loads(json.dumps({'flags': {'trial_complete': True, 'bastien_won': True},
                                      'vars_': {'step': 2, 'difficulty_ref': 60}}))
        resumed = paths(self.pack, obj['script'], ee_quest.State(**saved))[0][0]
        self.assertTrue(resumed.flag('mastery_reward'))
        self.assertEqual(resumed.var('step'), 3)
        self.assertFalse(any(e[0] in ('win', 'loss') for e in resumed.events if isinstance(e, tuple)))
        # Directly calling the annotation before victory grants nothing.
        self.assertFalse(any(s.flag('mastery_reward') for s, _ in paths(self.pack, self.pack['scripts']['award'], st)))

    def test_native_script_contains_gate_battles_and_annotation(self):
        names = ee_quest.Names(self.pack)
        ctx = ee_quest.map_ctx(self.pack)
        consts = {t['id']: names.trainer_const(t['id']) for t in self.pack['battle_trainers']}
        code = ee_quest.map_scripts(self.pack, arena(self.pack), names, ctx, consts)
        self.assertIn('setmetatile 15, 9, 529, FALSE', code)
        self.assertIn('special DrawWholeMapView', code)
        for tid, oid in (('champion_2', 'bastien'), ('gym2_t1', 'noe'), ('gym2_t2', 'salome')):
            start = code.index('trainerbattle_single ' + consts[tid])
            self.assertGreater(code.index('setflag ' + names.flag(oid + '_won'), start), start)
        self.assertIn(names.var('difficulty_ref'), code)
        self.assertNotIn('setvar ' + names.var('difficulty_ref'), code)
        self.assertNotIn('FLAG_BADGE02_GET', code)
        self.assertTrue(all(o['trainer_type'] == 'TRAINER_TYPE_NONE'
                            for o in ee_quest.map_json_v2(self.pack, arena(self.pack), names)['object_events']))

    def test_journal_and_two_line_text_bound(self):
        self.assertFalse(any('216 px' in e or 'lignes' in e for e in validate_local(self.pack)))
        for step in range(4):
            st = ee_quest.State(vars_={'step': step})
            out = ee_quest.run(self.pack['scripts']['journal'], st, self.pack, ee_quest.Names(self.pack))
            self.assertEqual(out[0].events[0], ('msg', 'journal_' + str(step)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--tree', type=Path, help='sources préparées, lecture seule ; jamais une ROM')
    args = parser.parse_args()
    pack = load()
    errors = validate_local(pack, args.tree)
    for error in errors:
        print('FAIL : ' + error)
    if errors:
        return 1
    tests = unittest.defaultTestLoader.loadTestsFromTestCase(ArenaChecks)
    result = unittest.TextTestRunner(verbosity=1).run(tests)
    if not result.wasSuccessful():
        return 1
    detail, solution = solve(pack)
    print('PASS : solveur matériel : %s ; solution %s' % (json.dumps(detail, sort_keys=True), ','.join(sorted(solution))))
    trainers = pack['battle_trainers']
    print('PASS : %d équipes, %d membres ; %d attaques, %d talents, %d objets reconnus par check.py dans les index locaux' % (
        len(trainers), sum(len(t['party']) for t in trainers),
        sum(len(m['moves']) for t in trainers for m in t['party']),
        sum(len(t['party']) for t in trainers), sum(len(t['party']) for t in trainers)))
    longest = max(len(line) for pages in pack['dialogues'].values() for page in pages for line in page)
    print('PASS : 2 lignes/page ; borne synthétique à 8 px/glyphe : %d px <= 216' % (longest * 8))
    missing, ivs = generated_probe(pack)
    print('PARTIAL : générateur actuel, champs absents du C : %s ; IV émis : %s' % (', '.join(missing) or 'aucun', ', '.join(ivs)))
    print('NOT MEASURED : rendu moteur, jeu, sauvegarde native, raccord au chapitre et légalité')
    if not args.tree:
        print('NOT MEASURED : constantes de l’arbre cible et largeur réelle des glyphes (sans --tree)')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
