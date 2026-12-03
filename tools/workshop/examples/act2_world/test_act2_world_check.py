import copy
import json
import unittest
from pathlib import Path
from act2_world_check import check


class WorldTests(unittest.TestCase):
    def setUp(self):
        self.graph = json.loads((Path(__file__).parent / 'world_graph.json').read_text(encoding='utf-8'))

    def test_graph(self):
        self.assertEqual(check(self.graph), [])

    def test_duplicate_id(self):
        ns = [n for n in self.graph['nodes'] if n['virtual_location_id']]
        ns[1]['virtual_location_id'] = ns[0]['virtual_location_id']
        self.assertTrue(any('dupliqués' in e for e in check(self.graph)))

    def test_no_return(self):
        self.graph['edges'] = [e for e in self.graph['edges'] if e['source'] != 'mine']
        self.assertTrue(any('retour gratuit' in e for e in check(self.graph)))

    def test_flight_into_mission(self):
        next(n for n in self.graph['nodes'] if n['key'] == 'defi')['fly_destination'] = True
        self.assertTrue(any('Vol directement' in e for e in check(self.graph)))

    def test_act_one_extended_edge(self):
        next(e for e in self.graph['edges'] if e['origin'] == 'extended')['acts'].append('I')
        self.assertTrue(any('acte I' in e for e in check(self.graph)))

    def test_unreachable(self):
        self.graph['edges'] = [e for e in self.graph['edges'] if e['destination'] != 'mine']
        self.assertTrue(any('inatteignables' in e for e in check(self.graph)))


if __name__ == '__main__':
    unittest.main()
