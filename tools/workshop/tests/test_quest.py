"""ee-pack/2 (quest chapters), the native id table and the ee-pack/1 non-regression."""
import copy
import hashlib
import importlib
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
ee_pack = importlib.import_module('ee_pack')
ee_apply = importlib.import_module('ee_apply')
ee_quest = importlib.import_module('ee_quest')
ee_ids = importlib.import_module('ee_ids')

# sha256 of the ee-pack/1 outputs for examples/aube, produced by the workshop of commit
# 563f624 (before ee-pack/2) with the synthetic charmap below. Same values = same output.
AUBE_GOLDEN = {
    'blocks': '5bb362bc6839b4716d739e3bd96c91bc8f92462c10aeea0e1723ef5b2d41f595',
    'border': 'af294d9cb96f6abc7c806d85c353625050dc7c5ce82a6701ea168a1765dc65bf',
    'map_json': '6a40113e75ec8a351bfb1926f996eeffde8beb382f2af5be6250609c5e1838a9',
    'scripts_inc': '384070766490a40465ed16a105ce3e24bd6944d835d865e6c929425bacd892a0',
    'trainer_gamin': '9c215d64b8bdefb96870873127f1950aabf4c42b864c3b321f96b6b9157eb6c6',
}


def demo():
    return ee_pack.load(ROOT / 'examples' / 'quest_demo')


def errors(pack):
    return ee_pack.validate(pack).errors


class AubeNonRegression(unittest.TestCase):
    def test_aube_outputs_unchanged(self):
        pack = ee_pack.load(ROOT / 'examples' / 'aube')
        chars = sorted({c for pages in pack['dialogues'].values() for page in pages for line in page for c in line} |
                       {c for t in pack['trainers'] for c in t['name']})
        cm = {c: bytes([i + 1]) for i, c in enumerate(chars)}
        entry = {'trainers': {t['id']: {'const': 'TRAINER_EE_%s_%s' % (pack['id'].upper(), t['id'].upper()),
                                        'value': 855 + i} for i, t in enumerate(pack['trainers'])}}
        out = {'scripts_inc': ee_apply.scripts_inc(pack, entry, cm),
               'map_json': json.dumps(ee_apply.map_json(pack, entry), sort_keys=True),
               'blocks': json.dumps(ee_pack.blocks(pack)), 'border': json.dumps(ee_pack.border_blocks(pack))}
        for t in pack['trainers']:
            t = dict(t, _pack=pack['id'])
            out['trainer_' + t['id']] = json.dumps(ee_apply.trainer_struct(t, entry['trainers'][t['id']]['const'], cm))
        got = {k: hashlib.sha256(v.encode()).hexdigest() for k, v in out.items()}
        self.assertEqual(got, AUBE_GOLDEN)
        self.assertEqual(ee_pack.validate(pack).errors, [])


class NativeTable(unittest.TestCase):
    def test_table_coherent(self):
        t = ee_quest.load_native_table()
        self.assertEqual(t['vars']['var:0x0004']['symbol'], 'VAR_UNUSED_0x409B')
        natives = [e['native'] for e in t['flags'].values()]
        self.assertEqual(len(natives), len(set(natives)))
        self.assertNotIn('0x404E', [e['native'] for e in t['vars'].values()])
        self.assertNotIn('0x40F7', [e['native'] for e in t['vars'].values()])

    def test_table_rejects_collision_and_occupied(self):
        t = ee_quest.load_native_table()
        bad = copy.deepcopy(t)
        bad['flags']['flag:0x0101'] = dict(bad['flags']['flag:0x0100'])
        with self.assertRaises(ee_ids.AuditError):
            ee_ids.check_table(bad)
        bad = copy.deepcopy(t)
        bad['vars']['var:0x0100'] = {'native': '0x404E', 'symbol': 'VAR_UNUSED_0x404E', 'define': 'x'}
        with self.assertRaises(ee_ids.AuditError):
            ee_ids.check_table(bad)
        bad = copy.deepcopy(t)
        bad['flags']['flag:0x0300'] = {'native': '0x20', 'symbol': 'FLAG_UNUSED_0x020', 'define': 'x'}
        with self.assertRaises(ee_ids.AuditError):
            ee_ids.check_table(bad)

    def test_audit_on_fake_tree(self):
        with tempfile.TemporaryDirectory() as d:
            t = Path(d)
            (t / 'include' / 'constants').mkdir(parents=True)
            (t / 'src').mkdir()
            (t / 'include/constants/flags.h').write_text(
                '#define TEMP_FLAGS_START 0x0\n#define TEMP_FLAGS_END 0x1F\n#define FLAG_UNUSED_0x020 0x20\n'
                '#define FLAG_UNUSED_0x021 0x21\n#define FLAG_UNUSED_0x022 0x22\n#define FLAG_UNUSED_0x010 0x10\n'
                '#define FLAG_X (FLAG_UNUSED_0x021)\n#define FLAGS_COUNT (0x40 + 0)\n')
            (t / 'include/constants/vars.h').write_text(
                '#define VARS_START 0x4000\n#define VAR_UNUSED_0x4001 0x4001\n#define VAR_UNUSED_0x4002 0x4002\n'
                '#define VAR_EE_REF VAR_UNUSED_0x4002\n#define VARS_END 0x40FF\n')
            (t / 'src/a.c').write_text('void f(void) { FlagSet(0x22); }\n')
            rep = ee_ids.audit(t)
            free = {e['name']: e['free'] for e in rep['flags'] + rep['vars']}
            self.assertEqual(free, {'FLAG_UNUSED_0x010': False, 'FLAG_UNUSED_0x020': True, 'FLAG_UNUSED_0x021': False,
                                    'FLAG_UNUSED_0x022': False, 'VAR_UNUSED_0x4001': True, 'VAR_UNUSED_0x4002': True})


class QuestValidation(unittest.TestCase):
    def test_demo_valid_offline(self):
        rep = ee_pack.validate(demo())
        self.assertEqual(rep.errors, [])
        self.assertTrue(any('solution unique 110' in c for c in rep.checks))
        self.assertTrue(any('verrou d\'accès' in c for c in rep.checks))

    def test_lock_removed_is_refused(self):
        p = demo()
        p['maps'][0]['rows'][4] = p['maps'][0]['rows'][4].replace('X', '.')
        self.assertTrue(any('atteignable verrou fermé' in e for e in errors(p)))

    def test_access_must_require_game_clear(self):
        p = demo()
        cond = {'flag': 'accepted'}
        p['maps'][0]['access']['open_if'] = cond
        p['maps'][0]['tile_rules'][0]['if'] = cond
        self.assertTrue(any('FLAG_SYS_GAME_CLEAR' in e for e in errors(p)))

    def test_puzzle_solution_and_dead_end(self):
        p = demo()
        p['puzzle']['solution'] = '011'
        self.assertTrue(any('déclarée 011' in e for e in errors(p)))
        p = demo()
        p['maps'][0]['signs'][4]['script'][1] = {'set': 'vanne_a'}   # A can no longer close
        self.assertTrue(any('sans retour à 000' in e for e in errors(p)))
        p = demo()
        p['puzzle']['requires'] = ['obs_a']   # requires incomplete: the scripts need obs_b/obs_c too
        self.assertTrue(any('impasse' in e for e in errors(p)))

    def test_puzzle_without_observation_guard(self):
        p = demo()
        valve = p['maps'][0]['signs'][4]['script']
        valve[3]['if']['cond'] = {'mask': {'name': 'vannes', 'value': '110'}}
        self.assertTrue(any('sans les observations' in e or 'sans observations' in e for e in errors(p)))

    def test_state_collision_and_range(self):
        p = demo()
        p['state']['flags']['obs_b'] = 'flag:0x0151'
        self.assertTrue(any('collision' in e for e in errors(p)))
        p = demo()
        p['state']['vars']['step'] = 'var:0x01F0'
        self.assertTrue(any('hors des plages liées' in e for e in errors(p)))

    def test_vanilla_flag_write_refused(self):
        p = demo()
        p['maps'][0]['signs'][0] = {'id': 'chantier', 'x': 3, 'y': 2, 'script': [{'set': 'FLAG_SYS_GAME_CLEAR'}]}
        self.assertTrue(any('seuls les flags du pack' in e for e in errors(p)))

    def test_adapter_trigger_must_be_pack_var(self):
        p = demo()
        p['adapters'][1]['coord_events'][0]['trigger'] = {'var': 'VAR_TEMP_1', 'value': 0}
        self.assertTrue(any('jamais une var vanilla' in e for e in errors(p)))

    def test_recursive_call_and_unknown_script(self):
        p = demo()
        p['scripts'] = {'a': [{'call': 'b'}], 'b': [{'call': 'a'}]}
        self.assertTrue(any('récursif' in e for e in errors(p)))

    def test_reward_twice_refused(self):
        p = demo()
        aide = p['adapters'][0]['npcs'][0]['script']
        aide.append(copy.deepcopy(aide[1]['if']['then'][0]))
        self.assertTrue(any('remise par deux scripts' in e for e in errors(p)))

    def test_buffer_required_for_str_var(self):
        p = demo()
        acts = p['adapters'][0]['npcs'][0]['script']
        acts.remove({'difficulty_preview': {'slot': 1}})
        self.assertTrue(any('STR_VAR_1 sans buffer' in e for e in errors(p)))

    def test_warp_reciprocity(self):
        p = demo()
        p['maps'][1]['warps'][0]['to']['warp'] = 'nope'
        self.assertTrue(any('absent de' in e for e in errors(p)))
        p = demo()
        del p['maps'][1]['warps'][1]['one_way']
        self.assertTrue(any('non réciproque' in e for e in errors(p)))

    def test_relative_levels_need_difficulty(self):
        p = demo()
        del p['difficulty']
        self.assertTrue(any('niveau relatif sans section difficulty' in e for e in errors(p)))

    def test_journal_entry_order(self):
        p = demo()
        p['journal']['entries'].reverse()     # ge 1 first: later entries never shown
        self.assertTrue(any('jamais affichée' in e for e in errors(p)))


class QuestGeneration(unittest.TestCase):
    def setUp(self):
        self.p = ee_quest.expand(demo())
        self.n = ee_quest.Names(self.p)
        self.ctx = ee_quest.map_ctx(self.p)

    def test_map_scripts(self):
        consts = {'t1': 'TRAINER_EE_QUEST_DEMO_T1'}
        text = ee_quest.map_scripts(self.p, self.p['maps'][0], self.n, self.ctx, consts)
        self.assertIn('map_script MAP_SCRIPT_ON_LOAD, EeQdRoute_OnLoad', text)
        self.assertIn('setmetatile 9, 8, 1, FALSE', text)
        self.assertIn('goto_if_set FLAG_EE_QUEST_DEMO_VANNE_A', text)
        self.assertIn('trainerbattle_single TRAINER_EE_QUEST_DEMO_T2, EeQ_QuestDemo_Text_T2Intro', text)
        self.assertIn('setvar VAR_EE_QUEST_DEMO_STEP, 3', text)

    def test_shared_scripts_and_hook(self):
        cm = {c: b'\x01' for c in set(json.dumps(self.p['dialogues'], ensure_ascii=False))}
        cm.update({'STR_VAR_1': b'\xfd\x02'})
        hooks = {'MAP_LITTLEROOT_TOWN_PROFESSOR_BIRCHS_LAB': {'label': 'EeQ_QuestDemo_A0_Hook',
                                                             'orig': 'LittlerootTown_ProfessorBirchsLab_OnTransition'}}
        text = ee_quest.shared_scripts(self.p, self.n, self.ctx, cm, ee_apply.encode_text_block, hooks)
        self.assertIn('EeQ_QuestDemo_S_Journal::', text)
        self.assertIn('special EeComputeDifficultyRef', text)
        self.assertIn('copyvar VAR_EE_DIFFICULTY_REF, VAR_RESULT', text)
        self.assertIn('goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull', text)
        self.assertIn('EeQ_QuestDemo_A0_Hook::\n\tcall EeQ_QuestDemo_A0_Visible\n\tgoto LittlerootTown_ProfessorBirchsLab_OnTransition', text)
        self.assertIn('EeQ_QuestDemo_Text_Chantier_VD:', text)

    def test_hook_idempotent(self):
        src = 'X_MapScripts::\n\tmap_script MAP_SCRIPT_ON_TRANSITION, X_OnTransition\n\t.byte 0\n'
        a, orig = ee_quest.hook_on_transition(src, 'X_MapScripts', 'H', 'quest_demo')
        b, orig2 = ee_quest.hook_on_transition(a, 'X_MapScripts', 'H', 'quest_demo')
        self.assertEqual((orig, orig2), ('X_OnTransition', 'X_OnTransition'))
        self.assertEqual(a, b)
        c, orig3 = ee_quest.hook_on_transition('Y_MapScripts::\n\t.byte 0\n', 'Y_MapScripts', 'H', 'quest_demo')
        self.assertIsNone(orig3)
        self.assertIn('ON_TRANSITION, H @ ee:hook quest_demo orig=none', c)
        self.assertIsNone(ee_quest.hook_on_transition(c, 'Y_MapScripts', 'H', 'quest_demo')[1])

    def test_adapter_json_idempotent_and_additive(self):
        data = {'object_events': [{'local_id': 'LOCALID_A', 'script': 'V'}], 'bg_events': [], 'coord_events': []}
        once = ee_quest.adapt_vanilla_map_json(copy.deepcopy(data), self.p['adapters'][0], 0, self.n)
        twice = ee_quest.adapt_vanilla_map_json(copy.deepcopy(once), self.p['adapters'][0], 0, self.n)
        self.assertEqual(once, twice)
        self.assertEqual(once['object_events'][0], data['object_events'][0])
        self.assertEqual(once['object_events'][1]['flag'], 'FLAG_EE_QUEST_DEMO_HIDE_AIDE')

    def test_map_json_warps(self):
        mj = ee_quest.map_json_v2(self.p, self.p['maps'][1], self.n)
        self.assertEqual(mj['warp_events'][0]['dest_map'], 'MAP_EE_QD_ROUTE')
        self.assertEqual(mj['warp_events'][0]['dest_warp_id'], '0')
        rj = ee_quest.map_json_v2(self.p, self.p['maps'][0], self.n)
        self.assertEqual(rj['coord_events'][0]['var'], 'VAR_TEMP_1')

    def test_interpreter_valves(self):
        valve_b = self.p['maps'][0]['signs'][5]['script']
        valve_c = self.p['maps'][0]['signs'][6]['script']
        s = ee_quest.State({'obs_a': True, 'obs_b': True, 'obs_c': True})
        s = ee_quest.run(valve_b, s, self.p, self.n)[0]
        self.assertFalse(s.flag('drained'))
        s = ee_quest.run(valve_c, s, self.p, self.n)[0]
        self.assertTrue(s.flag('drained'))
        self.assertEqual(s.var('step'), 3)
        s = ee_quest.run(valve_b, s, self.p, self.n)[0]
        self.assertTrue(s.flag('vanne_b'))   # locked: controls no longer move


if __name__ == '__main__':
    unittest.main()
