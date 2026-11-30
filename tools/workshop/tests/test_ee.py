import copy
import importlib
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
ee = importlib.import_module('ee')
ee_pack = importlib.import_module('ee_pack')
ee_tree = importlib.import_module('ee_tree')
ee_apply = importlib.import_module('ee_apply')

CHARMAP = """' ' = 00
'a' = D5
'b' = D6
'é' = 1B
'\\'' = B4
'!' = AB
PLAYER = FD 01
"""


def fake_tree(tmp):
    t = Path(tmp)
    (t / 'charmap.txt').write_text(CHARMAP, encoding='utf-8')
    (t / 'src').mkdir()
    widths = ','.join('0x06' for _ in range(0x100))
    (t / 'src' / 'fonts.c').write_text('const u8 gFontNormalLatinGlyphWidths[] = {%s};\n' % widths)
    (t / 'src' / 'menu.c').write_text('static const struct WindowTemplate sStandardTextBox_WindowTemplates[] = {\n'
                                      '{ .width = 27, .height = 4, },\n DUMMY_WIN_TEMPLATE };\n')
    inc = t / 'include' / 'constants'
    inc.mkdir(parents=True)
    (inc / 'flags.h').write_text('#define FLAG_UNUSED_0x020 0x20 // Unused Flag\n#define FLAG_UNUSED_0x021 0x21\n'
                                 '#define FLAG_ALIAS FLAG_UNUSED_0x021\n#endif\n')
    (t / 'src' / 'x.c').write_text('int a = FLAG_UNUSED_0x021;\n')
    return t


class PackTests(unittest.TestCase):
    def setUp(self):
        self.pack = ee_pack.template('essai')

    def errors(self):
        return ee_pack.validate(self.pack).errors

    def test_template_valid_offline(self):
        self.assertEqual(self.errors(), [])

    def test_bad_id(self):
        with self.assertRaises(ee_pack.PackError):
            ee_pack.template('Bad-Id')

    def test_wrong_group_rejected(self):
        self.pack['map']['group'] = 'gMapGroup_TownsAndRoutes'
        self.assertTrue(any('groupe réservé' in e for e in self.errors()))

    def test_row_length(self):
        self.pack['map']['rows'][3] = '.'
        self.assertTrue(any('rows' in e for e in self.errors()))

    def test_map_too_big(self):
        p = ee_pack.template('grand', 200, 100)
        self.assertTrue(any('trop grande' in e for e in ee_pack.validate(p).errors))

    def test_npc_on_tree(self):
        self.pack['npcs'][0].update(x=0, y=0)
        self.assertTrue(any('bloquante' in e for e in self.errors()))

    def test_tile_collision_between_entities(self):
        n = self.pack['npcs'][0]
        self.pack['trainers'][0].update(x=n['x'], y=n['y'])
        self.assertTrue(any('déjà prise' in e for e in self.errors()))

    def test_unknown_dialogue(self):
        self.pack['npcs'][0]['dialogue'] = 'nope'
        self.assertTrue(any('dialogue inconnu' in e for e in self.errors()))

    def test_three_line_page(self):
        self.pack['dialogues']['guide'][0].append('trop')
        self.assertTrue(any('1 à 2 lignes' in e for e in self.errors()))

    def test_unreachable_npc_walled_in(self):
        m = self.pack['map']
        x, y = self.pack['npcs'][0]['x'], self.pack['npcs'][0]['y']
        rows = [list(r) for r in m['rows']]
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            rows[y + dy][x + dx] = 'T'
        m['rows'] = [''.join(r) for r in rows]
        self.assertTrue(any('inaccessible' in e for e in self.errors()))

    def test_ledge_trap_is_softlock(self):
        m = self.pack['map']
        m['legend']['L'] = {'name': 'corniche', 'metatile': 1, 'collision': 0, 'elevation': 3, 'ledge': 'down'}
        y = m['height'] - 3
        rows = [list(r) for r in m['rows']]
        for x in range(1, m['width'] - 1):
            rows[y][x] = 'L'          # one-way line: the strip below cannot come back
        m['rows'] = [''.join(r) for r in rows]
        self.pack['npcs'][0].update(x=5, y=m['height'] - 2)
        self.pack['signs'][0].update(x=6, y=m['height'] - 2)
        self.pack['trainers'][0].update(x=7, y=m['height'] - 2)
        errs = self.errors()
        self.assertTrue(any('softlock' in e for e in errs), errs)

    def test_encounters_need_grass_tiles(self):
        m = self.pack['map']
        m['rows'] = [r.replace('g', '.') for r in m['rows']]
        self.assertTrue(any('grass' in e for e in self.errors()))

    def test_encounter_slots(self):
        self.pack['encounters']['land']['mons'].pop()
        self.assertTrue(any('12 emplacements' in e for e in self.errors()))

    def test_closed_act_not_implemented(self):
        self.pack['acts']['II']['open'] = False
        self.assertTrue(any('pas implémenté' in e for e in self.errors()))


class PilotTests(unittest.TestCase):
    def test_pilot_pack_validates_offline(self):
        pack = ee_pack.load(ROOT / 'examples' / 'aube')
        self.assertEqual(ee_pack.validate(pack).errors, [])
        self.assertEqual(pack['attach'][0]['offset'], -6)


class TextTests(unittest.TestCase):
    def test_charmap_and_encoding(self):
        with tempfile.TemporaryDirectory() as d:
            t = fake_tree(d)
            cm = ee_tree.load_charmap(t)
            self.assertEqual(cm["'"], b'\xb4')
            self.assertEqual(ee_tree.encode_pages([['ab', 'a!'], ['é']], cm),
                             bytes([0xD5, 0xD6, 0xFE, 0xD5, 0xAB, 0xFB, 0x1B, 0xFF]))
            self.assertEqual(ee_tree.decode_bytes(bytes([0xD5, 0xFE, 0xD6, 0xFF]), cm), 'a\nb$')

    def test_width_and_window(self):
        with tempfile.TemporaryDirectory() as d:
            t = fake_tree(d)
            cm, w = ee_tree.load_charmap(t), ee_tree.glyph_widths(t)
            self.assertEqual(ee_tree.line_width('abab', cm, w), 24)
            self.assertEqual(ee_tree.message_window(t), (216, 2))
            self.assertEqual(ee_tree.line_width('{PLAYER}', cm, w), 42)

    def test_unknown_char_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            cm = ee_tree.load_charmap(fake_tree(d))
            with self.assertRaises(ee_tree.TreeError):
                ee_tree.encode_line('z', cm)

    def test_overlong_line_rejected_with_tree(self):
        with tempfile.TemporaryDirectory() as d:
            t = fake_tree(d)
            msgs = []
            rep = ee_pack.Report()
            pack = {'dialogues': {'k': [['a' * 37]]}}
            ee_pack.check_texts(pack, str(t), rep)
            self.assertTrue(any('222 px' in e for e in rep.errors), rep.errors)
            pack = {'dialogues': {'k': [['a' * 36]]}}
            rep = ee_pack.Report()
            ee_pack.check_texts(pack, str(t), rep)
            self.assertEqual(rep.errors, [])


class ApplyPartsTests(unittest.TestCase):
    def test_pool_counts_only_unreferenced(self):
        with tempfile.TemporaryDirectory() as d:
            t = fake_tree(d)
            pool = ee_tree.unused_pool(t, 'flags')
            self.assertEqual(pool, [('FLAG_UNUSED_0x020', 0x20)])

    def test_replace_block_idempotent(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / 'f.h'
            p.write_text('a\n#endif\n')
            for body in ('X\n', 'X\n', 'Y\n'):
                ee_apply.replace_block(p, '// b', '// e', body, anchor=r'^#endif')
            self.assertEqual(p.read_text(), 'a\n// b\nY\n// e\n#endif\n')

    def test_refuses_pristine_tree(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(ee_apply.ApplyError):
                ee_apply.require_copy(d)

    def test_scripts_inc_and_map_json(self):
        with tempfile.TemporaryDirectory() as d:
            t = fake_tree(d)
            pack = ee_pack.template('essai')
            pack['dialogues'] = {k: [['a', 'b']] for k in pack['dialogues']}
            entry = {'trainers': {'gamin': {'const': 'TRAINER_EE_ESSAI_GAMIN', 'value': 855}}}
            text = ee_apply.scripts_inc(pack, entry, ee_tree.load_charmap(t))
            self.assertIn('EeEssai_EventScript_Gamin::', text)
            self.assertIn('trainerbattle_single TRAINER_EE_ESSAI_GAMIN, EeEssai_Text_GaminIntro', text)
            self.assertIn('EeEssai_Text_Guide:\n\t.byte 0xD5,0xFE,0xD6,0xFF', text)
            mj = ee_apply.map_json(pack, entry)
            self.assertEqual(mj['id'], 'MAP_EE_ESSAI')
            self.assertEqual([o['trainer_type'] for o in mj['object_events']],
                             ['TRAINER_TYPE_NONE', 'TRAINER_TYPE_NORMAL'])

    def test_cli_new_map_and_validate(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(ee.main(['new-map', 'cli_test', '--out', d]), 0)
            self.assertEqual(ee.main(['validate', str(Path(d) / 'cli_test')]), 0)
            self.assertEqual(ee.main(['validate', str(Path(d) / 'cli_test'), '--strict']), 2)


if __name__ == '__main__':
    unittest.main()
