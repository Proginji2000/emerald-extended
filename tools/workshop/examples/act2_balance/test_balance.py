import copy
import json
import os
from pathlib import Path
import tempfile
import unittest
from act2_tiers import tiers
from act2_teams_check import check_party, validate, audit_evidence, load_evidence

class TierTests(unittest.TestCase):
    def test_reference_60(self):
        t = tiers([60]*6)
        self.assertEqual(list(t['tiers'].values()), [[63,65],[67,69],[70,72],[73,75],[76,78],[79,81],[82,84],[85,87],[88,92]])
    def test_references_and_max(self):
        for r in (40,60,80,95):
            t = tiers([r]*6)
            spans = list(t['tiers'].values())
            self.assertTrue(all(1 <= lo <= hi <= 100 for lo,hi in spans))
            self.assertEqual([x[0] for x in spans], sorted(x[0] for x in spans))
        self.assertEqual(tiers([95]*6)['reference'],92)
        self.assertEqual(tiers([80]*6)['tiers']['league'][1],100)
    def test_three_and_even_median(self):
        t = tiers([30,60,90])
        self.assertEqual(t['raw_reference'],60)
        self.assertTrue(t['warnings'])
        self.assertEqual(tiers([30,40,70,90])['raw_reference'],40)
    def test_invalid(self):
        for levels in ([],[0],[101],[True],[1]*7):
            with self.assertRaises(ValueError): tiers(levels)

class TeamTests(unittest.TestCase):
    def setUp(self):
        self.ranges = tiers([60]*6)['tiers']
        self.mon = {'species':264,'types':['normal'],'moves':['Headbutt'],'item':'ORAN_BERRY',
                    'level':{'tier':'gym1','position':0},'nature':'HARDY','iv':15,'ev':0,'ability':'PICKUP'}
    def test_valid_and_coverage(self):
        errors, types = check_party({'party':[self.mon]}, 'gym1', self.ranges)
        self.assertEqual(errors, [])
        self.assertEqual(types, {'normal'})
    def test_reject_bad_values_and_duplicate(self):
        m = copy.deepcopy(self.mon)
        m.update(species=387, item='MODERN_ITEM', moves=['x']*5, level={'tier':'gym1','position':3})
        errors, _ = check_party({'party':[self.mon,self.mon,m]}, 'gym1', self.ranges)
        self.assertTrue(any('répétée' in e for e in errors))
        self.assertTrue(any('1..386' in e for e in errors))
        self.assertTrue(any('objet' in e for e in errors))
        self.assertTrue(any('capacités' in e for e in errors))
        self.assertTrue(any('niveau' in e for e in errors))
    def test_story_order_and_badges(self):
        root = Path(__file__).parent
        gyms = json.loads((root / 'gyms.json').read_text())['data']
        self.assertEqual([x['badge_mastery'] for x in gyms],
                         ['Discernement', 'Appui', 'Mémoire', 'Sang-froid',
                          'Continuité', 'Lecture', 'Vigilance', 'Mesure'])
        league = json.loads((root / 'league2.json').read_text())['data']
        self.assertEqual([x['id'] for x in league[-2:]], ['league_6', 'league_5'])

    def test_repository(self):
        errors, reports = validate()
        self.assertEqual(errors, [])
        self.assertEqual(len(reports), 60)

class EvidenceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        path = os.environ.get('EE_GEN3_TREE')
        if not path or not Path(path).is_dir():
            raise unittest.SkipTest('EE_GEN3_TREE absent : sources Gen III non fournies')
        cls.tree = path

    def test_species_names_and_abilities(self):
        abilities, moves = load_evidence(self.tree)
        self.assertIn('PICKUP', abilities[264])
        self.assertNotIn('TRUANT', abilities[264])
        self.assertIn((9, 'HEADBUTT'), moves[264])

    def test_level_threshold(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            mon = {'species': 264, 'ability': 'PICKUP', 'moves': ['Belly Drum'],
                   'level': {'tier': 'gym1', 'position': 0}}
            (root / 'gyms.json').write_text(json.dumps({'data': [{'champion': {'id': 'probe', 'party': [mon]}, 'trainers': []}]}))
            for name in ('league2.json', 'rematches.json'):
                (root / name).write_text(json.dumps({'data': []}))
            low, _, _ = audit_evidence(root, 40, self.tree)
            high, _, _ = audit_evidence(root, 60, self.tree)
            self.assertEqual(low['move_not_proven'], 1)
            self.assertEqual(high['level_move_verified'], 1)

    def test_incompatible_ability_and_move_not_proven(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            mon = {'species': 264, 'ability': 'TRUANT', 'moves': ['Headbutt', 'Not A Move'],
                   'level': {'tier': 'gym1', 'position': 0}}
            (root / 'gyms.json').write_text(json.dumps({'data': [{'champion': {'id': 'probe', 'party': [mon]}, 'trainers': []}]}))
            for name in ('league2.json', 'rematches.json'):
                (root / name).write_text(json.dumps({'data': []}))
            counts, errors, unknown = audit_evidence(root, 60, self.tree)
            self.assertEqual(counts['slots'], 1)
            self.assertEqual(counts['fully_verified'], 0)
            self.assertEqual(counts['level_move_verified'], 1)
            self.assertEqual(counts['move_not_proven'], 1)
            self.assertTrue(any('incompatible' in e for e in errors))
            self.assertTrue(any('Not A Move' in e for e in unknown))

if __name__ == '__main__': unittest.main()
