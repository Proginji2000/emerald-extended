import copy
import importlib
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
apply = importlib.import_module('ee_apply')
pack = importlib.import_module('ee_pack')
quest = importlib.import_module('ee_quest')


class TrainerOptions(unittest.TestCase):
    def test_iv_encoding_and_item(self):
        trainer = {'id': 'test', '_pack': 'pack', 'name': 'A', 'class': 'CLASS',
                   'music': 'MUSIC', 'pic': 'PIC', 'party': [
                       {'species': 'SPECIES_A', 'level': 10, 'iv': 17, 'held_item': 'ITEM_BERRY'},
                       {'species': 'SPECIES_B', 'level': 11}]}
        party, entry = apply.trainer_struct(trainer, 'TRAINER_TEST', {'A': b'\x01'})
        self.assertIn('struct TrainerMonItemDefaultMoves', party)
        self.assertIn('.iv = 140,', party)
        self.assertIn('.heldItem = ITEM_BERRY,', party)
        self.assertIn('.heldItem = ITEM_NONE,', party)
        self.assertIn('ITEM_DEFAULT_MOVES(', entry)
        for iv in range(32):
            encoded = (iv * 255 + 30) // 31
            self.assertEqual(encoded * 31 // 255, iv)

    def test_custom_moves_with_item_iv_and_relative_level(self):
        trainer = {'id': 'test', '_pack': 'pack', 'name': 'A', 'class': 'CLASS',
                   'music': 'MUSIC', 'pic': 'PIC', 'party': [
                       {'species': 'SPECIES_A', 'level': 203, 'iv': 17,
                        'held_item': 'ITEM_BERRY', 'moves': ['MOVE_POUND', 'MOVE_TACKLE']},
                       {'species': 'SPECIES_B', 'level': 10, 'moves': ['MOVE_GROWL']}]}
        party, entry = apply.trainer_struct(trainer, 'TRAINER_TEST', {'A': b'\x01'})
        self.assertIn('struct TrainerMonItemCustomMoves', party)
        self.assertIn('.iv = 140,', party)
        self.assertIn('.lvl = 203,', party)
        self.assertIn('.heldItem = ITEM_BERRY,', party)
        self.assertIn('.heldItem = ITEM_NONE,', party)
        self.assertIn('.moves = {MOVE_POUND, MOVE_TACKLE},', party)
        self.assertIn('ITEM_CUSTOM_MOVES(', entry)
        del trainer['party'][0]['held_item']
        party, entry = apply.trainer_struct(trainer, 'TRAINER_TEST', {'A': b'\x01'})
        self.assertIn('struct TrainerMonNoItemCustomMoves', party)
        self.assertIn('NO_ITEM_CUSTOM_MOVES(', entry)

    def test_move_validation_and_party_consistency(self):
        for moves, valid in [(['MOVE_POUND'], True), (['MOVE_PSYCHO_BOOST'], True),
                             (['MOVE_INEXISTANT'], False), ([], False),
                             (['MOVE_POUND'] * 5, False), (['MOVE_NONE'], False),
                             ([1], False), ('MOVE_POUND', False)]:
            report = pack.Report()
            pack.check_trainer_options({'moves': moves}, report, 'test')
            self.assertEqual(not report.errors, valid, report.errors)
        report = pack.Report()
        pack.check_party_moves({'id': 'x', 'party': [{'moves': ['MOVE_POUND']}, {}]}, report)
        self.assertTrue(report.errors)

    def test_validate_options(self):
        with tempfile.TemporaryDirectory() as tmp:
            items = Path(tmp) / 'include/constants/items.h'
            items.parent.mkdir(parents=True)
            items.write_text('#define ITEM_BERRY 1\n')
            for mon, valid in [({'iv': 31, 'held_item': 'ITEM_BERRY'}, True),
                               ({'held_item': 'ITEM_UNKNOWN'}, False),
                               ({'iv': 32}, False), ({'iv': {'hp': 1}}, False),
                               ({'moves': ['MOVE_INEXISTANT']}, False),
                               ({'ability': 0}, False), ({'nature': 'NATURE_HARDY'}, False)]:
                report = pack.Report()
                pack.check_trainer_options(mon, report, 'test', tmp)
                self.assertEqual(not report.errors, valid, report.errors)

    def test_moves_validated_in_both_pack_schemas(self):
        for path in (ROOT / 'examples/aube', ROOT / 'examples/passage/pack_v2.json'):
            data = pack.load(path)
            if data['schema'] == 'ee-pack/1':
                party = data['trainers'][0]['party']
            else:
                party = next(iter(quest.map_ctx(data)['trainers'].values()))['party']
            for mon in party:
                mon['moves'] = ['MOVE_POUND']
            self.assertFalse(any('moves' in e or 'attaque inconnue' in e for e in pack.validate(data).errors))
            party[0]['moves'] = ['MOVE_INEXISTANT']
            self.assertTrue(any('attaque inconnue' in e for e in pack.validate(data).errors))
            party[0]['moves'] = ['MOVE_POUND'] * 5
            self.assertTrue(any('1 à 4 attaques' in e for e in pack.validate(data).errors))

    def test_passage_trainer_bytes_unchanged(self):
        p = pack.load(ROOT / 'examples/passage/pack_v2.json')
        for t in quest.map_ctx(p)['trainers'].values():
            t = copy.deepcopy(t)
            t['_pack'] = p['id']
            for mon in t['party']:
                if isinstance(mon['level'], dict):
                    mon['level'] = quest.RELATIVE_LEVEL_BASE + mon['level']['ref_offset']
            cm = {c: bytes([i + 1]) for i, c in enumerate(sorted(set(t['name'])))}
            party, entry = apply.trainer_struct(t, 'TRAINER_TEST', cm)
            ident = 'sParty_Ee%s' % ''.join(x.capitalize() for x in (t['_pack'] + '_' + t['id']).split('_'))
            mons = ''.join('    {\n    .iv = 0,\n    .lvl = %d,\n    .species = %s,\n    },\n' %
                           (m['level'], m['species']) for m in t['party'])
            old = 'static const struct TrainerMonNoItemDefaultMoves %s[] = {\n%s};\n' % (ident, mons.rstrip(',\n') + '\n')
            self.assertEqual(party.encode(), old.encode())
            name = apply.ee_tree.encode_line(t['name'], cm) + b'\xff'
            old_entry = ('    [%s] =\n    {\n        .trainerClass = %s,\n        .encounterMusic_gender = %s,\n'
                         '        .trainerPic = %s,\n        .trainerName = {%s},\n        .items = {},\n'
                         '        .doubleBattle = FALSE,\n        .aiFlags = AI_SCRIPT_CHECK_BAD_MOVE,\n'
                         '        .party = NO_ITEM_DEFAULT_MOVES(%s),\n    },\n') % (
                'TRAINER_TEST', t['class'], t['music'], t['pic'], ','.join('0x%02X' % b for b in name), ident)
            self.assertEqual(entry.encode(), old_entry.encode())
