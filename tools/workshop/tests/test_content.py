"""Rules for trainers, encounters, FR dialogues, quests and the CLI report."""
import copy
import importlib.util
import json
import string
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('ee_validate', ROOT / 'ee_validate.py')
validator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validator)
PILOT = ROOT / 'examples/pilot_chapter.json'


def synthetic_tree(path, width=6):
    """A fake engine tree: ASCII charmap, every glyph `width` px. No game data."""
    chars = string.ascii_letters + string.digits + ' .,!?:'
    lines = ["'%s' = %02X" % (c, i) for i, c in enumerate(chars)]
    lines.append("'\\'' = %02X" % len(chars))
    (path / 'src').mkdir(parents=True)
    (path / 'charmap.txt').write_text('\n'.join(lines) + '\n', encoding='utf-8')
    widths = ', '.join([str(width)] * (len(chars) + 1))
    (path / 'src/fonts.c').write_text(
        'ALIGNED(4) const u8 gFontNormalLatinGlyphWidths[] = {\n    %s\n};\n' % widths, encoding='utf-8')
    return path


class Base(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(PILOT.read_text(encoding='utf-8'))

    def rules(self, glyphs=None):
        return {e['rule'] for e in validator.check(self.data, glyphs).errors}

    def assertRule(self, rule):
        report = validator.check(self.data)
        self.assertIn(rule, {e['rule'] for e in report.errors}, report.errors)

    def assertClean(self):
        report = validator.check(self.data)
        self.assertEqual(report.errors, [])

    def trainer(self, i=0):
        return self.data['trainers'][i]

    def mon(self, trainer=0, i=0):
        return self.data['trainers'][trainer]['party'][i]

    def step(self, step_id):
        return next(s for s in self.data['quests'][0]['steps'] if s['id'] == step_id)

    def add_flags(self, *flags):
        self.data['registry']['flags'].extend(flags)


class PilotTests(Base):
    def test_pilot_passes_without_warning(self):
        report = validator.check(self.data)
        self.assertEqual(report.errors, [])
        self.assertEqual(report.warnings, [])
        self.assertTrue(validator.validate(self.data).startswith('PASS'))

    def test_pilot_follows_spec(self):
        # PILOT_CHAPTER_SPEC: three trainers at R+3/R+4/R+5, no new encounter,
        # one quest with a single reward.
        offsets = [t['party'][0]['level']['ref_offset'] for t in self.data['trainers']]
        self.assertEqual(offsets, [3, 4, 5])
        # Linéon/Hélédelle, Magnéton/Békipan, Gravalanche/Rosélia (National Dex).
        self.assertEqual([[m['species'] for m in t['party']] for t in self.data['trainers']],
                         [[264, 277], [82, 279], [75, 315]])
        self.assertEqual(self.data['encounters'], [])
        self.assertEqual([s.get('reward') for s in self.data['quests'][0]['steps'] if 'reward' in s],
                         ['ee.reward.pilote_annotation'])

    def test_route_example_still_passes(self):
        data = json.loads((ROOT / 'examples/pilot_route.json').read_text(encoding='utf-8'))
        self.assertEqual(validator.check(data).errors, [])


class TrainerTests(Base):
    def test_species_bounds_accepted(self):
        self.mon()['species'] = 1
        self.mon(0, 1)['species'] = 386
        self.assertClean()

    def test_species_outside_gen3_rejected(self):
        for value in (0, 387, 493, True, '264'):
            with self.subTest(value=value):
                self.mon()['species'] = value
                self.assertRule('trainer.species')

    def test_level_bounds(self):
        for value in (1, 100):
            with self.subTest(value=value):
                self.mon()['level'] = value
                self.assertClean()
        for value in (0, 101, -5, 50.0):
            with self.subTest(value=value):
                self.mon()['level'] = value
                self.assertRule('trainer.level')

    def test_level_offset(self):
        self.mon()['level'] = {'ref_offset': 0}
        self.assertClean()
        for value in (-1, 100, None):
            with self.subTest(value=value):
                self.mon()['level'] = {'ref_offset': value}
                self.assertRule('trainer.level')

    def test_four_moves_accepted(self):
        self.mon()['moves'] = [1, 2, 3, 4]
        self.assertClean()

    def test_five_moves_rejected(self):
        self.mon()['moves'] = [1, 2, 3, 4, 5]
        self.assertRule('trainer.moves')

    def test_duplicate_or_invalid_move_rejected(self):
        for moves in ([33, 33], [0], ['tackle']):
            with self.subTest(moves=moves):
                self.mon()['moves'] = moves
                self.assertRule('trainer.moves')

    def test_party_size(self):
        party = self.trainer()['party']
        party.extend(copy.deepcopy(party[0]) for _ in range(4))
        self.assertClean()
        party.append(copy.deepcopy(party[0]))
        self.assertRule('trainer.party_size')
        self.trainer()['party'] = []
        self.assertRule('schema')

    def test_unknown_references(self):
        for field, value in (('registry_id', 1200999), ('map', 'nulle_part'), ('victory_flag', 1000999)):
            with self.subTest(field=field):
                saved = self.trainer()[field]
                self.trainer()[field] = value
                self.assertRule('trainer.ref')
                self.trainer()[field] = saved

    def test_duplicate_registry_id(self):
        self.trainer(1)['registry_id'] = self.trainer(0)['registry_id']
        self.assertRule('trainer.duplicate')

    def test_duplicate_trainer_id(self):
        self.trainer(1)['id'] = self.trainer(0)['id']
        self.assertRule('trainers.duplicate')


class EncounterTests(Base):
    def setUp(self):
        super().setUp()
        weights = [20, 20, 10, 10, 10, 10, 5, 5, 4, 4, 1, 1]
        self.data['encounters'] = [{
            'id': 'ee.test.herbe', 'map': 'route_r', 'method': 'land',
            'slots': [{'species': 263 + (i % 2), 'min_level': 3, 'max_level': 5, 'weight': w}
                      for i, w in enumerate(weights)]}]

    def slot(self, i=0):
        return self.data['encounters'][0]['slots'][i]

    def test_valid_table(self):
        self.assertClean()

    def test_weight_sum(self):
        self.slot()['weight'] = 19
        self.assertRule('encounter.weights')
        self.slot()['weight'] = 21
        self.assertRule('encounter.weights')

    def test_zero_weight(self):
        self.slot()['weight'] = 0
        self.assertRule('encounter.weights')

    def test_species_bounds(self):
        self.slot()['species'] = 386
        self.assertClean()
        for value in (0, 387, 412):
            with self.subTest(value=value):
                self.slot()['species'] = value
                self.assertRule('encounter.species')

    def test_level_range(self):
        self.slot()['min_level'] = self.slot()['max_level'] = 100
        self.assertClean()
        self.slot()['min_level'], self.slot()['max_level'] = 6, 5
        self.assertRule('encounter.levels')
        self.slot()['min_level'], self.slot()['max_level'] = 0, 5
        self.assertRule('encounter.levels')

    def test_method_and_map(self):
        self.data['encounters'][0]['method'] = 'headbutt'
        self.assertRule('encounter.method')
        self.data['encounters'][0]['method'] = 'land'
        self.data['encounters'][0]['map'] = 'nulle_part'
        self.assertRule('encounter.ref')

    def test_duplicate_map_method(self):
        other = copy.deepcopy(self.data['encounters'][0])
        other['id'] = 'ee.test.herbe2'
        self.data['encounters'].append(other)
        self.assertRule('encounter.duplicate')
        other['method'] = 'water'
        self.assertClean()


class DialogueTests(Base):
    def dialogue(self, i=0):
        return self.data['dialogues'][i]

    def test_two_lines_accepted(self):
        self.dialogue()['boxes'] = [['Ligne un.', 'Ligne deux.'], ['Seule.']]
        self.assertClean()

    def test_three_lines_rejected(self):
        self.dialogue()['boxes'] = [['Un.', 'Deux.', 'Trois.']]
        self.assertRule('dialogue.lines_per_box')

    def test_empty_box_or_line_rejected(self):
        for boxes in ([], [[]], [['  ']]):
            with self.subTest(boxes=boxes):
                self.dialogue()['boxes'] = boxes
                self.assertRule('schema')

    def test_raw_control_rejected(self):
        for line in ('Un\\nDeux', 'Un\nDeux', 'Prix $'):
            with self.subTest(line=line):
                self.dialogue()['boxes'] = [[line]]
                self.assertRule('dialogue.control')

    def test_placeholders(self):
        self.dialogue()['boxes'] = [['Salut {PLAYER} !', '{STR_VAR_1}']]
        self.assertClean()
        for line in ('Salut {JOUEUR} !', 'Accolade { seule', 'Fin }'):
            with self.subTest(line=line):
                self.dialogue()['boxes'] = [[line]]
                self.assertRule('dialogue.placeholder')

    def test_references(self):
        self.dialogue()['speaker'] = 'inconnu'
        self.assertRule('dialogue.ref')
        self.dialogue()['speaker'] = 'narration'
        self.dialogue()['text_id'] = 1300999
        self.assertRule('dialogue.ref')

    def test_duplicate_text_id(self):
        self.dialogue(1)['text_id'] = self.dialogue(0)['text_id']
        self.assertRule('dialogue.duplicate')

    def test_trainer_and_npc_refs(self):
        self.data['trainers'][0]['intro'] = 'ee.absent'
        self.assertRule('dialogue.ref')
        self.data['trainers'][0]['intro'] = 'ee.pilote.dlg.t1_intro'
        self.data['npcs'][0]['dialogues'] = ['ee.absent']
        self.assertRule('dialogue.ref')

    def test_unused_dialogue_is_warning(self):
        self.data['npcs'][0]['dialogues'] = []
        report = validator.check(self.data)
        self.assertEqual(report.errors, [])
        self.assertIn('dialogue.unused', {w['rule'] for w in report.warnings})

    def test_width_not_measured_without_tree(self):
        report = validator.check(self.data)
        self.assertTrue(any(n.startswith('dialogue.width_px') for n in report.not_measured))


class WidthTests(unittest.TestCase):
    """Pixel widths with a synthetic engine tree (6 px per glyph)."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.glyphs = validator.load_glyphs(synthetic_tree(Path(self.tmp.name)))
        self.ids = {'texts': {1300256}}

    def tearDown(self):
        self.tmp.cleanup()

    def run_line(self, line):
        d = {'id': 'd', 'text_id': 1300256, 'speaker': 'narration', 'boxes': [[line]]}
        validator.check_dialogue(d, self.ids, {'narration'}, self.glyphs)

    def test_widths_read(self):
        codes, widths = self.glyphs
        self.assertEqual(widths[codes['a']], 6)
        self.assertIn("'", codes)

    def test_line_at_limit(self):
        self.run_line('a' * 34)               # 204 px
        self.run_line('{PLAYER}' + 'a' * 27)  # 42 + 162 = 204 px

    def test_line_too_wide(self):
        with self.assertRaises(validator.Invalid) as ctx:
            self.run_line('a' * 35)           # 210 px
        self.assertEqual(ctx.exception.rule, 'dialogue.width')
        with self.assertRaises(validator.Invalid) as ctx:
            self.run_line('{STR_VAR_1}{STR_VAR_2}' + 'a' * 11)  # 144 + 66 = 210 px
        self.assertEqual(ctx.exception.rule, 'dialogue.width')

    def test_character_outside_charmap(self):
        with self.assertRaises(validator.Invalid) as ctx:
            self.run_line('Café')
        self.assertEqual(ctx.exception.rule, 'dialogue.charset')

    def test_unusable_tree(self):
        with self.assertRaises(validator.Unusable):
            validator.load_glyphs(Path(self.tmp.name) / 'absent')
        (Path(self.tmp.name) / 'src/fonts.c').write_text('/* vide */\n', encoding='utf-8')
        with self.assertRaises(validator.Unusable):
            validator.load_glyphs(Path(self.tmp.name))


class QuestTests(Base):
    def test_step_order_does_not_matter(self):
        self.data['quests'][0]['steps'].reverse()
        self.assertClean()

    def test_required_flag_never_set(self):
        self.add_flags(1000999)
        self.step('drainage')['requires'].append(1000999)
        self.assertRule('quest.unset_flag')

    def test_trainer_requires_flag_never_set(self):
        self.add_flags(1000999)
        self.data['trainers'][0]['requires'] = [1000999]
        self.assertRule('quest.unset_flag')

    def test_flag_set_twice_across_steps(self):
        self.step('rapport')['sets'].append(1000257)
        self.assertRule('quest.flag_set_twice')

    def test_flag_set_twice_in_one_step(self):
        self.step('drainage')['sets'].append(1000262)
        self.assertRule('quest.flag_set_twice')

    def test_flag_set_by_step_and_trainer(self):
        self.step('drainage')['sets'].append(1000264)
        self.assertRule('quest.flag_set_twice')

    def test_reward_duplicate(self):
        self.step('releve')['reward'] = 'ee.reward.pilote_annotation'
        self.assertRule('quest.reward_duplicate')

    def test_reward_duplicate_across_quests(self):
        self.add_flags(1000900)
        self.data['quests'].append({'id': 'ee.test.bis', 'title_fr': 'Bis', 'completion_flag': 1000900,
                                    'steps': [{'id': 'a', 'sets': [1000900], 'reward': 'ee.reward.pilote_annotation'}]})
        self.assertRule('quest.reward_duplicate')

    def test_distinct_rewards_accepted(self):
        self.add_flags(1000900)
        self.data['quests'].append({'id': 'ee.test.bis', 'title_fr': 'Bis', 'completion_flag': 1000900,
                                    'steps': [{'id': 'a', 'sets': [1000900], 'reward': 'ee.reward.autre'}]})
        self.assertClean()

    def test_reward_without_guard(self):
        self.data['quests'][0]['steps'].append({'id': 'bonus', 'requires': [1000258], 'sets': [], 'reward': 'ee.reward.bonus'})
        self.assertRule('quest.reward_guard')

    def test_cycle_is_unreachable(self):
        self.add_flags(1000900, 1000901)
        self.data['quests'][0]['steps'] += [{'id': 'x', 'requires': [1000900], 'sets': [1000901]},
                                            {'id': 'y', 'requires': [1000901], 'sets': [1000900]}]
        rules = self.rules()
        self.assertIn('quest.unreachable_step', rules)
        self.assertNotIn('quest.unset_flag', rules)

    def test_completion_flag_not_set(self):
        self.data['quests'][0]['completion_flag'] = 1000001
        self.assertClean()  # set by "acceptation": allowed, even if early
        self.add_flags(1000999)
        self.data['quests'][0]['completion_flag'] = 1000999
        self.assertRule('quest.completion')

    def test_unknown_flag(self):
        self.step('drainage')['sets'] = [1000999]
        self.assertRule('quest.ref')

    def test_duplicate_step_id(self):
        self.step('drainage')['id'] = 'releve'
        self.assertRule('quest.duplicate')

    def test_unused_flag_is_warning(self):
        self.add_flags(1000999)
        report = validator.check(self.data)
        self.assertEqual(report.errors, [])
        self.assertIn('registry.unused_flag', {w['rule'] for w in report.warnings})


class CliTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def cli(self, *args):
        return subprocess.run([sys.executable, '-I', str(ROOT / 'ee_validate.py'), *map(str, args)],
                              capture_output=True, text=True)

    def write(self, name, text):
        path = self.dir / name
        path.write_text(text, encoding='utf-8')
        return path

    def test_pass_exit_0(self):
        result = self.cli(PILOT)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue(result.stdout.startswith('PASS'))

    def test_json_pass(self):
        result = self.cli('--json', PILOT)
        self.assertEqual(result.returncode, 0, result.stderr)
        report = json.loads(result.stdout)
        self.assertEqual((report['status'], report['exit_code'], report['errors']), ('PASS', 0, []))
        self.assertIn('quests', report['checked'])
        self.assertTrue(any(n.startswith('dialogue.width_px') for n in report['not_measured']))

    def test_json_fail_exit_1(self):
        data = json.loads(PILOT.read_text(encoding='utf-8'))
        data['trainers'][0]['party'][0]['species'] = 999
        data['encounters'] = [{'id': 'e', 'map': 'route_r', 'method': 'land',
                               'slots': [{'species': 1, 'min_level': 1, 'max_level': 1, 'weight': 50}]}]
        result = self.cli('--json', self.write('bad.json', json.dumps(data)))
        self.assertEqual(result.returncode, 1)
        report = json.loads(result.stdout)
        self.assertEqual(report['status'], 'FAIL')
        rules = {e['rule'] for e in report['errors']}
        self.assertTrue({'trainer.species', 'encounter.weights'} <= rules, rules)

    def test_text_fail_exit_1(self):
        result = self.cli(self.write('dup.json', '{"schema": 1, "schema": 1}'))
        self.assertEqual(result.returncode, 1)
        self.assertIn('json.duplicate_key', result.stderr)

    def test_unreadable_exit_2(self):
        for path in (self.dir / 'absent.json', self.write('broken.json', '{"schema": ')):
            with self.subTest(path=path.name):
                result = self.cli('--json', path)
                self.assertEqual(result.returncode, 2)
                self.assertEqual(json.loads(result.stdout)['status'], 'ERROR')

    def test_bad_arguments_exit_2(self):
        self.assertEqual(self.cli('--inconnu', PILOT).returncode, 2)

    def test_engine_tree(self):
        tree = synthetic_tree(self.dir / 'tree')
        result = self.cli('--json', '--engine-tree', tree, PILOT)
        report = json.loads(result.stdout)
        # The synthetic charmap has no accents: the FR text is refused, measured.
        self.assertEqual(result.returncode, 1)
        self.assertIn('dialogue.width_px', report['checked'])
        self.assertIn('dialogue.charset', {e['rule'] for e in report['errors']})
        self.assertEqual(self.cli('--engine-tree', self.dir / 'absent', PILOT).returncode, 2)


if __name__ == '__main__':
    unittest.main()
