import importlib
import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
quest = importlib.import_module('ee_quest')


def pack():
    return json.loads((ROOT / 'examples/passage/pack_v2.json').read_text(encoding='utf-8'))


class GuardedPassageTests(unittest.TestCase):
    def test_composite_implication(self):
        flag = lambda name: {'flag': name}
        guard = {'all': [flag('league'), {'any': [flag('badge'), flag('quest')]}]}
        self.assertTrue(quest._flag_implies([guard], guard))
        self.assertTrue(quest._flag_implies([flag('league'), flag('badge')], guard))
        self.assertFalse(quest._flag_implies([flag('league')], guard))
        self.assertFalse(quest._flag_implies([{'any': [flag('league'), flag('badge')]}], guard))
        self.assertFalse(quest._flag_implies([{'var': {'name': 'x', 'value': 1}}], guard))

    def test_generated_passage_and_refusal(self):
        p = pack()
        event = p['adapters'][0]['coord_events'][0]
        guard = event['script'][0]['if']['cond']
        dest = event['script'][0]['if']['then'][0]['warp']
        event['if'] = {'flag': 'FLAG_SYS_GAME_CLEAR'}
        event['lock'] = True
        event['passage'] = {'open_if': guard, 'to': dest, 'refusal': 'guard_refusal'}
        event.pop('script')
        p['dialogues']['guard_refusal'] = [['Passage ferme.']]
        report = quest.validate(p)
        self.assertEqual(report.errors, [])
        names = quest.Names(p)
        actions = event['script']
        closed = quest.run(actions, quest.State(), p, names)[0]
        opened = quest.run(actions, quest.State(flags={'accepted': True}, world={'FLAG_SYS_GAME_CLEAR': True}), p, names)[0]
        self.assertIn(('msg', 'guard_refusal'), closed.events)
        self.assertTrue(any(e[0] == 'warp' for e in opened.events))
        emitted = quest.compile_script(names, 'Test', actions, quest.map_ctx(p), 'coord', guard=event['if'])
        self.assertIn('warp MAP_EE_PASSAGE', emitted)
        self.assertIn(names.text('guard_refusal'), emitted)

    def test_vanilla_passage_needs_act_one_guard(self):
        p = pack()
        event = p['adapters'][0]['coord_events'][0]
        old = event.pop('script')[0]['if']
        event['passage'] = {'open_if': old['cond'], 'to': old['then'][0]['warp'], 'refusal': 'missing'}
        self.assertTrue(any('préserver l’acte I' in e for e in quest.validate(p).errors))

    def test_changed_flag_does_not_inherit_stale_guard(self):
        actions = [{'if': {'cond': {'flag': 'gate'}, 'then': [
            {'clear': 'gate'}, {'warp': {'map': 'EeDestination', 'x': 1, 'y': 1}}
        ]}}]
        paths = list(quest.warp_paths(actions, {}))
        self.assertEqual(len(paths), 1)
        self.assertFalse(quest._flag_implies(paths[0][1], {'flag': 'gate'}))

    def test_empty_composite_rejected(self):
        rep = importlib.import_module('ee_pack').Report()
        quest._check_cond({'all': []}, quest.Names(pack()), rep, 'garde', None)
        self.assertTrue(any('liste non vide' in e for e in rep.errors))

    def test_badges_are_read_only_conditions(self):
        p = pack()
        names = quest.Names(p)
        rep = importlib.import_module('ee_pack').Report()
        quest._check_cond({'flag': 'FLAG_BADGE01_GET'}, names, rep, 'badge', None)
        self.assertEqual(rep.errors, [])
        quest._check_actions([{'set': 'FLAG_BADGE01_GET'}], names, p, rep, 'badge', None, 'coord',
                             dict(quest.map_ctx(p), rewards=[]), None)
        self.assertTrue(any('seuls les flags du pack' in e for e in rep.errors))


if __name__ == '__main__':
    unittest.main()
