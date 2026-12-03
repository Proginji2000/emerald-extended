import copy
import json
import unittest
from pathlib import Path
from act2_world_check import check, reachable


class WorldTests(unittest.TestCase):
    def setUp(self):
        self.graph = json.loads((Path(__file__).parent / 'world_graph.json').read_text(encoding='utf-8'))

    def test_graph(self):
        self.assertEqual(check(self.graph), [])

    def test_aurore_archives_without_island_access(self):
        facts = {r for e in self.graph['edges'] for r in e['requires']} - {'vanilla_acces_aurore'}
        seen = reachable(self.graph, 'II', facts)
        self.assertIn('mission_aurore', seen)
        self.assertNotIn('aurore', seen)
        edge = next(e for e in self.graph['edges'] if e['id'] == 'e054')
        edge['source'] = 'aurore'
        self.assertTrue(any('preuve principale Aurore' in e for e in check(self.graph)))

    def test_m5_award_requires_m4_but_relay_does_not(self):
        m5 = next(m for m in self.graph['milestones'] if m['phase'] == 5)
        self.assertIn('badge_4', m5['award_requires'])
        self.assertIn('relais', reachable(self.graph, 'II', {'badge_3'}, start='lavandia'))
        m5['award_requires'].remove('badge_4')
        self.assertIn('remise M5 sans garde M4', check(self.graph))

    def test_c2_local_transport_without_surf(self):
        self.assertIn('anse', reachable(self.graph, 'II', {'badge_1'}, start='myokara'))
        edge = next(e for e in self.graph['edges'] if e['id'] == 'e036')
        edge['requires'].append('cs_surf')
        self.assertIn('enquête C2 inaccessible sans Surf', check(self.graph))

    def test_narrative_contract_lists_required_evidence(self):
        root = Path(__file__).resolve().parents[4]
        text = (root / 'docs/act2/level/CHAPTERS_01_02.md').read_text(encoding='utf-8')
        for evidence in ('inland_witness', 'inland_mark', 'coast_witness', 'coast_mark',
                         'delivery_safe', 'cap_alignment', 'cap_base', 'test_date',
                         'halt_log', 'halt_alignment', 'buoy_plan', 'buoy_verified',
                         'outlet_pattern', 'mount_model', 'outlet_trace', 'rubbing'):
            with self.subTest(evidence=evidence):
                self.assertIn(evidence, text)
        self.assertIn('a2.m1', text)
        self.assertIn('badge_1', text)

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
