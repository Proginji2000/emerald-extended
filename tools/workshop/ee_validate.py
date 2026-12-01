#!/usr/bin/env python3
"""Validate a synthetic workshop manifest; never emits game data.

Exit codes: 0 = every implemented check passed, 1 = the manifest breaks a
rule, 2 = it could not be evaluated (unreadable file, malformed JSON, unusable
engine tree, bad arguments). 0 is not an acceptance of the content.
"""
import argparse
import json
import re
import sys
from collections import deque
from pathlib import Path

ACTS = ('I', 'II', 'III')
# Virtual registry IDs only. They must never be written to the game/save.
RANGES = {'flags': (1000000, 1099999), 'vars': (1100000, 1199999),
          'trainers': (1200000, 1299999), 'texts': (1300000, 1399999)}

# National Dex size of the engine: 3ds_port/include/3ds_randomizer.h:40,
# asserted equal to NATIONAL_DEX_COUNT in 3ds_port/src/3ds_randomizer.c:29.
SPECIES_MAX = 386
LEVEL_MAX = 100
# PARTY_SIZE and MAX_MON_MOVES are used by the port (3ds_port/src/3ds_bottom_ui.c)
# but defined upstream; 6 and 4 are the Gen III values, not read here.
PARTY_MAX = 6
MOVES_MAX = 4
# Standard text box: 27 x 4 tiles (patches/pokeemerald/0005-port-hooks.patch:10689-10690),
# x=16..232 (3ds_port/src/3ds_video.c:1269, android_port/src/android_video.c:64);
# 208 px kept, as the 208x32 message window (3ds_port/src/3ds_video.c:3300),
# android_port/src/android_video.c:3034 and tools/localize_portuguese.py:43.
BOX_WIDTH_PX = 208
# HYPOTHESIS: the 32 px window holds two lines; FONT_NORMAL's height is upstream.
BOX_LINES = 2
# Rough widths, as tools/localize_portuguese.py:47 uses them.
PLACEHOLDERS = {'PLAYER': 42, 'RIVAL': 42, 'STR_VAR_1': 72, 'STR_VAR_2': 72, 'STR_VAR_3': 72}
ENCOUNTER_METHODS = ('land', 'water', 'rock_smash', 'fishing')
WEIGHT_TOTAL = 100
SPEAKERS = ('narration',)
NPC_KINDS = ('pnj', 'panneau')
NOT_MEASURED = [
    'trainer.move_ids : borne supérieure MOVES_COUNT et légalité des capacités par espèce',
    'trainer.species : correspondance Dex national -> identifiants internes du moteur',
    'encounter.slots : correspondance des poids vers les créneaux fixes Gen III',
    'legality : évolutions, niveaux minimaux et objets tenus',
    'dialogue.lines : hauteur de ligne de FONT_NORMAL (2 lignes par boîte supposées)',
]


class Invalid(ValueError):
    def __init__(self, message, rule='schema'):
        super().__init__(message)
        self.rule = rule


class Unusable(Exception):
    """The input cannot be evaluated at all (exit code 2)."""


class Report:
    def __init__(self):
        self.errors, self.warnings, self.checked = [], [], []
        self.not_measured = list(NOT_MEASURED)

    def error(self, exc):
        self.errors.append({'rule': exc.rule, 'message': str(exc)})

    def warn(self, rule, message):
        self.warnings.append({'rule': rule, 'message': message})

    def run(self, fn, *args):
        """Run one check; record its failure and carry on with the next."""
        try:
            return fn(*args)
        except Invalid as exc:
            self.error(exc)


def pairs_unique(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise Invalid(f'clé JSON dupliquée : {key}', 'json.duplicate_key')
        obj[key] = value
    return obj

def fail(message, rule='schema'):
    raise Invalid(message, rule)

def obj(value, where):
    if not isinstance(value, dict):
        fail(f'{where} : objet attendu')
    return value

def arr(value, where, nonempty=False):
    if not isinstance(value, list) or (nonempty and not value):
        fail(f'{where} : liste {"non vide " if nonempty else ""}attendue')
    return value

def integer(value, lo, hi, where, rule='schema'):
    if type(value) is not int or not lo <= value <= hi:
        fail(f'{where} : entier attendu dans [{lo}, {hi}]', rule)
    return value

def string(value, where):
    if not isinstance(value, str) or not value.strip():
        fail(f'{where} : chaîne non vide attendue')
    return value

def unique(items, where, rule='schema'):
    if len(items) != len(set(items)):
        fail(f'{where} : identifiant dupliqué', rule)

def member(value, known, where, rule):
    # bool is an int subclass, and lists are not hashable: neither is an ID.
    if type(value) not in (int, str) or value not in known:
        fail(f'{where} : référence inconnue : {value}', rule)
    return value

def reach(start, graph):
    found = set(start)
    queue = deque(start)
    while queue:
        for target in graph[queue.popleft()]:
            if target not in found:
                found.add(target)
                queue.append(target)
    return found


def check_registry(data):
    registry = obj(data.get('registry'), 'registry')
    ids = {}
    for kind, (lo, hi) in RANGES.items():
        values = arr(registry.get(kind), f'registry.{kind}')
        for ident in values:
            integer(ident, lo, hi, f'registry.{kind}')
        unique(values, f'registry.{kind}')
        ids[kind] = set(values)
    return ids

def check_maps(data):
    maps = arr(data.get('maps'), 'maps', True)
    names, positions = [], []
    for m in maps:
        obj(m, 'map')
        names.append(string(m.get('id'), 'map.id'))
        # Virtual group+number; deliberately outside engine representation.
        group = integer(m.get('group'), 1000, 1999, 'map.group')
        num = integer(m.get('num'), 0, 999, 'map.num')
        positions.append((group, num))
    unique(names, 'map.id')
    unique(positions, 'map group/num')
    return set(names)

def check_act(act, state, nodes):
    state = obj(state, f'acts.{act}')
    start = string(state.get('start'), f'{act}.start')
    safe = arr(state.get('safe'), f'{act}.safe', True)
    goals = arr(state.get('goals'), f'{act}.goals', True)
    for field, values in [('safe', safe), ('goals', goals)]:
        for value in values:
            string(value, f'{act}.{field}')
        unique(values, f'{act}.{field}')
    if not ({start} | set(safe) | set(goals)) <= nodes:
        fail(f'{act} : carte inconnue dans start, safe ou goals', 'act.ref')
    edges = arr(state.get('connections'), f'{act}.connections')
    graph = {node: set() for node in nodes}
    reverse = {node: set() for node in nodes}
    seen = set()
    for edge in edges:
        obj(edge, f'{act}.connection')
        src = string(edge.get('from'), f'{act}.from')
        dst = string(edge.get('to'), f'{act}.to')
        if src not in nodes or dst not in nodes:
            fail(f'{act} : connexion vers carte inconnue : {src} -> {dst}', 'act.ref')
        if (src, dst) in seen:
            fail(f'{act} : connexion dupliquée : {src} -> {dst}', 'act.duplicate_edge')
        seen.add((src, dst))
        graph[src].add(dst)
        reverse[dst].add(src)
    reached = reach([start], graph)
    missing = set(goals) - reached
    if missing:
        fail(f'{act} : objectifs inaccessibles : {", ".join(sorted(missing))}', 'act.unreachable_goal')
    trapped = reached - reach(safe, reverse)
    if trapped:
        fail(f'{act} : softlock possible, aucune sortie sûre depuis : {", ".join(sorted(trapped))}', 'act.softlock')

def check_acts(data, nodes, report):
    acts = obj(data.get('acts'), 'acts')
    if set(acts) != set(ACTS):
        fail('acts : les trois actes I, II et III sont obligatoires', 'act.missing')
    for act in ACTS:
        report.run(check_act, act, acts[act], nodes)


def section(data, key):
    """An optional list of objects, each with a unique string `id`."""
    items = arr(data.get(key, []), key)
    ids = []
    for item in items:
        obj(item, key)
        ids.append(string(item.get('id'), f'{key}.id'))
    unique(ids, f'{key}.id', f'{key}.duplicate')
    return items

def flag_list(value, flags, where):
    values = arr(value if value is not None else [], where)
    for flag in values:
        member(flag, flags, where, 'quest.ref')
    return values

def check_level(value, where):
    if isinstance(value, dict):
        # min(100, R + k) for every reference R in [1, 100]: it stays in range
        # exactly when k >= 0 (R = 1 is the lowest case).
        integer(value.get('ref_offset'), 0, LEVEL_MAX - 1, f'{where}.ref_offset', 'trainer.level')
    else:
        integer(value, 1, LEVEL_MAX, where, 'trainer.level')

def check_mon(mon, where):
    obj(mon, where)
    integer(mon.get('species'), 1, SPECIES_MAX, f'{where}.species', 'trainer.species')
    check_level(mon.get('level'), f'{where}.level')
    moves = arr(mon.get('moves', []), f'{where}.moves')
    if len(moves) > MOVES_MAX:
        fail(f'{where}.moves : {len(moves)} capacités, {MOVES_MAX} au plus', 'trainer.moves')
    for move in moves:
        # Upper bound MOVES_COUNT is upstream: NOT MEASURED.
        integer(move, 1, 65535, f'{where}.moves', 'trainer.moves')
    unique(moves, f'{where}.moves : capacité', 'trainer.moves')

def check_trainer(trainer, ids, nodes, dialogue_ids):
    where = f'trainer {trainer["id"]}'
    member(trainer.get('registry_id'), ids['trainers'], f'{where}.registry_id', 'trainer.ref')
    string(trainer.get('class'), f'{where}.class')
    string(trainer.get('name_fr'), f'{where}.name_fr')
    member(trainer.get('map'), nodes, f'{where}.map', 'trainer.ref')
    member(trainer.get('victory_flag'), ids['flags'], f'{where}.victory_flag', 'trainer.ref')
    for key in ('intro', 'defeat'):
        if key in trainer:
            member(trainer[key], dialogue_ids, f'{where}.{key}', 'dialogue.ref')
    party = arr(trainer.get('party'), f'{where}.party', True)
    if len(party) > PARTY_MAX:
        fail(f'{where}.party : {len(party)} Pokémon, {PARTY_MAX} au plus', 'trainer.party_size')
    for i, mon in enumerate(party):
        check_mon(mon, f'{where}.party[{i}]')

def check_trainers(trainers, ids, nodes, dialogue_ids, report):
    for trainer in trainers:
        report.run(check_trainer, trainer, ids, nodes, dialogue_ids)
    for field, rule in (('registry_id', 'trainer.duplicate'), ('victory_flag', 'trainer.duplicate')):
        values = [t.get(field) for t in trainers if type(t.get(field)) is int]
        report.run(unique, values, f'trainers.{field}', rule)


def check_encounter(enc, nodes):
    where = f'encounter {enc["id"]}'
    member(enc.get('map'), nodes, f'{where}.map', 'encounter.ref')
    if enc.get('method') not in ENCOUNTER_METHODS:
        fail(f'{where}.method : une valeur parmi {", ".join(ENCOUNTER_METHODS)} attendue', 'encounter.method')
    slots = arr(enc.get('slots'), f'{where}.slots', True)
    total = 0
    for i, slot in enumerate(slots):
        at = f'{where}.slots[{i}]'
        obj(slot, at)
        integer(slot.get('species'), 1, SPECIES_MAX, f'{at}.species', 'encounter.species')
        low = integer(slot.get('min_level'), 1, LEVEL_MAX, f'{at}.min_level', 'encounter.levels')
        integer(slot.get('max_level'), low, LEVEL_MAX, f'{at}.max_level', 'encounter.levels')
        total += integer(slot.get('weight'), 1, WEIGHT_TOTAL, f'{at}.weight', 'encounter.weights')
    if total != WEIGHT_TOTAL:
        fail(f'{where} : somme des poids {total}, {WEIGHT_TOTAL} attendus', 'encounter.weights')

def check_encounters(encounters, nodes, report):
    for enc in encounters:
        report.run(check_encounter, enc, nodes)
    keys = [(e.get('map'), e.get('method')) for e in encounters
            if isinstance(e.get('map'), str) and isinstance(e.get('method'), str)]
    report.run(unique, keys, 'encounters carte/méthode', 'encounter.duplicate')


TOKEN = re.compile(r'\{([^{}]*)\}')

def load_glyphs(tree):
    """Charmap and FONT_NORMAL widths of a prepared engine tree, read-only."""
    try:
        charmap = (tree / 'charmap.txt').read_text(encoding='utf-8')
        fonts = (tree / 'src' / 'fonts.c').read_text(encoding='utf-8')
    except (OSError, UnicodeError) as exc:
        raise Unusable(f'arbre moteur illisible : {exc}') from exc
    codes = {}
    for line in charmap.splitlines():
        m = re.match(r"^'(.+)'\s*=\s*([0-9A-Fa-f]{2})\b", line.split('@')[0].strip())
        if m:
            char = m.group(1)
            codes.setdefault(char[1:] if char.startswith('\\') else char, int(m.group(2), 16))
    m = re.search(r'gFontNormalLatinGlyphWidths\[\w*\] = \{(.*?)\};', fonts, re.S)
    if not codes or not m:
        raise Unusable('arbre moteur : charmap ou gFontNormalLatinGlyphWidths introuvable')
    widths = [int(x) for x in re.findall(r'\d+', m.group(1))]
    if any(code >= len(widths) for code in codes.values()):
        raise Unusable('arbre moteur : table de largeurs plus courte que la charmap')
    return codes, widths

def line_width(line, where, glyphs):
    codes, widths = glyphs
    total, rest = 0, TOKEN.sub('', line)
    for name in TOKEN.findall(line):
        total += PLACEHOLDERS[name]
    for char in rest:
        if char not in codes:
            fail(f'{where} : caractère absent de la charmap : {char!r}', 'dialogue.charset')
        total += widths[codes[char]]
    return total

def check_dialogue(dialogue, ids, speakers, glyphs):
    where = f'dialogue {dialogue["id"]}'
    member(dialogue.get('text_id'), ids['texts'], f'{where}.text_id', 'dialogue.ref')
    member(dialogue.get('speaker'), speakers, f'{where}.speaker', 'dialogue.ref')
    boxes = arr(dialogue.get('boxes'), f'{where}.boxes', True)
    for b, box in enumerate(boxes):
        lines = arr(box, f'{where}.boxes[{b}]', True)
        if len(lines) > BOX_LINES:
            fail(f'{where}.boxes[{b}] : {len(lines)} lignes, {BOX_LINES} au plus', 'dialogue.lines_per_box')
        for n, line in enumerate(lines):
            at = f'{where}.boxes[{b}][{n}]'
            string(line, at)
            if any(c in line for c in '\\\n\r\t$'):
                fail(f'{at} : contrôle brut interdit ; découper en boîtes et lignes', 'dialogue.control')
            if TOKEN.sub('', line).count('{') or TOKEN.sub('', line).count('}'):
                fail(f'{at} : accolade isolée', 'dialogue.placeholder')
            for name in TOKEN.findall(line):
                if name not in PLACEHOLDERS:
                    fail(f'{at} : variable inconnue {{{name}}}', 'dialogue.placeholder')
            if glyphs:
                width = line_width(line, at, glyphs)
                if width > BOX_WIDTH_PX:
                    fail(f'{at} : {width} px, {BOX_WIDTH_PX} au plus', 'dialogue.width')

def check_dialogues(dialogues, ids, speakers, glyphs, report):
    for dialogue in dialogues:
        report.run(check_dialogue, dialogue, ids, speakers, glyphs)
    text_ids = [d.get('text_id') for d in dialogues if type(d.get('text_id')) is int]
    report.run(unique, text_ids, 'dialogues.text_id', 'dialogue.duplicate')

def check_npc(npc, nodes, dialogue_ids):
    where = f'npc {npc["id"]}'
    member(npc.get('map'), nodes, f'{where}.map', 'npc.ref')
    string(npc.get('name_fr'), f'{where}.name_fr')
    if npc.get('kind', 'pnj') not in NPC_KINDS:
        fail(f'{where}.kind : {" ou ".join(NPC_KINDS)} attendu')
    for ref in arr(npc.get('dialogues', []), f'{where}.dialogues'):
        member(ref, dialogue_ids, f'{where}.dialogues', 'dialogue.ref')


def check_quests(quests, trainers, ids, report):
    """Flag dependency graph over quest steps and trainer victories."""
    flags = ids['flags']
    actions, rewards = [], {}

    def step_action(step, base, where):
        obj(step, f'{where}.step')
        at = f'{where}.{string(step.get("id"), f"{where}.step.id")}'
        requires = base + flag_list(step.get('requires'), flags, f'{at}.requires')
        sets = flag_list(step.get('sets'), flags, f'{at}.sets')
        actions.append((at, set(requires), sets))
        if 'reward' in step:
            # Reported here, not raised: the step's flags still count below.
            reward = report.run(string, step['reward'], f'{at}.reward')
            if reward and not sets:
                report.error(Invalid(f'{at} : récompense {reward} sans flag de garde posé', 'quest.reward_guard'))
            if reward in rewards:
                report.error(Invalid(f'{at} : récompense {reward} déjà remise par {rewards[reward]}',
                                     'quest.reward_duplicate'))
            elif reward:
                rewards[reward] = at
        return step['id'], sets

    def quest_actions(quest):
        where = f'quest {quest["id"]}'
        string(quest.get('title_fr'), f'{where}.title_fr')
        base = flag_list(quest.get('requires'), flags, f'{where}.requires')
        done = member(quest.get('completion_flag'), flags, f'{where}.completion_flag', 'quest.ref')
        results = [report.run(step_action, step, base, where)
                   for step in arr(quest.get('steps'), f'{where}.steps', True)]
        results = [r for r in results if r]
        unique([r[0] for r in results], f'{where}.steps.id', 'quest.duplicate')
        if not any(done in r[1] for r in results):
            fail(f'{where} : completion_flag {done} jamais posé par ses étapes', 'quest.completion')

    def trainer_action(trainer):
        if type(trainer.get('victory_flag')) is int and trainer['victory_flag'] in flags:
            where = f'trainer {trainer["id"]}'
            requires = flag_list(trainer.get('requires'), flags, f'{where}.requires')
            actions.append((where, set(requires), [trainer['victory_flag']]))

    for quest in quests:
        report.run(quest_actions, quest)
    for trainer in trainers:
        report.run(trainer_action, trainer)

    setters = {}
    for at, _, sets in actions:
        for flag in sets:
            setters.setdefault(flag, []).append(at)
    for flag, where in sorted(setters.items()):
        if len(where) > 1:
            report.error(Invalid(f'flag {flag} posé {len(where)} fois : {", ".join(where)}', 'quest.flag_set_twice'))
    for at, requires, _ in actions:
        for flag in sorted(requires - set(setters)):
            report.error(Invalid(f'{at} requiert le flag {flag}, jamais posé', 'quest.unset_flag'))
    # Fixpoint: a step fires once every flag it requires is set.
    state, pending = set(), list(actions)
    progress = True
    while progress:
        progress = False
        for action in list(pending):
            if action[1] <= state:
                state.update(action[2])
                pending.remove(action)
                progress = True
    for at, requires, _ in pending:
        if requires <= set(setters):
            report.error(Invalid(f'{at} inatteignable : dépendance circulaire ou bloquée', 'quest.unreachable_step'))
    return set(setters)


def check(data, glyphs=None):
    report = Report()
    try:
        obj(data, 'racine')
        if data.get('schema') != 1 or type(data.get('schema')) is not int:
            fail('schema : version 1 attendue')
        ids = check_registry(data)
        nodes = check_maps(data)
    except Invalid as exc:
        # Every later reference depends on the registry and the maps.
        report.error(exc)
        return report
    report.checked += ['registry', 'maps']
    report.run(check_acts, data, nodes, report)
    report.checked.append('acts')

    sections = {}
    for key in ('npcs', 'trainers', 'encounters', 'dialogues', 'quests'):
        sections[key] = report.run(section, data, key) or []
    npcs, trainers = sections['npcs'], sections['trainers']
    dialogue_ids = {d['id'] for d in sections['dialogues']}
    speakers = set(SPEAKERS) | {n['id'] for n in npcs} | {t['id'] for t in trainers}
    for npc in npcs:
        report.run(check_npc, npc, nodes, dialogue_ids)
    check_trainers(trainers, ids, nodes, dialogue_ids, report)
    check_encounters(sections['encounters'], nodes, report)
    check_dialogues(sections['dialogues'], ids, speakers, glyphs, report)
    set_flags = check_quests(sections['quests'], trainers, ids, report)
    report.checked += ['npcs', 'trainers', 'encounters', 'dialogues', 'quests']
    if glyphs:
        report.checked.append('dialogue.width_px')
    else:
        report.not_measured.append('dialogue.width_px : aucun arbre moteur fourni (--engine-tree)')

    refs = [n.get('dialogues') for n in npcs if isinstance(n.get('dialogues'), list)]
    refs.append([t.get(k) for t in trainers for k in ('intro', 'defeat')])
    used = {ref for group in refs for ref in group if isinstance(ref, str)}
    for ident in sorted(dialogue_ids - used):
        report.warn('dialogue.unused', f'dialogue {ident} référencé par aucun PNJ ni dresseur')
    for flag in sorted(ids['flags'] - set_flags):
        report.warn('registry.unused_flag', f'flag {flag} réservé mais jamais posé')
    return report

def validate(data, glyphs=None):
    report = check(data, glyphs)
    if report.errors:
        raise Invalid('; '.join(e['message'] for e in report.errors), report.errors[0]['rule'])
    return 'PASS : manifeste valide ; contrôles statiques implémentés réussis'


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('manifest', type=Path)
    parser.add_argument('--json', action='store_true', help='rapport JSON sur la sortie standard')
    parser.add_argument('--engine-tree', type=Path,
                        help='arbre moteur préparé (charmap.txt, src/fonts.c), lu seulement, pour mesurer les largeurs')
    args = parser.parse_args(argv)
    report, problem = None, None
    try:
        glyphs = load_glyphs(args.engine_tree) if args.engine_tree else None
        with args.manifest.open(encoding='utf-8') as f:
            data = json.load(f, object_pairs_hook=pairs_unique)
        report = check(data, glyphs)
    except Invalid as exc:
        report = Report()
        report.error(exc)
    except (Unusable, OSError, UnicodeError, json.JSONDecodeError) as exc:
        problem = str(exc)
    if problem is not None:
        status, code = 'ERROR', 2
    else:
        status, code = ('FAIL', 1) if report.errors else ('PASS', 0)
    if args.json:
        out = {'tool': 'ee_validate', 'schema': 1, 'manifest': str(args.manifest),
               'status': status, 'exit_code': code, 'engine_tree': args.engine_tree is not None}
        if report:
            out.update(errors=report.errors, warnings=report.warnings,
                       checked=report.checked, not_measured=report.not_measured)
        else:
            out.update(errors=[{'rule': 'input', 'message': problem}], warnings=[], checked=[], not_measured=[])
        print(json.dumps(out, ensure_ascii=False, indent=2))
    elif code == 2:
        print(f'ERROR : {problem}', file=sys.stderr)
    elif code == 1:
        for e in report.errors:
            print(f'FAIL [{e["rule"]}] : {e["message"]}', file=sys.stderr)
    else:
        print(f'PASS : manifeste valide ; {len(report.warnings)} avertissement(s) ; '
              f'{len(report.not_measured)} point(s) NOT MEASURED')
        for w in report.warnings:
            print(f'WARN [{w["rule"]}] : {w["message"]}')
    return code

if __name__ == '__main__':
    sys.exit(main())
