"""Audits statiques ciblés ; EE_TRAINER_AUDIT_TREES désigne le ou les arbres C.

Les arbres peuvent être séparés par os.pathsep. Sans variable, les contrôles C
sont sautés : la suite portable ne prétend pas avoir vérifié les ressources.
L'arbre doit déjà contenir les deux packs appliqués, avant compilation.
"""
import copy
import importlib
import json
import os
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
ee_apply = importlib.import_module('ee_apply')
ee_quest = importlib.import_module('ee_quest')


def packs():
    aube = json.loads((ROOT / 'examples/aube/pack.json').read_text(encoding='utf-8'))
    passage = json.loads((ROOT / 'examples/passage/pack_v2.json').read_text(encoding='utf-8'))
    return [(aube['id'], t) for t in aube['trainers']] + [
        (passage['id'], t) for t in ee_quest.map_ctx(passage)['trainers'].values()]


def numeric_defines(text):
    return {name: int(value, 0) for name, value in re.findall(
        r'^\s*#define\s+([A-Z][A-Z0-9_]*)\s+(0x[0-9A-Fa-f]+|[0-9]+)\s*(?://.*)?$', text, re.M)}


def table_body(text, name):
    match = re.search(r'\b' + re.escape(name) + r'\s*\[\s*\]\s*=\s*\{(.*?)\n\};', text, re.S)
    if not match:
        raise ValueError('table absente ou format non reconnu : ' + name)
    return match.group(1)


def table_indexes(text, name, macro=None):
    body = table_body(text, name)
    designated = re.findall(r'\[(TRAINER_PIC_[A-Z0-9_]+)\]\s*=\s*([^,\n]+)', body)
    indexes = [key for key, value in designated if value.strip() not in ('NULL', '0')]
    if macro:
        indexes += ['TRAINER_PIC_' + key for key, value in re.findall(
            r'\b' + macro + r'\(\s*([A-Z0-9_]+)\s*,\s*([A-Za-z_][A-Za-z_0-9]*|0)', body)
                    if value not in ('NULL', '0')]
    if len(indexes) != len(set(indexes)):
        raise ValueError('index dupliqué : ' + name)
    return set(indexes)


def check_pic_tables(constants, animations, tables, required):
    defs = numeric_defines(constants)
    groups = [table_indexes(animations, 'gTrainerFrontAnimsPtrTable'),
              table_indexes(tables, 'gTrainerFrontPicCoords'),
              table_indexes(tables, 'gTrainerFrontPicTable', 'TRAINER_SPRITE'),
              table_indexes(tables, 'gTrainerFrontPicPaletteTable', 'TRAINER_PAL')]
    for pic in required:
        if pic not in defs or not 0 <= defs[pic] <= 255:
            raise ValueError('pic absent ou hors plage u8 : ' + pic)
        for group in groups:
            if pic not in group:
                raise ValueError('entrée de pic absente : ' + pic)
        body = table_body(animations, 'gTrainerFrontAnimsPtrTable')
        ptr = re.search(r'\[' + re.escape(pic) + r'\]\s*=\s*(\w+)', body)
        anim = (re.search(r'\b' + re.escape(ptr.group(1)) + r'\s*\[\s*\]\s*=\s*\{\s*(\w+)', animations)
                if ptr else None)
        if not anim or anim.group(1) in ('NULL', '0'):
            raise ValueError('table animation de pic absente ou vide : ' + pic)
    # Deux noms distincts ne doivent pas désigner le même index utilisé.
    values = [defs[pic] for pic in set(required)]
    if len(values) != len(set(values)):
        raise ValueError('index de pic dupliqué')


def check_species(constants, animations, required):
    defs = numeric_defines(constants)
    limit = re.search(r'^\s*#define\s+NUM_SPECIES\s+(SPECIES_[A-Z0-9_]+|[0-9]+)\s*$', constants, re.M)
    if not limit:
        raise ValueError('borne NUM_SPECIES absente ou non reconnue')
    bound = defs.get(limit.group(1)) if not limit.group(1).isdigit() else int(limit.group(1))
    if bound is None:
        raise ValueError('borne NUM_SPECIES non résolue')
    body = table_body(animations, 'gMonFrontAnimsPtrTable')
    entries = dict(re.findall(r'\[(SPECIES_[A-Z0-9_]+)\]\s*=\s*([A-Za-z_][A-Za-z_0-9]*)', body))
    for species in required:
        if species not in defs or not 1 <= defs[species] < bound or species not in entries or entries[species] == 'NULL':
            raise ValueError('espèce ou animation absente : ' + species)


def check_pack_trainer(t):
    if not 1 <= len(t['party']) <= 6:
        raise ValueError('taille de party hors plage')
    if set(t) & {'items', 'partyFlags', 'partySize', 'doubleBattle'}:
        raise ValueError('champ de dresseur non pris en charge par le générateur')
    for key, prefix in (('class', 'TRAINER_CLASS_'), ('pic', 'TRAINER_PIC_')):
        if not re.fullmatch(prefix + r'[A-Z0-9_]+', t[key]):
            raise ValueError('domaine incorrect : ' + key)
    for mon in t['party']:
        if set(mon) != {'species', 'level'} or not re.fullmatch(r'SPECIES_[A-Z0-9_]+', mon['species']):
            raise ValueError('espèce ou champs de party invalides')
        level = mon['level']
        if isinstance(level, dict):
            if set(level) != {'ref_offset'} or type(level['ref_offset']) is not int or not 0 <= level['ref_offset'] <= 55:
                raise ValueError('offset relatif hors plage')
        elif type(level) is not int or not 1 <= level <= 100:
            raise ValueError('niveau fixe hors plage')


def converted_trainer(pack_id, trainer):
    party = [dict(mon, level=200 + mon['level']['ref_offset'] if isinstance(mon['level'], dict)
                  else mon['level']) for mon in trainer['party']]
    return dict(trainer, _pack=pack_id, party=party)


def check_trainer_data(pack_id, trainer, parties, trainers):
    t = converted_trainer(pack_id, trainer)
    const = 'TRAINER_EE_%s_%s' % (pack_id.upper(), t['id'].upper())
    # Seuls le corps de party et les champs C hors nom sont comparés ; la charmap
    # de l'arbre n'est pas nécessaire pour cet audit.
    charmap = {c: bytes([1]) for c in set(t['name'])}
    party, entry = ee_apply.trainer_struct(t, const, charmap)
    if party.strip() not in parties:
        raise ValueError('party générée différente : ' + const)
    entry = re.sub(r'\.trainerName = \{[^}]*\}', '.trainerName = {NAME}', entry)
    clean = re.sub(r'\.trainerName = \{[^}]*\}', '.trainerName = {NAME}', trainers)
    if entry.strip() not in clean:
        raise ValueError('entrée dresseur différente : ' + const)


def check_opponent_ids(constants, trainers, required):
    defs = numeric_defines(constants)
    count = defs['TRAINERS_COUNT']
    if not 0 < count <= defs['MAX_TRAINERS_COUNT']:
        raise ValueError('TRAINERS_COUNT invalide')
    names = re.findall(r'\[(TRAINER_[A-Z0-9_]+)\]\s*=', trainers)
    if any(name not in defs for name in names):
        raise ValueError('identifiant de dresseur non résolu')
    values = [defs[name] for name in names]
    if sorted(values) != list(range(count)):
        raise ValueError('index de dresseur manquant, dupliqué ou hors plage')
    if not set(required) <= set(names):
        raise ValueError('dresseur requis absent')


def check_pic_dispatch(source):
    match = re.search(r'void SetMultiuseSpriteTemplateToTrainerBack\([^)]*\)\s*\{(.*?)\n\}', source, re.S)
    if not match:
        raise ValueError('sélecteur de pic absent')
    body = match.group(1)
    player, sep, opponent = body.partition('\n    else\n')
    if not sep or 'sTrainerBackSpriteTemplates[trainerPicId]' not in player or \
            'gTrainerBackAnimsPtrTable[trainerPicId]' not in player or \
            'gTrainerFrontAnimsPtrTable[trainerPicId]' not in opponent:
        raise ValueError('sélection front/back incohérente')


def check_relative_level_calls(source):
    function = re.search(r'\bCreateNPCTrainerParty\([^)]*\)\s*\{(.*?)\n\}', source, re.S)
    if not function:
        raise ValueError('création de party absente')
    calls = re.findall(r'\bCreateMon\([^;]+;', function.group(1))
    if len(calls) != 4 or any('EeTrainerMonLevel(partyData[i].lvl)' not in call for call in calls):
        raise ValueError('conversion des quatre formats de party non établie')


class StaticAuditTests(unittest.TestCase):
    def test_packs_and_party_boundaries(self):
        for pack_id, t in packs():
            with self.subTest(trainer=t['name']):
                check_pack_trainer(t)
                self.assertTrue(all(1 <= m['level'] <= 255 for m in converted_trainer(pack_id, t)['party']))

    def test_detects_invalid_party_fields_and_boundaries(self):
        _, original = packs()[0]
        for mutation in ('empty', 'seven', 'item', 'moves', 'trainer_items', 'level', 'offset', 'species', 'class', 'pic'):
            t = copy.deepcopy(original)
            if mutation == 'empty': t['party'] = []
            elif mutation == 'seven': t['party'] *= 4
            elif mutation == 'item': t['party'][0]['heldItem'] = 'ITEM_POTION'
            elif mutation == 'moves': t['party'][0]['moves'] = ['MOVE_TACKLE']
            elif mutation == 'trainer_items': t['items'] = ['ITEM_POTION']
            elif mutation == 'level': t['party'][0]['level'] = 101
            elif mutation == 'offset': t['party'][0]['level'] = {'ref_offset': 56}
            elif mutation == 'species': t['party'][0]['species'] = 'TRAINER_PIC_A'
            elif mutation == 'class': t['class'] = 'TRAINER_PIC_A'
            elif mutation == 'pic': t['pic'] = 'TRAINER_CLASS_A'
            with self.subTest(mutation=mutation), self.assertRaises(ValueError):
                check_pack_trainer(t)

    def test_detects_missing_or_aliased_pic_entries(self):
        const = '#define TRAINER_PIC_A 1\n#define TRAINER_PIC_B 2\n'
        anim = 'sA[] = {\nsAnim_Frame0,\n};\ngTrainerFrontAnimsPtrTable[] = {\n[TRAINER_PIC_A] = sA,\n};'
        tables = ('gTrainerFrontPicCoords[] = {\n[TRAINER_PIC_A] = {8},\n};\n'
                  'gTrainerFrontPicTable[] = {\nTRAINER_SPRITE(A, sA, 8),\n};\n'
                  'gTrainerFrontPicPaletteTable[] = {\nTRAINER_PAL(A, pA),\n};')
        check_pic_tables(const, anim, tables, ['TRAINER_PIC_A'])
        for broken in (tables.replace('TRAINER_PAL(A, pA)', ''),
                       tables.replace('TRAINER_SPRITE(A, sA, 8)', ''),
                       tables.replace('[TRAINER_PIC_A] = {8}', '')):
            with self.assertRaises(ValueError):
                check_pic_tables(const, anim, broken, ['TRAINER_PIC_A'])
        with self.assertRaises(ValueError):
            check_pic_tables(const, anim.replace('= sA,', '= NULL,'), tables, ['TRAINER_PIC_A'])
        with self.assertRaises(ValueError):
            check_pic_tables(const, anim.replace('sAnim_Frame0,', ''), tables, ['TRAINER_PIC_A'])
        with self.assertRaises(ValueError):
            check_pic_tables(const, anim.replace('sAnim_Frame0,', 'NULL,'), tables, ['TRAINER_PIC_A'])
        with self.assertRaises(ValueError):
            check_pic_tables(const, anim, tables.replace('TRAINER_PAL(A, pA)', 'TRAINER_PAL(A, NULL)'), ['TRAINER_PIC_A'])
        with self.assertRaises(ValueError):
            check_pic_tables(const.replace('A 1', 'A 256'), anim, tables, ['TRAINER_PIC_A'])
        with self.assertRaises(ValueError):
            check_pic_tables(const, anim, tables, ['TRAINER_PIC_B'])

    def test_detects_missing_species_animation(self):
        const = '#define SPECIES_A 12\n#define NUM_SPECIES 20\n'
        anim = 'gMonFrontAnimsPtrTable[] = {\n[SPECIES_A] = sAnims_A,\n};'
        check_species(const, anim, ['SPECIES_A'])
        with self.assertRaises(ValueError):
            check_species(const, anim.replace('sAnims_A', 'NULL'), ['SPECIES_A'])
        with self.assertRaises(ValueError):
            check_species(const, anim, ['SPECIES_B'])
        with self.assertRaises(ValueError):
            check_species(const.replace('SPECIES_A 12', 'SPECIES_A 20'), anim, ['SPECIES_A'])

    def test_detects_generated_party_or_format_mismatch(self):
        pack_id, t = packs()[0]
        trainer = converted_trainer(pack_id, t)
        const = 'TRAINER_EE_%s_%s' % (pack_id.upper(), t['id'].upper())
        cm = {c: bytes([1]) for c in set(t['name'])}
        party, entry = ee_apply.trainer_struct(trainer, const, cm)
        check_trainer_data(pack_id, t, party, entry)
        for changed_party, changed_entry in ((party.replace('.lvl = 4', '.lvl = 5', 1), entry),
                                           (party, entry.replace('NO_ITEM_DEFAULT_MOVES', 'ITEM_DEFAULT_MOVES')),
                                           (party, entry.replace(t['pic'], 'TRAINER_PIC_OTHER'))):
            with self.assertRaises(ValueError):
                check_trainer_data(pack_id, t, changed_party, changed_entry)

    def test_detects_bad_trainer_index(self):
        const = '#define TRAINER_A 0\n#define TRAINER_B 1\n#define TRAINERS_COUNT 2\n#define MAX_TRAINERS_COUNT 3\n'
        data = '[TRAINER_A] = {},\n[TRAINER_B] = {},\n'
        check_opponent_ids(const, data, ['TRAINER_A'])
        for bad in (const.replace('TRAINER_B 1', 'TRAINER_B 0'),
                    const.replace('TRAINER_B 1', 'TRAINER_B 2')):
            with self.assertRaises(ValueError):
                check_opponent_ids(bad, data, ['TRAINER_A'])
        with self.assertRaises(ValueError):
            check_opponent_ids(const, data.replace('[TRAINER_B] = {},', ''), ['TRAINER_A'])

    def test_detects_inverted_pic_dispatch(self):
        source = ('void SetMultiuseSpriteTemplateToTrainerBack(u16 trainerPicId, u8 side)\n{\n'
                  '    if (side == 0)\n    {\n'
                  '        sTrainerBackSpriteTemplates[trainerPicId];\n'
                  '        gTrainerBackAnimsPtrTable[trainerPicId];\n    }\n'
                  '    else\n    {\n        gTrainerFrontAnimsPtrTable[trainerPicId];\n    }\n}')
        check_pic_dispatch(source)
        with self.assertRaises(ValueError):
            check_pic_dispatch(source.replace('gTrainerFrontAnimsPtrTable', 'gTrainerBackAnimsPtrTable'))

    def test_detects_unconverted_relative_level(self):
        call = 'CreateMon(party, EeTrainerMonLevel(partyData[i].lvl));\n'
        source = 'void CreateNPCTrainerParty(void)\n{\n' + 4 * call + '}'
        check_relative_level_calls(source)
        with self.assertRaises(ValueError):
            check_relative_level_calls(source.replace('EeTrainerMonLevel(partyData[i].lvl)', 'partyData[i].lvl', 1))


@unittest.skipUnless(os.environ.get('EE_TRAINER_AUDIT_TREES'), 'arbre C non fourni : audit des ressources NOT MEASURED')
class AppliedTreeAuditTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.roots = [Path(p) for p in os.environ['EE_TRAINER_AUDIT_TREES'].split(os.pathsep)]

    def read(self, rel):
        for root in self.roots:
            p = root / rel
            if p.is_file():
                return p.read_text(encoding='utf-8')
        self.fail('fichier C requis absent : ' + rel)

    def test_trainer_front_pics_and_palettes(self):
        check_pic_tables(self.read('include/constants/trainers.h'),
                         self.read('src/data/trainer_graphics/front_pic_anims.h'),
                         self.read('src/data/trainer_graphics/front_pic_tables.h'),
                         [t['pic'] for _, t in packs()])

    def test_party_species_front_animation_entries(self):
        check_species(self.read('include/constants/species.h'),
                      self.read('src/data/pokemon_graphics/front_pic_anims.h'),
                      [m['species'] for _, t in packs() for m in t['party']])

    def test_player_back_opponent_front_dispatch(self):
        check_pic_dispatch(self.read('src/pokemon.c'))

    def test_party_levels_go_through_conversion(self):
        check_relative_level_calls(self.read('src/battle_main.c'))

    def test_applied_trainers_and_ids(self):
        parties = self.read('src/data/trainer_parties.h')
        trainers = self.read('src/data/trainers.h')
        defs = numeric_defines(self.read('include/constants/opponents.h'))
        classes = numeric_defines(self.read('include/constants/trainers.h'))
        required = ['TRAINER_EE_%s_%s' % (pack_id.upper(), t['id'].upper()) for pack_id, t in packs()]
        check_opponent_ids(self.read('include/constants/opponents.h'), trainers, required)
        ids = []
        for pack_id, t in packs():
            const = 'TRAINER_EE_%s_%s' % (pack_id.upper(), t['id'].upper())
            with self.subTest(trainer=const):
                check_trainer_data(pack_id, t, parties, trainers)
                self.assertIn(const, defs)
                self.assertTrue(0 <= defs[const] < defs['TRAINERS_COUNT'] <= defs['MAX_TRAINERS_COUNT'])
                self.assertIn(t['class'], classes)
                self.assertTrue(0 <= classes[t['class']] <= 255)
                ids.append(defs[const])
        self.assertEqual(len(ids), len(set(ids)))
        macro = self.read('include/data.h')
        self.assertRegex(macro, r'#define NO_ITEM_DEFAULT_MOVES\(party\).*\.NoItemDefaultMoves = party.*\.partySize = ARRAY_COUNT\(party\).*\.partyFlags = 0')
