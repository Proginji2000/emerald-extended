"""Tests des états de la scène C2.4, sans arbre moteur."""
import importlib
import itertools
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
packlib = importlib.import_module('ee_pack')
quest = importlib.import_module('ee_quest')
PACK = ROOT / 'examples/act2_playable/scene_c24/pack.json'


class SceneC24(unittest.TestCase):
    def setUp(self):
        self.p = packlib.load(PACK)
        self.names = quest.Names(self.p)
        self.signs = {s['id']: s for s in self.p['maps'][1]['signs']}

    def run_script(self, script, state=None):
        return quest.run(script, state or quest.State(), self.p, self.names)

    def test_validate(self):
        self.assertEqual(quest.validate(self.p).errors, [])

    def test_all_orders_and_persistence(self):
        for order in itertools.permutations(('pierre', 'bride', 'rigole')):
            state = quest.State()
            for item in order:
                state = self.run_script(self.signs[item + '_inspection']['script'], state)[0]
            self.assertTrue(all(state.flag(item) for item in order))
            self.assertFalse(state.flag('copie'))

    def test_copy_requires_stone_and_refusal_preserves_flags(self):
        script = self.signs['carnet']['script']
        self.assertTrue(all(not s.flag('copie') for s in self.run_script(script)))
        states = self.run_script(script, quest.State(flags={'pierre': True, 'bride': True}))
        self.assertTrue(any(s.flag('copie') for s in states))
        self.assertTrue(any(not s.flag('copie') for s in states))
        self.assertTrue(all(s.flag('pierre') and s.flag('bride') and not s.flag('rigole') for s in states))

    def test_invitation_requires_verified_buoy(self):
        script = self.p['maps'][0]['npcs'][0]['script']
        blocked = self.run_script(script)
        self.assertTrue(all(not any(isinstance(e, tuple) and e[0] == 'warp' for e in s.events) for s in blocked))
        allowed = self.run_script(script, quest.State(flags={'balise_verifiee': True}))
        self.assertTrue(any(any(isinstance(e, tuple) and e[0] == 'warp' for e in s.events) for s in allowed))

    def test_refusing_visit_does_not_mutate(self):
        ask = self.p['maps'][0]['npcs'][0]['script'][2]['ask']
        before = quest.State(flags={'rigole': True})
        after = self.run_script(ask['no'], before)[0]
        self.assertEqual(before.flags, after.flags)
        self.assertEqual(before.vars, after.vars)
