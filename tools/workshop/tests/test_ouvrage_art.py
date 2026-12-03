"""Invariants du décor EeOuvrage et provenance des métatuiles ajoutées."""
import copy
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import ee_pack
import ee_quest

ORIGINAL = ROOT / 'examples/passage/pack_v2.json'
ART = ROOT / 'examples/passage/pack_v2.art.json'
# GraniteCave_1F et B1F : couples collision/élévation relevés dans le condensé.
VANILLA = {(539, 1, 0), (540, 1, 0), (530, 1, 0), (528, 1, 0),
           (548, 1, 0), (521, 1, 0), (547, 1, 0), (514, 1, 0), (515, 1, 0),
           (537, 1, 0), (529, 1, 0)}


def ouvrage(p):
    return next(m for m in p['maps'] if m['name'] == 'EeOuvrage')


class OuvrageArt(unittest.TestCase):
    def setUp(self):
        self.orig = ee_pack.load(ORIGINAL)
        self.art = ee_pack.load(ART)
        self.old = ouvrage(self.orig)
        self.new = ouvrage(self.art)

    def test_only_decor_changes(self):
        p = copy.deepcopy(self.art)
        m = ouvrage(p)
        for k in ('border', 'legend', 'rows'):
            m[k] = copy.deepcopy(self.old[k])
        self.assertEqual(p, self.orig)
        self.assertEqual((self.new['width'], self.new['height']), (24, 14))
        self.assertTrue(all(len(r) == 24 for r in self.new['rows']))
        self.assertEqual(len(self.new['rows']), 14)

    def test_attestation_and_collisions_for_all_scenarios(self):
        known = VANILLA | {(v['metatile'], v['collision'], v['elevation'])
                           for v in self.old['legend'].values()}
        for v in self.new['legend'].values():
            self.assertIn((v['metatile'], v['collision'], v['elevation']), known)
        self.assertTrue(set(self.new['border']) <= {529, 537})
        for (_, old), (_, new) in zip(ee_quest.scenarios(self.old, None), ee_quest.scenarios(self.new, None)):
            for y in range(14):
                for x in range(24):
                    a, b = self.old['legend'][old[y][x]], self.new['legend'][new[y][x]]
                    self.assertEqual(a['collision'], b['collision'], (x, y))
                    if a['collision'] == 0:
                        self.assertEqual(a['elevation'], b['elevation'], (x, y))
            old_reach, _ = ee_quest.reach_z(dict(self.old, rows=old), [(3, 13)])
            new_reach, _ = ee_quest.reach_z(dict(self.new, rows=new), [(3, 13)])
            self.assertEqual(old_reach, new_reach)
            self.assertIn((11, 2), new_reach)
            if new[10][22] == 'L':
                self.assertIn((22, 10), new_reach)
                from_hugo, _ = ee_quest.reach_z(dict(self.new, rows=new), [(11, 2)])
                self.assertIn((22, 10), from_hugo)

    def test_continuous_edges(self):
        rows = self.new['rows']
        self.assertEqual(rows[0], 'A' + 'F' * 22 + 'B')
        self.assertEqual(rows[13], 'EGGM' + 'G' * 19 + 'H')
        self.assertTrue(all(r[0] == 'C' and r[-1] == 'D' for r in rows[1:13]))
        self.assertTrue(all(rows[y][9] == 'D' and rows[y][14] == 'C' for y in range(4, 13)))

    def test_pack_validation(self):
        self.assertEqual(ee_pack.validate(self.art).errors, [])


if __name__ == '__main__':
    unittest.main()
