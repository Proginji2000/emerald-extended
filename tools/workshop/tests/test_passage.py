"""Non-régression de l'archive ee-pack/1 et du manifeste de conception Passage.

NE JAMAIS APPLIQUER pack.json : sa connexion est permanente et non gardée.
Le chapitre distribué est pack_v2.json, testé par test_passage_v2.py.
"""
import importlib
import json
import subprocess
import sys
import unittest
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
ee_pack = importlib.import_module('ee_pack')
ee_quest = importlib.import_module('ee_quest')
PASSAGE = ROOT / 'examples' / 'passage'
MAX_CHARS = 30  # même plafond que le pack aube (mesuré 208 px sur l'arbre FR) ; mesure réelle : ee validate --tree
FLAG_RANGE = (1000256, 1000511)
VAR_RANGE = (1100256, 1100511)
TRAINER_RANGE = (1200256, 1200511)
TEXT_FLOOR = 1300256


def load_manifest():
    return json.loads((PASSAGE / 'chapter.json').read_text(encoding='utf-8'))


class PassageTrapdoor(unittest.TestCase):
    def test_closed_tile_preserves_walkable_elevation_when_opened(self):
        pack = ee_pack.load(PASSAGE / 'pack_v2.json')
        m = next(m for m in pack['maps'] if m['name'] == 'EeOuvrage')
        warp = next(w for w in m['warps'] if w['id'] == 'trappe')
        self.assertEqual((warp['x'], warp['y']), (22, 10))
        closed = m['legend'][m['rows'][10][22]]
        self.assertEqual((closed['metatile'], closed['collision'], closed['elevation']), (368, 1, 3))
        rule = next(r for r in m['tile_rules'] if r['if'] == {'flag': 'drained'})
        opened_char = next(ch for x, y, ch in rule['set'] if (x, y) == (22, 10))
        opened = m['legend'][opened_char]
        self.assertEqual((opened['metatile'], opened['collision'], opened['elevation']), (575, 0, 3))
        for x, y in ((22, 9), (21, 10)):
            self.assertEqual(m['legend'][m['rows'][y][x]]['elevation'], closed['elevation'])
        trainers = {t['id']: 'TRAINER_TEST' for t in m['trainers']}
        scripts = ee_quest.map_scripts(pack, m, ee_quest.Names(pack),
                                       dict(ee_quest.map_ctx(pack), rewards=[]), trainers)
        self.assertIn('setmetatile 22, 10, 575, FALSE', scripts)


class PassageNpcHints(unittest.TestCase):
    def test_hints_do_not_disclose_valve_roles_or_settings(self):
        manifest = {d['id']: d['boxes'] for d in load_manifest()['dialogues']}
        legacy = ee_pack.load(PASSAGE / 'pack.json')['dialogues']
        current = ee_pack.load(PASSAGE / 'pack_v2.json')['dialogues']
        technician = current['technicien']
        pages = [manifest['ee.pilote.dlg.habitante'],
                 manifest['ee.pilote.dlg.technicien'], legacy['technicien'],
                 current['habitante'], technician['default']]
        pages.extend(variant['pages'] for variant in technician['variants'])
        # Rôles hydrauliques et consignes de réglage, sans viser les panneaux.
        forbidden = ('role', 'arrivee', 'derivation', 'decharge',
                     'fermee', 'ouverte', 'ecouler', 'solution')
        for dialogue in pages:
            text = ' '.join(line for box in dialogue for line in box).casefold()
            text = ''.join(c for c in unicodedata.normalize('NFD', text)
                           if unicodedata.category(c) != 'Mn')
            for word in forbidden:
                self.assertNotIn(word, text, text)


class PassageLegacyPack(unittest.TestCase):
    def setUp(self):
        self.pack = ee_pack.load(PASSAGE / 'pack.json')

    def test_pack_validates_without_tree(self):
        rep = ee_pack.validate(self.pack)
        self.assertEqual(rep.errors, [])
        self.assertTrue(any('NOT MEASURED' in w for w in rep.warnings))

    def test_archive_header_identifies_distributed_pack(self):
        self.assertIn('ARCHIVE DE TEST', self.pack['title_fr'])
        warning = self.pack['usage_warning']
        for text in ('NE JAMAIS APPLIQUER', 'ee-pack/1', 'connexion permanente',
                     'non gardée', 'pack_v2.json', 'ee-pack/2'):
            self.assertIn(text, warning)
        self.assertIn(warning, ee_pack.validate(self.pack).warnings)

    def test_cli_validate_warns_about_archive(self):
        res = subprocess.run([sys.executable, '-I', str(ROOT / 'ee.py'), 'validate', str(PASSAGE)],
                             capture_output=True, text=True)
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)
        self.assertIn('PASS', res.stdout)
        self.assertIn('warn  : ' + self.pack['usage_warning'], res.stdout)

    def test_content_floor(self):
        p = self.pack
        self.assertGreaterEqual(len(p['npcs']), 2)
        self.assertGreaterEqual(len(p['trainers']), 2)
        self.assertGreaterEqual(len(p['signs']), 1)
        # PILOT_CHAPTER_SPEC : aucune rencontre sauvage nouvelle sur R, donc ni table ni hautes herbes
        self.assertNotIn('encounters', p)
        self.assertFalse(any(e.get('grass') for e in p['map']['legend'].values()))

    def test_no_collision_hazards_and_distinct_from_aube(self):
        legend = self.pack['map']['legend']
        # eau décorative et paroi de l'ouvrage : bloquantes (pas de Surf ni de pêche, aucune CS requise)
        for e in legend.values():
            if e['name'].startswith(('eau', 'parement', 'crête', 'pied', 'entrée', 'arbre', 'panneau')):
                self.assertEqual(e['collision'], 1, e['name'])
        aube = ee_pack.load(ROOT / 'examples' / 'aube' / 'pack.json')
        self.assertNotEqual(self.pack['map']['num'], aube['map']['num'])
        self.assertNotEqual(self.pack['map']['name'], aube['map']['name'])
        # raccord retenu : bord est libre de Clémenti-Ville (docs/workshop/PASSAGE_LEVEL_DESIGN.md) ;
        # jamais l'arête ouest de la Route 101 réservée à aube
        self.assertEqual(self.pack['attach'], [{'map': 'MAP_OLDALE_TOWN', 'direction': 'left', 'offset': 0}])
        self.assertNotIn('MAP_ROUTE101', {a['map'] for a in self.pack['attach']})
        self.assertEqual(aube['attach'], [{'map': 'MAP_ROUTE101', 'direction': 'right', 'offset': -6}])

    def test_trees_are_whole_2x2_blocks(self):
        m = self.pack['map']
        quarter = {468: (0, 0), 469: (1, 0), 476: (0, 1), 477: (1, 1)}
        for y, row in enumerate(m['rows']):
            for x, ch in enumerate(row):
                mt = m['legend'][ch]['metatile']
                if mt in quarter:
                    self.assertEqual(quarter[mt], (x % 2, y % 2), (x, y))

    def test_dialogue_shape_and_width(self):
        for key, pages in self.pack['dialogues'].items():
            for page in pages:
                self.assertLessEqual(len(page), 2, key)
                for line in page:
                    self.assertLessEqual(len(line), MAX_CHARS, '%s : %r' % (key, line))


class PassageManifest(unittest.TestCase):
    def test_validator_passes(self):
        res = subprocess.run([sys.executable, '-I', str(ROOT / 'ee_validate.py'), '--json',
                              str(PASSAGE / 'chapter.json')], capture_output=True, text=True)
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)
        report = json.loads(res.stdout)
        self.assertEqual(report['status'], 'PASS')
        self.assertEqual(report['errors'], [])

    def test_ids_in_allocated_ranges(self):
        reg = load_manifest()['registry']
        for f in reg['flags']:
            self.assertTrue(f == 1000001 or FLAG_RANGE[0] <= f <= FLAG_RANGE[1], f)
        for v in reg['vars']:
            self.assertTrue(1100001 <= v <= 1100255 or VAR_RANGE[0] <= v <= VAR_RANGE[1], v)
        for t in reg['trainers']:
            self.assertTrue(TRAINER_RANGE[0] <= t <= TRAINER_RANGE[1], t)
        for x in reg['texts']:
            self.assertGreaterEqual(x, TEXT_FLOOR)

    def test_dialogue_shape_and_width(self):
        for d in load_manifest()['dialogues']:
            for box in d['boxes']:
                self.assertLessEqual(len(box), 2, d['id'])
                for line in box:
                    self.assertLessEqual(len(line), MAX_CHARS, '%s : %r' % (d['id'], line))

    def test_chapter_beats_present(self):
        m = load_manifest()
        steps = [s['id'] for s in m['quests'][0]['steps']]
        for needed in ('invitation', 'briefing', 'acceptation', 'drainage', 'releve', 'rapport'):
            self.assertIn(needed, steps)
        self.assertEqual(len(m['trainers']), 3)
        self.assertGreaterEqual(len(m['save_points']), 5)
        self.assertEqual(sorted(j['pilot_step'] for j in m['journal']), [1, 1, 2, 3, 5])

    def test_pack_trainers_match_manifest_route(self):
        pack = ee_pack.load(PASSAGE / 'pack.json')
        route = [t for t in load_manifest()['trainers'] if t['map'] == 'route_r']
        self.assertEqual(len(route), len(pack['trainers']))


if __name__ == '__main__':
    unittest.main()
