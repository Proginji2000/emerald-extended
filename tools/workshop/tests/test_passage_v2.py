"""Chapitre « Un passage à rétablir » en ee-pack/2 (examples/passage/pack_v2.json).

Contrôles hors arbre : verrou pré-Ligue de la connexion gardée, énigme, récompense unique,
niveaux relatifs, conflits d'ID, connexion d'Aube intacte, modèle d'élévation, crochets.
Les contrôles contre l'arbre (tuiles miroir, largeurs en pixels, constantes) sont rejoués
par `ee validate --tree` dans WSL.
"""
import copy
import importlib
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
ee_pack = importlib.import_module('ee_pack')
ee_quest = importlib.import_module('ee_quest')
PACK = ROOT / 'examples' / 'passage' / 'pack_v2.json'


def load():
    return ee_pack.load(PACK)


def errors(pack):
    return ee_quest.validate(pack).errors


def route(pack):
    return [m for m in pack['maps'] if m['name'] == 'EePassage'][0]


def ouvrage(pack):
    return [m for m in pack['maps'] if m['name'] == 'EeOuvrage'][0]


class PassageV2(unittest.TestCase):
    def test_validates_without_tree(self):
        self.assertEqual(errors(load()), [])

    def test_three_maps_and_adapters(self):
        p = load()
        self.assertEqual([m['name'] for m in p['maps']], ['EePassage', 'EeOuvrage', 'EeAnnexe'])
        self.assertEqual({a['map'] for a in p['adapters']}, {
            'MAP_OLDALE_TOWN', 'MAP_LITTLEROOT_TOWN_BRENDANS_HOUSE_1F', 'MAP_LITTLEROOT_TOWN_MAYS_HOUSE_1F',
            'MAP_LITTLEROOT_TOWN_PROFESSOR_BIRCHS_LAB'})
        # aucune rencontre sauvage inédite
        self.assertFalse(any('encounters' in m for m in p['maps']))

    # --- verrou pré-Ligue ------------------------------------------------------------
    def test_no_map_connection_only_guarded_warps(self):
        p = load()
        self.assertFalse(any(m.get('attach') for m in p['maps']))
        m = route(p)
        self.assertEqual(m['access']['via'], 'warp')
        self.assertTrue(ee_quest._requires_flag(m['access']['open_if'], 'FLAG_SYS_GAME_CLEAR'))
        oldale = [a for a in p['adapters'] if a['map'] == 'MAP_OLDALE_TOWN'][0]
        self.assertEqual(sorted((c['x'], c['y']) for c in oldale['coord_events']), [(19, y) for y in range(8, 12)])
        for c in oldale['coord_events']:
            # inactive avant la Ligue : invite ne passe à 1 qu'après GAME_CLEAR (invitation de la mère)
            self.assertEqual(c['trigger'], {'var': 'invite', 'value': 1})
            paths = list(ee_quest.warp_paths(c['script'], p.get('scripts', {})))
            self.assertEqual(len(paths), 1)
            target, conds = paths[0]
            self.assertEqual(target, 'EePassage')
            self.assertTrue(any(ee_quest._requires_flag(x, 'FLAG_SYS_GAME_CLEAR') and
                                ee_quest._requires_flag(x, 'accepted') for x in conds))
        rep = ee_quest.validate(p)
        self.assertTrue(any('accès par 4 warp(s)' in o for o in rep.checks), rep.checks)

    def test_route_west_edge_warps_back(self):
        m = route(load())
        back = [c for c in m['coord_events'] if c['x'] == 0]
        self.assertEqual(sorted(c['y'] for c in back), [8, 9, 10, 11])
        for c in back:
            self.assertEqual(c['script'], [{'warp': {'map': 'MAP_OLDALE_TOWN', 'x': 19, 'y': c['y']}}])
        reached, back_ok = ee_quest.reach_z(m, [(1, 9)])
        self.assertIn((14, 9), reached)
        self.assertEqual(reached, back_ok)

    def test_negative_unguarded_warp_is_refused(self):
        p = load()
        oldale = [a for a in p['adapters'] if a['map'] == 'MAP_OLDALE_TOWN'][0]
        oldale['coord_events'][0]['script'] = [{'warp': {'map': 'EePassage', 'x': 1, 'y': 8}}]
        self.assertTrue(any('sans exiger' in e for e in errors(p)), errors(p))
        p = load()
        oldale = [a for a in p['adapters'] if a['map'] == 'MAP_OLDALE_TOWN'][0]
        oldale['coord_events'][0]['script'][0]['if']['cond'] = {'flag': 'accepted'}
        self.assertTrue(any('sans exiger' in e for e in errors(p)))

    def test_negative_map_connection_is_refused(self):
        p = load()
        route(p)['attach'] = [{'map': 'MAP_OLDALE_TOWN', 'direction': 'left', 'offset': 0}]
        self.assertTrue(any('aucune connexion de carte' in e for e in errors(p)), errors(p))

    def test_negative_open_if_without_game_clear(self):
        p = load()
        route(p)['access']['open_if'] = {'flag': 'accepted'}
        self.assertTrue(any('FLAG_SYS_GAME_CLEAR' in e for e in errors(p)))

    def test_access_coord_scripts_take_no_lock(self):
        p = load()
        names = ee_quest.Names(p)
        ctx = dict(ee_quest.map_ctx(p), rewards=[])
        out = ee_quest.shared_scripts(p, names, ctx, {}, lambda label, pages, cm: '', {})
        i = out.index('EeQ_Passage_A0_AccesR8::')
        body = out[i:out.index('\n\n', i)]
        self.assertNotIn('lockall', body)
        self.assertIn('warp MAP_EE_PASSAGE, 1, 8', body)
        self.assertTrue(body.rstrip().endswith('end'))

    def test_unhook_pack_restores_vanilla_header(self):
        vanilla = 'O_MapScripts::\n\tmap_script MAP_SCRIPT_ON_TRANSITION, O_OnTransition\n\t.byte 0\n'
        t, _ = ee_quest.hook_on_transition(vanilla, 'O_MapScripts', 'H1', 'passage')
        t, _ = ee_quest.hook_on_transition(t, 'O_MapScripts', 'H2', 'passage', kind='ON_LOAD')
        self.assertEqual(ee_quest.unhook_pack(t, 'passage'), vanilla)
        self.assertEqual(ee_quest.unhook_pack(t, 'autre'), t)

    def test_aube_connection_untouched(self):
        aube = ee_pack.load(ROOT / 'examples' / 'aube' / 'pack.json')
        self.assertEqual(aube['attach'], [{'map': 'MAP_ROUTE101', 'direction': 'right', 'offset': -6}])
        p = load()
        self.assertNotIn('MAP_ROUTE101', {a['map'] for m in p['maps'] for a in m.get('attach', [])})
        self.assertNotIn('MAP_ROUTE101', {a['map'] for a in p['adapters']})

    # --- énigme -------------------------------------------------------------------
    def test_puzzle_single_solution(self):
        rep = ee_quest.validate(load())
        self.assertTrue(any('solution unique 110' in o for o in rep.checks), rep.checks)

    def test_negative_puzzle_wrong_solution(self):
        p = load()
        p['puzzle']['solution'] = '011'
        self.assertTrue(any('puzzle' in e for e in errors(p)))

    # --- récompense unique ----------------------------------------------------------
    def test_reward_unique_and_guarded(self):
        rep = ee_quest.validate(load())
        self.assertTrue(any('récompenses : 1' in o for o in rep.checks), rep.checks)

    def test_negative_reward_guard_written_elsewhere(self):
        p = load()
        route(p)['npcs'][0] = {'id': 'technicien', 'gfx': 'OBJ_EVENT_GFX_MAN_3', 'x': 16, 'y': 9,
                               'script': [{'set': 'reported'}]}
        self.assertTrue(any('garde reported' in e for e in errors(p)))

    def test_negative_reward_without_content(self):
        p = load()
        hook = p['adapters'][3]['object_hooks'][0]
        hook['script'][0]['if']['then'][0]['reward'].pop('annotation')
        self.assertTrue(any('annotation requis' in e for e in errors(p)))

    # --- niveaux relatifs -----------------------------------------------------------
    def test_relative_levels_one_id_per_trainer(self):
        ctx = ee_quest.map_ctx(load())
        offs = {t['name']: {mon['level']['ref_offset'] for mon in t['party']} for t in ctx['trainers'].values()}
        self.assertEqual(offs, {'MATHIS': {3}, 'HUGO': {4}, 'SOLENE': {5}})
        self.assertEqual(len(ctx['trainers']), 3)
        self.assertEqual(ee_quest.RELATIVE_LEVEL_BASE, 200)
        self.assertEqual(load()['state']['vars']['difficulty_ref'], ee_quest.DIFFICULTY_KEY)

    # --- conflits d'ID ---------------------------------------------------------------
    def test_ids_in_bound_pilot_range(self):
        table = ee_quest.load_native_table()
        st = load()['state']
        for kind, prefix in (('flags', 'flag'), ('vars', 'var')):
            for name, key in st[kind].items():
                self.assertIn(key, table[kind], name)
                if key != ee_quest.DIFFICULTY_KEY:
                    self.assertTrue(0x0100 <= int(key.split(':0x')[1], 16) <= 0x014F, key)
        demo = ee_pack.load(ROOT / 'examples' / 'quest_demo' / 'pack.json')['state']
        for kind in ('flags', 'vars'):
            mine = {k for k in st[kind].values() if k != ee_quest.DIFFICULTY_KEY}
            self.assertFalse(mine & set(demo[kind].values()))

    def test_negative_duplicate_and_unbound_keys(self):
        p = load()
        p['state']['flags']['obs_b'] = 'flag:0x0101'
        self.assertTrue(any('collision' in e for e in errors(p)))
        p = load()
        p['state']['flags']['hide_odile'] = 'flag:0x015D'
        self.assertTrue(any('hors des plages liées' in e for e in errors(p)))

    # --- deux niveaux (élévation) ----------------------------------------------------
    def test_bridge_is_the_only_way_east_before_drain(self):
        m = ouvrage(load())
        closed = ee_quest.scenarios(m, None)[0][1]
        reached, _ = ee_quest.reach_z(dict(m, rows=closed), [(3, 13)])
        self.assertIn((18, 5), reached)          # salle est, via escaliers et passerelle
        cut = [r[:9] + '~~~~~~' + r[15:] if y in (2, 3) else r for y, r in enumerate(closed)]
        reached, _ = ee_quest.reach_z(dict(m, rows=cut), [(3, 13)])
        self.assertNotIn((18, 5), reached)

    def test_elevation_blocks_level_change_without_stairs(self):
        leg = {'.': {'metatile': 1, 'collision': 0, 'elevation': 3}, ':': {'metatile': 2, 'collision': 0, 'elevation': 4},
               'S': {'metatile': 3, 'collision': 0, 'elevation': 0}}
        m = {'width': 3, 'height': 1, 'legend': leg, 'rows': ['.:.']}
        reached, _ = ee_quest.reach_z(m, [(0, 0)])
        self.assertEqual(reached, {(0, 0)})
        reached, _ = ee_quest.reach_z(dict(m, rows=['.S:']), [(0, 0)])
        self.assertEqual(reached, {(0, 0), (1, 0), (2, 0)})

    # --- crochets ------------------------------------------------------------------
    def test_report_is_unique_then_seko_returns_to_vanilla(self):
        p = load()
        names = ee_quest.Names(p)
        hook = p['adapters'][3]['object_hooks'][0]
        state = ee_quest.State({'FLAG_SYS_GAME_CLEAR': True, 'accepted': True, 'surveyed': True},
                               {'invite': 1, 'step': 4})
        self.assertTrue(ee_quest.eval_cond(hook['if'], state, names))
        after = ee_quest.run(hook['script'], state, p, names)
        self.assertEqual(len(after), 1)
        self.assertTrue(after[0].flag('reported'))
        self.assertEqual(after[0].var('step'), 5)
        self.assertEqual(after[0].events.count(('reward', 'releve_du_passage')), 1)
        self.assertIn(('msg', 'rapport'), after[0].events)
        self.assertFalse(ee_quest.eval_cond(hook['if'], after[0], names))
        # Après le rapport, Birch reprend son dialogue vanilla : aucun merci mort.
        self.assertNotIn('seko_merci', p['dialogues'])
        self.assertNotIn('seko_merci', str(hook['script']))

    def test_house_invitation_conditions_run_before_lock(self):
        p = load()
        names = ee_quest.Names(p)
        ctx = dict(ee_quest.map_ctx(p), rewards=[])
        out = ee_quest.shared_scripts(p, names, ctx, {}, lambda label, pages, cm: '', {})
        houses = p['adapters'][1:3]
        self.assertEqual(sum(len(a['coord_events']) for a in houses), 4)
        for i, house in enumerate(houses, 1):
            for c in house['coord_events']:
                with self.subTest(house=house['map'], event=c['id']):
                    self.assertEqual(c['trigger'], {'var': 'invite', 'value': 0})
                    for cleared, scene, eligible in ((False, 0, False), (False, 4, False),
                                                     (True, 0, False), (True, 3, False),
                                                     (True, 4, True), (True, 5, True)):
                        state = ee_quest.State(world={'FLAG_SYS_GAME_CLEAR': cleared,
                            'VAR_LITTLEROOT_HOUSES_STATE_MAY': scene})
                        self.assertEqual(ee_quest.eval_cond(c['if'], state, names), eligible)
                    state = ee_quest.run(c['script'], state, p, names)[0]
                    self.assertEqual(state.var('invite'), 1)
                    self.assertIn(('msg', 'mere_invitation'), state.events)
                    label = ee_quest.object_label(house, c['id'], names, i)
                    start = out.index(label + '::')
                    body = out[start:out.index('\n\n', start)]
                    before_lock = body.split('\tlockall\n')[0]
                    self.assertIn('goto_if_set FLAG_SYS_GAME_CLEAR,', before_lock)
                    self.assertIn('goto_if_ge VAR_LITTLEROOT_HOUSES_STATE_MAY, 4,', before_lock)
                    self.assertIn('goto ' + label + '_Inactive\n', before_lock)
                    self.assertTrue(body.rstrip().endswith(label + '_Inactive:\n\tend'))
                    self.assertIn('\tlockall\n', body)
                    self.assertIn('\treleaseall\n', body)

    def test_coord_guard_rejects_unknown_flags(self):
        for adapter in (False, True):
            with self.subTest(adapter=adapter):
                p = load()
                owner = p['adapters'][1] if adapter else route(p)
                owner['coord_events'][0]['if'] = {'flag': 'missing_guard_flag'}
                self.assertTrue(any('flag inconnu missing_guard_flag' in e for e in errors(p)))

    def test_lab_hook_requires_game_clear(self):
        p = load()
        p['adapters'][3]['object_hooks'][0]['if'] = {'var': {'name': 'invite', 'op': 'ge', 'value': 1}}
        self.assertTrue(any('FLAG_SYS_GAME_CLEAR' in e for e in errors(p)))

    def test_hook_lines_stay_separate_and_idempotent(self):
        text = 'X_MapScripts::\n\tmap_script MAP_SCRIPT_ON_TRANSITION, X_OnTransition\n\t.byte 0\n'
        for _ in range(3):
            text, orig = ee_quest.hook_on_transition(text, 'X_MapScripts', 'H1', 'passage')
            text, orig2 = ee_quest.hook_on_transition(text, 'X_MapScripts', 'H2', 'passage', kind='ON_LOAD')
        self.assertEqual(orig, 'X_OnTransition')
        self.assertIsNone(orig2)
        self.assertEqual(text, 'X_MapScripts::\n'
                         '\tmap_script MAP_SCRIPT_ON_TRANSITION, H1 @ ee:hook passage orig=X_OnTransition\n'
                         '\tmap_script MAP_SCRIPT_ON_LOAD, H2 @ ee:hook passage orig=none\n\t.byte 0\n')

    def test_object_hook_redirects_one_vanilla_object(self):
        p = load()
        names = ee_quest.Names(p)
        data = {'object_events': [{'local_id': 'LOCALID_BIRCH', 'script': 'LittlerootTown_ProfessorBirchsLab_EventScript_Birch'}]}
        for _ in range(2):
            data = ee_quest.adapt_vanilla_map_json(data, p['adapters'][3], 3, names)
        self.assertEqual(data['object_events'], [{'local_id': 'LOCALID_BIRCH', 'script': 'EeQ_Passage_A3_Seko'}])

    def test_stop_vanilla_only_in_object_hook(self):
        names = ee_quest.Names(load())
        with self.assertRaises(ee_quest.QuestError):
            ee_quest.compile_script(names, 'L', [{'stop': 'vanilla'}], {}, 'npc')
        out = ee_quest.compile_script(names, 'L', [{'stop': 'vanilla'}], {'vanilla': 'V_Obj'}, 'npc')
        self.assertIn('\tgoto V_Obj\n', out)

    def test_lab_refusal_hands_back_to_vanilla(self):
        no = [a for a in str(load()['adapters'][3]['object_hooks'][0]).split('seko_refus')[1:2]]
        self.assertIn("'stop': 'vanilla'", no[0])


if __name__ == '__main__':
    unittest.main()
