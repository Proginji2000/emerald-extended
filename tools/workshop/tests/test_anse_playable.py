"""Anse : accès scripté, état réservé et géométrie des arbres."""
import copy
import importlib.util
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import ee_quest

DIR = ROOT / 'examples' / 'act2_playable' / 'anse'
spec = importlib.util.spec_from_file_location('check_anse', DIR / 'check_anse.py')
check_anse = importlib.util.module_from_spec(spec)
spec.loader.exec_module(check_anse)


def load():
    return json.loads((DIR / 'pack.json').read_text(encoding='utf-8'))


class AnsePlayable(unittest.TestCase):
    def test_structure_and_scripted_entry(self):
        p = load()
        self.assertEqual(check_anse.check(p), [])
        self.assertFalse(p['maps'][0]['warps'])
        self.assertEqual(p['maps'][0]['access']['inside'], [5, 9])
        self.assertTrue(any('accès par 1 warp' in s for s in ee_quest.validate(p).checks))

    def test_rejects_bad_scripted_destination(self):
        p = load()
        warp = p['adapters'][0]['npcs'][0]['script'][0]['if']['then'][0]['ask']['yes'][0]['warp']
        for x, y in ((0, 0), (99, 99)):
            with self.subTest(x=x, y=y):
                warp['x'], warp['y'] = x, y
                self.assertTrue(any('destination de warp scripté invalide' in e for e in ee_quest.validate(p).errors))

    def test_rejects_destination_blocked_by_tile_rule(self):
        p = load()
        p['maps'][0]['tile_rules'] = [{'if': {'flag': 'cap_base'}, 'set': [[5, 9, 'S']]}]
        self.assertTrue(any('destination de warp scripté bloquée par les règles' in e
                            for e in ee_quest.validate(p).errors))

    def test_guard_and_inspections(self):
        p = load()
        for sign, flag in zip(p['maps'][0]['signs'][:2], ('cap_alignment', 'cap_base')):
            branch = sign['script'][0]['if']
            self.assertEqual(branch['cond'], {'not_flag': flag})
            self.assertEqual(branch['then'], [{'set': flag}, {'addvar': ['inspections', 1]}])
        p['adapters'][0]['npcs'][0]['script'] = [{'warp': {'map': 'EeAnse', 'x': 5, 'y': 9}}]
        self.assertTrue(any('sans exiger' in e for e in ee_quest.validate(p).errors))

    def test_detects_incomplete_tree(self):
        p = copy.deepcopy(load())
        m = p['maps'][0]
        row = list(m['rows'][7]); row[6] = 's'; m['rows'][7] = ''.join(row)
        self.assertTrue(any('arbre incomplet' in e for e in check_anse.check(p)))


if __name__ == '__main__':
    unittest.main()
