import copy
import importlib.util
import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('ee_validate', ROOT / 'ee_validate.py')
validator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validator)

class ValidateTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((ROOT / 'examples/pilot_route.json').read_text(encoding='utf-8'))

    def rejected(self, message):
        with self.assertRaisesRegex(validator.Invalid, message):
            validator.validate(self.data)

    def test_pilot(self):
        self.assertTrue(validator.validate(self.data).startswith('PASS'))

    def test_cli(self):
        result = subprocess.run([sys.executable, str(ROOT / 'ee_validate.py'), str(ROOT / 'examples/pilot_route.json')], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_duplicate_flag(self):
        self.data['registry']['flags'].append(1000000)
        self.rejected('dupliqué')

    def test_outside_range(self):
        self.data['registry']['trainers'][0] = 0
        self.rejected('entier attendu')

    def test_bool_not_integer(self):
        self.data['maps'][0]['num'] = True
        self.rejected('entier attendu')

    def test_duplicate_map_pair(self):
        self.data['maps'][1]['num'] = 0
        self.rejected('group/num')

    def test_duplicate_map_name(self):
        self.data['maps'][1]['id'] = self.data['maps'][0]['id']
        self.rejected('map.id')

    def test_unreachable_goal(self):
        self.data['acts']['I']['goals'] = ['grotte_fictive']
        self.rejected('inaccessibles')

    def test_one_way_softlock(self):
        self.data['acts']['II']['connections'].pop()
        self.rejected('softlock')

    def test_unknown_destination(self):
        self.data['acts']['I']['connections'][0]['to'] = 'inconnue'
        self.rejected('carte inconnue')

    def test_no_safe_or_goals(self):
        for field in ('safe', 'goals'):
            with self.subTest(field=field):
                saved = copy.deepcopy(self.data)
                self.data['acts']['III'][field] = []
                self.rejected('liste non vide')
                self.data = saved

    def test_missing_act(self):
        del self.data['acts']['III']
        self.rejected('trois actes')

    def test_duplicate_json_keys(self):
        with self.assertRaisesRegex(validator.Invalid, 'clé JSON dupliquée'):
            json.loads('{"schema":1,"schema":1}', object_pairs_hook=validator.pairs_unique)

    def test_duplicate_edge(self):
        edges = self.data['acts']['I']['connections']
        edges.append(copy.deepcopy(edges[0]))
        self.rejected('connexion dupliquée')

if __name__ == '__main__':
    unittest.main()
