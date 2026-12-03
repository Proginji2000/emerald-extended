import copy
import unittest
from act2_tiers import tiers
from act2_teams_check import check_party, validate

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
                    'level':{'tier':'gym1','position':0},'nature':'HARDY','iv':15,'ev':0,'ability':'auto_gen3'}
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
    def test_repository(self):
        errors, reports = validate()
        self.assertEqual(errors, [])
        self.assertEqual(len(reports), 60)

if __name__ == '__main__': unittest.main()
