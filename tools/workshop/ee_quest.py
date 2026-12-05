#!/usr/bin/env python3
"""ee-pack/2: a quest chapter (several maps, state, scripts, puzzle, journal).

The schema extends ee-pack/1 (see docs/workshop/WORKFLOW_CONTENT.md):
  state      named flags/vars -> logical keys of tools/workshop/data/native_ids.json
  masks      named groups of flags (bit i = i-th flag)
  maps[]     ee-pack/1 maps + coord_events, tile_rules, access, object scripts, visible_if
             coord_events[].if is checked before any script lock or action
  scripts    named reusable action lists (called with {"call": name})
  adapters[] additive changes to vanilla maps (objects, signs, coord events, on_transition)
  puzzle     a switch puzzle checked exhaustively on the compiled actions
  journal    an in-game quest log (script showing the entry of the current step)
  difficulty relative trainer levels min(100, R + k) (patch 0091)
  dialogues  pages, or {"variants": [{"if": cond, "pages": ...}], "default": pages}

Actions are bounded (no loop, depth <= MAX_DEPTH, call graph acyclic), so every
script terminates; the same action tree is compiled to Emerald script macros
and interpreted here for the static checks. Python 3 stdlib only.
"""
import itertools
import json
import re
import sys
from collections import deque
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import ee_ids  # noqa: E402
import ee_pack  # noqa: E402
import ee_tree  # noqa: E402

SCHEMA = 'ee-pack/2'
NATIVE_TABLE = HERE / 'data' / 'native_ids.json'
MAX_DEPTH = 6
MAX_ACTIONS = 200
STATE_KEY_RE = re.compile(r'^(flag|var):0x([0-9A-F]{4})$')
VANILLA_FLAG_RE = re.compile(r'^FLAG_[A-Z0-9_]+$')
VANILLA_VAR_RE = re.compile(r'^VAR_[A-Z0-9_]+$')
OPS = {'eq': 'ne', 'ne': 'eq', 'lt': 'ge', 'ge': 'lt', 'gt': 'le', 'le': 'gt'}
PY_OPS = {'eq': lambda a, b: a == b, 'ne': lambda a, b: a != b, 'lt': lambda a, b: a < b,
          'ge': lambda a, b: a >= b, 'gt': lambda a, b: a > b, 'le': lambda a, b: a <= b}
ACTIONS = ('msg', 'ask', 'set', 'clear', 'toggle', 'setvar', 'addvar', 'if', 'call', 'setmetatile', 'refresh_tiles',
           'redraw', 'sound', 'reward', 'battle', 'warp', 'buffer_number', 'buffer_text', 'difficulty_preview',
           'difficulty_freeze', 'hide', 'show', 'move_object', 'stop', 'step')
SPECIALS = ('DrawWholeMapView', 'EeComputeDifficultyRef')
RELATIVE_LEVEL_BASE = 200      # patches/pokeemerald/0091-ee-relative-trainer-levels.patch
DIFFICULTY_KEY = 'var:0x0004'  # ID_ALLOCATION.md difficulty_ref
DIFFICULTY_ALIAS = 'VAR_EE_DIFFICULTY_REF'
DIFFICULTY_PATCH = '0091-ee-relative-trainer-levels.patch'
# Vanilla flags/vars a pack may READ (never write); others are refused to keep the
# vanilla progression untouched. FLAG_SYS_GAME_CLEAR is set by special GameClear
# (data/scripts/hall_of_fame.inc), VAR_LITTLEROOT_HOUSES_STATE_MAY reaches 4 after
# the post-League S.S. Ticket / Lati TV scene (data/scripts/players_house.inc:478).
VANILLA_READABLE = {*(f'FLAG_BADGE{i:02d}_GET' for i in range(1, 9)), 'FLAG_SYS_GAME_CLEAR', 'FLAG_IS_CHAMPION', 'FLAG_RECEIVED_SS_TICKET', 'FLAG_SYS_TV_LATIAS_LATIOS',
                    'VAR_LITTLEROOT_HOUSES_STATE_MAY', 'VAR_LITTLEROOT_HOUSES_STATE_BRENDAN', 'VAR_RESULT',
                    # read by the lab hook so the post-game Johto-starter scenes of Birch keep priority
                    # (data/maps/LittlerootTown_ProfessorBirchsLab/scripts.inc, EventScript_Birch)
                    'VAR_DEX_UPGRADE_JOHTO_STARTER_STATE'}
# include/fieldmap.h MAP_OFFSET : a connection copies this many columns/rows of the neighbour
MAP_OFFSET = 7


class QuestError(ValueError):
    pass


def camel(s):
    return ''.join(p[:1].upper() + p[1:] for p in re.split(r'[_\W]+', s) if p)


def load_native_table(path=None):
    return ee_ids.load_table(path or NATIVE_TABLE)


# ---------------------------------------------------------------------------
# names


class Names:
    """Symbol names of a pack (aliases, labels)."""

    def __init__(self, pack):
        self.pack = pack
        self.pid = pack['id']
        self.up = pack['id'].upper()
        self.cc = camel(pack['id'])
        st = pack.get('state', {})
        self.flags = dict(st.get('flags', {}))
        self.vars = dict(st.get('vars', {}))
        self.masks = dict(pack.get('masks', {}))

    def flag(self, key):
        if key in self.flags:
            return 'FLAG_EE_%s_%s' % (self.up, key.upper())
        return key  # vanilla, read only (checked by the validator)

    def var(self, key):
        if key in self.vars:
            if self.vars[key] == DIFFICULTY_KEY:
                return DIFFICULTY_ALIAS
            return 'VAR_EE_%s_%s' % (self.up, key.upper())
        return key

    def text(self, key, variant=None):
        return 'EeQ_%s_Text_%s%s' % (self.cc, camel(key), '' if variant is None else '_V%s' % variant)

    def script(self, name):
        return 'EeQ_%s_S_%s' % (self.cc, camel(name))

    def localid(self, obj_id):
        return 'LOCALID_EE_%s_%s' % (self.up, obj_id.upper())

    def obj_label(self, where, obj_id):
        return 'EeQ_%s_%s_%s' % (self.cc, camel(where), camel(obj_id))

    def trainer_const(self, tid):
        return 'TRAINER_EE_%s_%s' % (self.up, tid.upper())


# ---------------------------------------------------------------------------
# conditions


def cond_refs(cond, out=None):
    """(flags, vars) mentioned by a condition."""
    out = out if out is not None else (set(), set())
    if not isinstance(cond, dict) or len(cond) != 1:
        raise QuestError('condition : un objet à une clé attendu : %r' % (cond,))
    (k, v), = cond.items()
    if k in ('flag', 'not_flag'):
        out[0].add(v)
    elif k == 'var':
        out[1].add(v['name'])
    elif k == 'mask':
        out[0].add(('mask', v['name']))
    elif k in ('all', 'any'):
        for c in v:
            cond_refs(c, out)
    elif k == 'not':
        cond_refs(v, out)
    else:
        raise QuestError('condition inconnue : %s' % k)
    return out


def mask_bits(names, mask, value):
    bits = names.masks[mask]
    if isinstance(value, str):
        if not re.fullmatch(r'[01]+', value) or len(value) != len(bits):
            raise QuestError('mask %s : valeur %r, %d bits (bit 0 = premier flag, écrit à droite)' % (mask, value, len(bits)))
        value = int(value, 2)
    return [(bits[i], bool(value >> i & 1)) for i in range(len(bits))]


def eval_cond(cond, st, names):
    (k, v), = cond.items()
    if k == 'flag':
        return st.flag(v)
    if k == 'not_flag':
        return not st.flag(v)
    if k == 'var':
        return PY_OPS[v.get('op', 'eq')](st.var(v['name']), v['value'])
    if k == 'mask':
        return all(st.flag(f) == b for f, b in mask_bits(names, v['name'], v['value']))
    if k == 'all':
        return all(eval_cond(c, st, names) for c in v)
    if k == 'any':
        return any(eval_cond(c, st, names) for c in v)
    if k == 'not':
        return not eval_cond(v, st, names)
    raise QuestError('condition inconnue : %s' % k)


# ---------------------------------------------------------------------------
# compiler


class Emitter:
    def __init__(self, names, base):
        self.n = names
        self.base = base
        self.lines = []
        self.count = 0

    def label(self):
        self.count += 1
        return '%s_L%d' % (self.base, self.count)

    def put(self, s):
        self.lines.append('\t' + s)

    def mark(self, label):
        self.lines.append('%s:' % label)

    def cond(self, cond, t, f):
        """Jump to t if cond holds, else to f (always ends with a jump)."""
        (k, v), = cond.items()
        n = self.n
        if k in ('flag', 'not_flag'):
            self.put('goto_if_%s %s, %s' % ('set' if k == 'flag' else 'unset', n.flag(v), t))
            self.put('goto %s' % f)
        elif k == 'var':
            self.put('goto_if_%s %s, %d, %s' % (v.get('op', 'eq'), n.var(v['name']), v['value'], t))
            self.put('goto %s' % f)
        elif k == 'mask':
            self.cond({'all': [{'flag': fl} if b else {'not_flag': fl} for fl, b in mask_bits(n, v['name'], v['value'])]}, t, f)
        elif k == 'not':
            self.cond(v, f, t)
        elif k == 'all':
            for c in v[:-1]:
                nxt = self.label()
                self.cond(c, nxt, f)
                self.mark(nxt)
            self.cond(v[-1], t, f)
        elif k == 'any':
            for c in v[:-1]:
                nxt = self.label()
                self.cond(c, t, nxt)
                self.mark(nxt)
            self.cond(v[-1], t, f)

    def msg(self, key, kind):
        dlg = self.n.pack['dialogues'][key]
        if isinstance(dlg, list):
            self.put('msgbox %s, %s' % (self.n.text(key), kind))
            return
        done = self.label()
        labels = [self.label() for _ in dlg['variants']]
        for (var, lab) in zip(dlg['variants'], labels):
            nxt = self.label()
            self.cond(var['if'], lab, nxt)
            self.mark(nxt)
        self.put('msgbox %s, %s' % (self.n.text(key, 'D'), kind))
        self.put('goto %s' % done)
        for i, lab in enumerate(labels):
            self.mark(lab)
            self.put('msgbox %s, %s' % (self.n.text(key, i), kind))
            self.put('goto %s' % done)
        self.mark(done)

    def actions(self, acts, ctx):
        for a in acts:
            self.action(a, ctx)

    def action(self, a, ctx):
        (k, v), = a.items()
        n = self.n
        if k == 'msg':
            self.msg(v, 'MSGBOX_DEFAULT')
        elif k == 'ask':
            yes, no = self.label(), self.label()
            done = self.label()
            self.msg(v['dialogue'], 'MSGBOX_YESNO')
            self.put('goto_if_eq VAR_RESULT, YES, %s' % yes)
            self.put('goto %s' % no)
            self.mark(yes)
            self.actions(v.get('yes', []), ctx)
            self.put('goto %s' % done)
            self.mark(no)
            self.actions(v.get('no', []), ctx)
            self.mark(done)
        elif k == 'set':
            self.put('setflag %s' % n.flag(v))
        elif k == 'clear':
            self.put('clearflag %s' % n.flag(v))
        elif k == 'toggle':
            on, done = self.label(), self.label()
            self.put('goto_if_set %s, %s' % (n.flag(v), on))
            self.put('setflag %s' % n.flag(v))
            self.put('goto %s' % done)
            self.mark(on)
            self.put('clearflag %s' % n.flag(v))
            self.mark(done)
        elif k == 'setvar':
            self.put('setvar %s, %d' % (n.var(v[0]), v[1]))
        elif k == 'step':
            self.put('setvar %s, %d' % (n.var(n.pack['journal']['step_var']), v))
        elif k == 'addvar':
            self.put('addvar %s, %d' % (n.var(v[0]), v[1]))
        elif k == 'if':
            t, f, done = self.label(), self.label(), self.label()
            self.cond(v['cond'], t, f)
            self.mark(t)
            self.actions(v.get('then', []), ctx)
            self.put('goto %s' % done)
            self.mark(f)
            self.actions(v.get('else', []), ctx)
            self.mark(done)
        elif k == 'call':
            self.put('call %s' % n.script(v))
        elif k == 'setmetatile':
            m = ctx['map']
            e = m['legend'][v['tile']]
            self.put('setmetatile %d, %d, %d, %s' % (v['x'], v['y'], e['metatile'], 'TRUE' if e['collision'] else 'FALSE'))
        elif k == 'refresh_tiles':
            self.put('call %s_EventScript_EeTiles' % ctx['map']['name'])
            self.put('special DrawWholeMapView')
        elif k == 'redraw':
            self.put('special DrawWholeMapView')
        elif k == 'sound':
            self.put('playse %s' % v)
            self.put('waitse')
        elif k == 'reward':
            already, done = self.label(), self.label()
            self.put('goto_if_set %s, %s' % (n.flag(v['guard']), already))
            if v.get('item'):
                self.put('giveitem %s, %d' % (v['item'], v.get('count', 1)))
                self.put('goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull')
            if v.get('money'):
                self.put('addmoney %d' % v['money'])
                self.put('playse SE_SHOP')
                self.put('waitse')
            self.put('setflag %s' % n.flag(v['guard']))
            self.actions(v.get('then', []), ctx)
            self.put('goto %s' % done)
            self.mark(already)
            self.actions(v.get('already', []), ctx)
            self.mark(done)
        elif k == 'battle':
            after = self.label()
            t = ctx['trainers'][v['trainer']]
            self.put('trainerbattle_single %s, %s, %s, %s' % (n.trainer_const(v['trainer']), n.text(t['intro']),
                                                              n.text(t['defeat']), after))
            self.mark(after)
            self.actions(v.get('after', []), ctx)
        elif k == 'warp':
            self.put('warp %s, %d, %d' % (ctx['map_ids'].get(v['map'], v['map']), v['x'], v['y']))
            self.put('waitstate')
        elif k == 'buffer_number':
            self.put('buffernumberstring STR_VAR_%d, %s' % (v['slot'], n.var(v['var'])))
        elif k == 'buffer_text':
            self.put('bufferstring STR_VAR_%d, %s' % (v['slot'], n.text(v['dialogue'])))
        elif k == 'difficulty_preview':
            self.put('special EeComputeDifficultyRef')
            self.put('buffernumberstring STR_VAR_%d, VAR_RESULT' % v['slot'])
        elif k == 'difficulty_freeze':
            done, fail = self.label(), self.label()
            self.put('goto_if_ne %s, 0, %s' % (DIFFICULTY_ALIAS, done))
            self.put('special EeComputeDifficultyRef')
            self.put('goto_if_eq VAR_RESULT, 0, %s' % fail)
            self.put('copyvar %s, VAR_RESULT' % DIFFICULTY_ALIAS)
            self.put('goto %s' % done)
            self.mark(fail)
            self.actions(v.get('fail', []), ctx)
            self.put('goto %s' % ctx['end'])
            self.mark(done)
        elif k == 'hide':
            obj = ctx['objects'][v]
            self.put('setflag %s' % n.flag(obj['hide_flag']))
            self.put('removeobject %s' % n.localid(v))
        elif k == 'show':
            obj = ctx['objects'][v]
            self.put('clearflag %s' % n.flag(obj['hide_flag']))
            self.put('addobject %s' % n.localid(v))
        elif k == 'move_object':
            self.put('setobjectxy %s, %d, %d' % (n.localid(v['object']), v['x'], v['y']))
            self.put('setobjectxyperm %s, %d, %d' % (n.localid(v['object']), v['x'], v['y']))
        elif k == 'stop':
            if v == 'vanilla':
                if not ctx.get('vanilla'):
                    raise QuestError("stop: 'vanilla' n'existe que dans un crochet d'objet vanilla")
                self.put('goto %s' % ctx['vanilla'])
            else:
                self.put('goto %s' % ctx['end'])
        else:
            raise QuestError('action inconnue : %s' % k)


def compile_script(names, label, acts, ctx, kind, guard=None):
    """kind: npc (lock/faceplayer), sign/coord (lockall), sub/hook (return).

    An optional coord guard exits without taking or releasing a lock when false.
    """
    em = Emitter(names, label)
    end = label + '_End'
    ctx = dict(ctx, end=end)
    out = ['%s::' % label]
    if guard is not None:
        active = em.label()
        em.cond(guard, active, label + '_Inactive')
        em.mark(active)
    if kind == 'npc':
        em.put('lock')
        em.put('faceplayer')
    elif kind in ('sign', 'coord'):
        em.put('lockall')
    em.actions(acts, ctx)
    em.put('goto %s' % end)
    em.mark(end)
    if kind == 'npc':
        em.put('release')
        em.put('end')
    elif kind in ('sign', 'coord'):
        em.put('releaseall')
        em.put('end')
    elif kind == 'coord_free':
        em.put('end')
    else:
        em.put('return')
    if guard is not None:
        em.mark(label + '_Inactive')
        em.put('end')
    return '\n'.join(out + em.lines) + '\n'


# ---------------------------------------------------------------------------
# interpreter (static checks)


class State:
    def __init__(self, flags=None, vars_=None, world=None):
        self.flags = dict(flags or {})
        self.vars = dict(vars_ or {})
        self.world = dict(world or {})
        self.events = []

    def flag(self, k):
        return self.flags.get(k, self.world.get(k, False))

    def var(self, k):
        return self.vars.get(k, self.world.get(k, 0))

    def copy(self):
        s = State(self.flags, self.vars, self.world)
        s.events = list(self.events)
        return s

    def key(self, flags, vars_=()):
        return tuple(self.flag(f) for f in flags) + tuple(self.var(v) for v in vars_)


class Stop(Exception):
    pass


def run(acts, st, pack, names, choices=None, depth=0):
    """Interpret actions; returns the list of possible end states (ask branches both ways)."""
    states = [st]
    for a in acts:
        nxt = []
        for s in states:
            nxt += _run1(a, s, pack, names, depth)
        states = nxt
    return states


def _run1(a, s, pack, names, depth):
    (k, v), = a.items()
    s = s.copy()
    if s.events and s.events[-1] == 'stop':
        return [s]
    if k in ('msg', 'sound', 'redraw', 'buffer_number', 'buffer_text', 'difficulty_preview', 'warp', 'move_object'):
        s.events.append((k, v if not isinstance(v, dict) else json.dumps(v, sort_keys=True)))
        return [s]
    if k == 'set':
        s.flags[v] = True
    elif k == 'clear':
        s.flags[v] = False
    elif k == 'toggle':
        s.flags[v] = not s.flag(v)
    elif k == 'setvar':
        s.vars[v[0]] = v[1]
    elif k == 'step':
        s.vars[pack['journal']['step_var']] = v
    elif k == 'addvar':
        s.vars[v[0]] = (s.var(v[0]) + v[1]) & 0xFFFF
    elif k == 'if':
        branch = v.get('then', []) if eval_cond(v['cond'], s, names) else v.get('else', [])
        return run(branch, s, pack, names, depth=depth + 1)
    elif k == 'ask':
        return run(v.get('yes', []), s, pack, names, depth=depth + 1) + run(v.get('no', []), s, pack, names, depth=depth + 1)
    elif k == 'call':
        out = run(pack['scripts'][v], s, pack, names, depth=depth + 1)
        for o in out:
            o.events = [e for e in o.events if e != 'stop']
        return out
    elif k in ('setmetatile',):
        s.events.append(('tile', v['x'], v['y'], v['tile']))
    elif k == 'refresh_tiles':
        s.events.append(('refresh',))
    elif k == 'reward':
        if s.flag(v['guard']):
            return run(v.get('already', []), s, pack, names, depth=depth + 1)
        s.flags[v['guard']] = True
        s.events.append(('reward', v['id']))
        return run(v.get('then', []), s, pack, names, depth=depth + 1)
    elif k == 'battle':
        s.events.append(('battle', v['trainer']))
        return run(v.get('after', []), s, pack, names, depth=depth + 1)
    elif k == 'difficulty_freeze':
        if not s.var('difficulty_ref') and 'difficulty_ref' in names.vars:
            s.vars['difficulty_ref'] = s.world.get('R', 60)
    elif k == 'hide':
        s.events.append(('hide', v))
    elif k == 'show':
        s.events.append(('show', v))
    elif k == 'stop':
        s.events.append('stop')
    return [s]


# ---------------------------------------------------------------------------
# validation


def map_ctx(pack):
    ids = {m['name']: m['id'] for m in pack['maps']}
    trainers = {}
    for m in pack['maps']:
        for t in m.get('trainers', []):
            trainers[t['id']] = t
    for t in pack.get('battle_trainers', []):
        trainers[t['id']] = t
    objects = {}
    for m in pack['maps']:
        for o in m.get('npcs', []):
            objects[o['id']] = o
    for ad in pack.get('adapters', []):
        for o in ad.get('npcs', []):
            objects[o['id']] = o
    return {'map_ids': ids, 'trainers': trainers, 'objects': objects}


def iter_scripts(pack):
    """(where, map_or_None, kind, actions) of every action list of the pack."""
    for m in pack['maps']:
        for o in m.get('npcs', []):
            if 'script' in o:
                yield 'npc %s' % o['id'], m, 'npc', o['script']
        for o in m.get('signs', []):
            if 'script' in o:
                yield 'sign %s' % o['id'], m, 'sign', o['script']
        for c in m.get('coord_events', []):
            yield 'coord %s' % c['id'], m, 'coord', c['script']
    for ad in pack.get('adapters', []):
        for o in ad.get('npcs', []):
            if 'script' in o:
                yield 'adapter npc %s' % o['id'], None, 'npc', o['script']
        for o in ad.get('signs', []):
            if 'script' in o:
                yield 'adapter sign %s' % o['id'], None, 'sign', o['script']
        for c in ad.get('coord_events', []):
            yield 'adapter coord %s' % c['id'], None, 'coord', c['script']
        for hk in ad.get('object_hooks', []):
            yield 'adapter hook %s' % hk['id'], None, 'npc', hk['script']
    for name, acts in pack.get('scripts', {}).items():
        yield 'script %s' % name, None, 'sub', acts


def resolve_state(pack, table, rep):
    """Pack keys -> {'flags': {name: native}, 'vars': {...}}; reports unbound or colliding keys."""
    out = {'flags': {}, 'vars': {}}
    st = pack.get('state', {})
    for kind, prefix in (('flags', 'flag'), ('vars', 'var')):
        seen = {}
        for name, key in st.get(kind, {}).items():
            if not ee_pack.ID_RE.match(name):
                rep.err('state.%s.%s : nom a-z0-9_ attendu' % (kind, name))
                continue
            m = STATE_KEY_RE.match(str(key))
            if not m or m.group(1) != prefix:
                rep.err('state.%s.%s : clé logique %s:0xNNNN attendue, reçu %r' % (kind, name, prefix, key))
                continue
            if key in seen:
                rep.err('state.%s : %s et %s visent la même clé %s (collision)' % (kind, seen[key], name, key))
                continue
            seen[key] = name
            bound = table[kind].get(key)
            if not bound:
                rep.err('state.%s.%s : %s hors des plages liées de native_ids.json (refusé)' % (kind, name, key))
                continue
            out[kind][name] = bound
    rep.ok('state : %d flag(s), %d var(s) liés à des ID natifs audités' % (len(out['flags']), len(out['vars'])))
    return out


def validate(pack, tree=None, table=None, rep=None):
    rep = rep or ee_pack.Report()
    try:
        _validate(pack, tree, table, rep)
    except QuestError as exc:
        rep.err(str(exc))
    except (KeyError, TypeError, AttributeError, IndexError) as exc:
        rep.err('structure invalide : %s %s' % (type(exc).__name__, exc))
    return rep


def _check_cond(cond, names, rep, where, consts):
    try:
        flags, vars_ = cond_refs(cond)
    except QuestError as exc:
        rep.err('%s : %s' % (where, exc))
        return
    for f in flags:
        if isinstance(f, tuple):
            if f[1] not in names.masks:
                rep.err('%s : masque inconnu %s' % (where, f[1]))
            continue
        if f not in names.flags and f not in VANILLA_READABLE:
            rep.err('%s : flag inconnu %s (déclarer dans state.flags ; flags vanilla lisibles : %s)' % (
                where, f, ', '.join(sorted(x for x in VANILLA_READABLE if x.startswith('FLAG_')))))
    for v in vars_:
        if v not in names.vars and v not in VANILLA_READABLE:
            rep.err('%s : var inconnue %s' % (where, v))
    if consts is not None:
        for f in list(flags) + list(vars_):
            if isinstance(f, str) and f in VANILLA_READABLE and f not in consts and f != 'VAR_RESULT':
                rep.err('%s : %s absent de l\'arbre' % (where, f))
    (k, v), = cond.items()
    if k in ('all', 'any'):
        if not isinstance(v, list) or not v:
            rep.err('%s : %s exige une liste non vide' % (where, k))
            return
        for child in v:
            _check_cond(child, names, rep, where, consts)
    elif k == 'not':
        _check_cond(v, names, rep, where, consts)
    if k == 'var':
        if type(v.get('value')) is not int or v.get('op', 'eq') not in OPS:
            rep.err('%s : var {name, op eq/ne/lt/ge/gt/le, value entier}' % where)
    if k == 'mask' and v.get('name') in names.masks:
        try:
            mask_bits(names, v['name'], v['value'])
        except QuestError as exc:
            rep.err('%s : %s' % (where, exc))


def _check_actions(acts, names, pack, rep, where, m, kind, ctx, consts, depth=0, buffered=None, stats=None):
    stats = stats if stats is not None else {'count': 0}
    buffered = buffered if buffered is not None else set()
    if depth > MAX_DEPTH:
        rep.err('%s : imbrication > %d' % (where, MAX_DEPTH))
        return
    if not isinstance(acts, list):
        rep.err('%s : liste d\'actions attendue' % where)
        return
    for a in acts:
        stats['count'] += 1
        if stats['count'] > MAX_ACTIONS:
            rep.err('%s : plus de %d actions' % (where, MAX_ACTIONS))
            return
        if not isinstance(a, dict) or len(a) != 1:
            rep.err('%s : action = objet à une clé' % where)
            continue
        (k, v), = a.items()
        if k not in ACTIONS:
            rep.err('%s : action inconnue %s' % (where, k))
            continue
        sub = lambda lst, b=None: _check_actions(lst, names, pack, rep, where, m, kind, ctx, consts, depth + 1,  # noqa
                                                  set(buffered) if b is None else b, stats)
        if k in ('set', 'clear', 'toggle'):
            if v not in names.flags:
                rep.err('%s : %s %s : seuls les flags du pack sont modifiables' % (where, k, v))
        elif k in ('setvar', 'addvar'):
            if not (isinstance(v, list) and len(v) == 2 and type(v[1]) is int and 0 <= v[1] <= 0xFFFF):
                rep.err('%s : %s [var, valeur 0..65535]' % (where, k))
            elif v[0] not in names.vars:
                rep.err('%s : %s %s : seules les vars du pack sont modifiables' % (where, k, v[0]))
            elif names.vars[v[0]] == DIFFICULTY_KEY:
                rep.err('%s : difficulty_ref n\'est écrite que par difficulty_freeze' % where)
        elif k == 'step':
            j = pack.get('journal', {})
            if 'step_var' not in j:
                rep.err('%s : step exige journal.step_var' % where)
            elif type(v) is not int or not 0 <= v <= j.get('max_step', 255):
                rep.err('%s : step %r hors de 0..journal.max_step' % (where, v))
        elif k in ('msg',):
            _check_msg(v, names, pack, rep, where, buffered)
        elif k == 'ask':
            _check_msg(v.get('dialogue'), names, pack, rep, where, buffered)
            sub(v.get('yes', []))
            sub(v.get('no', []))
        elif k == 'if':
            _check_cond(v.get('cond', {}), names, rep, where, consts)
            sub(v.get('then', []))
            sub(v.get('else', []))
        elif k == 'call':
            if v not in pack.get('scripts', {}):
                rep.err('%s : script inconnu %s' % (where, v))
        elif k == 'setmetatile':
            if m is None:
                rep.err('%s : setmetatile interdit hors d\'une carte du pack (adaptateur vanilla)' % where)
            elif v.get('tile') not in m['legend']:
                rep.err('%s : setmetatile : caractère %r absent de la légende' % (where, v.get('tile')))
            elif not (0 <= v.get('x', -1) < m['width'] and 0 <= v.get('y', -1) < m['height']):
                rep.err('%s : setmetatile hors de la carte' % where)
        elif k == 'refresh_tiles':
            if m is None or not m.get('tile_rules'):
                rep.err('%s : refresh_tiles exige une carte du pack avec tile_rules' % where)
        elif k == 'sound':
            if not re.fullmatch(r'SE_[A-Z0-9_]+', str(v)):
                rep.err('%s : sound : SE_* attendu' % where)
            elif consts is not None and v not in consts:
                rep.err('%s : son inconnu %s' % (where, v))
        elif k == 'reward':
            if v.get('guard') not in names.flags:
                rep.err('%s : reward %s : guard doit être un flag du pack' % (where, v.get('id')))
            if not v.get('item') and not v.get('money') and not v.get('annotation'):
                rep.err('%s : reward %s : item, money ou annotation requis' % (where, v.get('id')))
            if v.get('annotation') and v['annotation'] not in [e['dialogue'] for e in pack.get('journal', {}).get('entries', [])]:
                rep.err('%s : reward %s : annotation = dialogue d\'une entrée du journal attendu' % (where, v.get('id')))
            if v.get('item') and consts is not None and v['item'] not in consts:
                rep.err('%s : objet inconnu %s' % (where, v['item']))
            if v.get('money') is not None and (type(v['money']) is not int or not 0 < v['money'] <= 999999):
                rep.err('%s : money 1..999999' % where)
            ctx['rewards'].append((v.get('id'), v.get('guard'), where))
            sub(v.get('then', []))
            sub(v.get('already', []))
        elif k == 'battle':
            if v.get('trainer') not in ctx['trainers']:
                rep.err('%s : battle : dresseur inconnu %s' % (where, v.get('trainer')))
            if kind not in ('npc', 'sign', 'coord'):
                rep.err('%s : battle seulement dans un script de PNJ/panneau/déclencheur' % where)
            sub(v.get('after', []))
        elif k == 'warp':
            if v.get('map') not in ctx['map_ids'] and not (consts is not None and v.get('map') in consts) \
                    and not (consts is None and str(v.get('map', '')).startswith('MAP_')):
                rep.err('%s : warp : carte inconnue %s' % (where, v.get('map')))
        elif k == 'buffer_number':
            if v.get('slot') not in (1, 2, 3) or v.get('var') not in names.vars:
                rep.err('%s : buffer_number {slot 1..3, var du pack}' % where)
            buffered.add(v.get('slot'))
        elif k == 'buffer_text':
            if v.get('slot') not in (1, 2, 3) or not isinstance(pack['dialogues'].get(v.get('dialogue')), list) \
                    or len(pack['dialogues'][v['dialogue']]) != 1 or len(pack['dialogues'][v['dialogue']][0]) != 1:
                rep.err('%s : buffer_text {slot 1..3, dialogue d\'une seule ligne}' % where)
            buffered.add(v.get('slot'))
        elif k == 'difficulty_preview':
            if v.get('slot') not in (1, 2, 3):
                rep.err('%s : difficulty_preview {slot 1..3}' % where)
            if 'difficulty' not in pack:
                rep.err('%s : difficulty_preview exige la section difficulty' % where)
            buffered.add(v.get('slot'))
        elif k == 'difficulty_freeze':
            if 'difficulty' not in pack:
                rep.err('%s : difficulty_freeze exige la section difficulty' % where)
            sub(v.get('fail', []))
        elif k in ('hide', 'show'):
            o = ctx['objects'].get(v)
            if not o or 'hide_flag' not in o:
                rep.err('%s : %s %s : objet du pack avec hide_flag requis' % (where, k, v))
        elif k == 'move_object':
            if v.get('object') not in ctx['objects']:
                rep.err('%s : move_object : objet inconnu' % where)


def _check_msg(key, names, pack, rep, where, buffered):
    dlg = pack['dialogues'].get(key)
    if dlg is None:
        rep.err('%s : dialogue inconnu %s' % (where, key))
        return
    pages = dlg if isinstance(dlg, list) else [p for var in dlg.get('variants', []) for p in var.get('pages', [])] + \
        dlg.get('default', [])
    for page in pages:
        for line in page:
            for slot in re.findall(r'\{STR_VAR_(\d)\}', str(line)):
                if int(slot) not in buffered:
                    rep.err('%s : dialogue %s utilise STR_VAR_%s sans buffer préalable dans le script' % (where, key, slot))


def _call_graph_acyclic(pack, rep):
    graph = {}

    def calls(acts, out):
        for a in acts:
            (k, v), = a.items()
            if k == 'call':
                out.add(v)
            elif isinstance(v, dict):
                for key in ('then', 'else', 'yes', 'no', 'after', 'fail', 'already'):
                    if key in v:
                        calls(v[key], out)
        return out
    for name, acts in pack.get('scripts', {}).items():
        graph[name] = calls(acts, set())
    state = {}

    def visit(n, path):
        if state.get(n) == 1:
            rep.err('scripts : appel récursif %s' % ' -> '.join(path + [n]))
            return
        if state.get(n) == 2 or n not in graph:
            return
        state[n] = 1
        for c in graph[n]:
            visit(c, path + [n])
        state[n] = 2
    for n in graph:
        visit(n, [])


def flat_dialogues(pack):
    """{key or key#variant: pages} for the text checks."""
    out = {}
    for key, dlg in pack['dialogues'].items():
        if isinstance(dlg, list):
            out[key] = dlg
        elif isinstance(dlg, dict):
            for i, var in enumerate(dlg.get('variants', [])):
                out['%s#%d' % (key, i)] = var.get('pages')
            out['%s#default' % key] = dlg.get('default')
        else:
            out[key] = dlg
    return out


def check_trainer(t, rep, need, relative_ok, tree=None):
    ee_pack.check_party_moves(t, rep)
    if not 1 <= len(t['party']) <= 6:
        rep.err('trainer %s : 1 à 6 Pokémon' % t['id'])
    for mon in t['party']:
        ee_pack.check_trainer_options(mon, rep, 'trainer %s' % t['id'], tree)
        lvl = mon.get('level')
        if isinstance(lvl, dict):
            if not relative_ok:
                rep.err('trainer %s : niveau relatif sans section difficulty' % t['id'])
            k = lvl.get('ref_offset')
            if type(k) is not int or not 0 <= k <= 255 - RELATIVE_LEVEL_BASE:
                rep.err('trainer %s : ref_offset 0..%d' % (t['id'], 255 - RELATIVE_LEVEL_BASE))
        elif type(lvl) is not int or not 1 <= lvl <= 100:
            rep.err('trainer %s : niveau 1..100 ou {"ref_offset": k}' % t['id'])
        need(mon['species'], 'espèce')
    for f in ('class', 'pic', 'gfx'):
        if f in t:
            need(t[f], 'constante')
    if not re.fullmatch(r'[A-Z .\'-]{1,10}', t['name']):
        rep.err('trainer %s : nom 1 à 10 caractères MAJUSCULES' % t['id'])


def scenarios(m, names):
    """Truth assignments of the tile rules' conditions -> rows with the rules applied."""
    rules = m.get('tile_rules', [])
    out = []
    for bits in itertools.product((False, True), repeat=len(rules)):
        rows = [list(r) for r in m['rows']]
        for on, rule in zip(bits, rules):
            if on:
                for x, y, ch in rule['set']:
                    rows[y][x] = ch
        out.append((bits, [''.join(r) for r in rows]))
    return out


def warp_entries(m, legend):
    """(entry tile, warp tile) of each warp: a door is entered/left from the tile below."""
    out = []
    for w in m.get('warps', []):
        x, y = w['x'], w['y']
        ch = m['rows'][y][x]
        if legend[ch].get('door'):
            out.append(((x, y + 1), (x, y)))
        else:
            out.append(((x, y), (x, y)))
    return out


def reach_z(m, entries):
    """Tile graph with the engine's elevation rule (src/event_object_movement.c IsElevationMismatchAt,
    ObjectEventUpdateElevation): state (x, y, z); a tile of elevation e (not 0/15) is refused when
    z != 0 and z != e; z follows the tile except on/off elevation 15 (bridges) ; elevation 0
    (stairs) resets z. Ledges as in ee_pack.reachability. Returns (reached tiles, tiles with a way out).
    """
    w, h = m['width'], m['height']
    leg, rows = m['legend'], m['rows']

    def tile(x, y):
        return leg[rows[y][x]]

    def passable(x, y):
        return 0 <= x < w and 0 <= y < h and tile(x, y)['collision'] == 0

    def moves(st):
        x, y, z = st
        out = []
        for d, (dx, dy) in ee_pack.DIRS.items():
            nx, ny = x + dx, y + dy
            if not passable(nx, ny):
                continue
            t = tile(nx, ny)
            if t.get('ledge') and t['ledge'] != d:
                continue
            e = t['elevation']
            if z != 0 and e not in (0, 15) and e != z:
                continue
            nz = z if (e == 15 or tile(x, y)['elevation'] == 15) else e
            out.append((nx, ny, nz))
        return out

    starts = [(x, y, tile(x, y)['elevation'] if tile(x, y)['elevation'] != 15 else 0)
              for x, y in entries if passable(x, y)]
    seen, todo, fwd = set(starts), list(starts), {}
    while todo:
        st = todo.pop()
        fwd[st] = moves(st)
        for nx in fwd[st]:
            if nx not in seen:
                seen.add(nx)
                todo.append(nx)
    rev = {k: [] for k in seen}
    for a, ts in fwd.items():
        for t in ts:
            rev[t].append(a)
    exits = {(x, y) for x, y in entries}
    back = {st for st in seen if (st[0], st[1]) in exits}
    todo = list(back)
    while todo:
        st = todo.pop()
        for p in rev[st]:
            if p not in back:
                back.add(p)
                todo.append(p)
    reached = {(x, y) for x, y, _ in seen}
    stuck = {(x, y) for x, y, z in seen - back}
    return reached, reached - stuck


def check_map(pack, m, names, tree, rep, consts, all_maps):
    where = 'carte %s' % m.get('name')
    shim = {'map': m}
    if not ee_pack.MAP_NAME_RE.match(m['name']):
        rep.err('%s : name Ee + CamelCase' % where)
    if m['id'] != 'MAP_' + ee_pack.snake_upper(m['name']) or m['layout_id'] != 'LAYOUT_' + ee_pack.snake_upper(m['name']):
        rep.err('%s : id/layout_id dérivés du nom attendus' % where)
    if m['group'] != ee_pack.EXTENDED_GROUP:
        rep.err('%s : groupe réservé %s obligatoire' % (where, ee_pack.EXTENDED_GROUP))
    w, h = m['width'], m['height']
    cap = ee_tree.define_int(tree, 'include/fieldmap.h', 'MAX_MAP_DATA_SIZE') if tree else ee_pack.FALLBACK_MAX_MAP_DATA
    if (w + 15) * (h + 14) > cap:
        rep.err('%s : trop grande' % where)
    rows, legend = m['rows'], m['legend']
    if len(rows) != h or any(len(r) != w for r in rows):
        rep.err('%s : rows %dx%d attendu' % (where, w, h))
        return
    for ch, e in legend.items():
        for f, hi in (('metatile', 0x3FF), ('collision', 3), ('elevation', 15)):
            if type(e.get(f)) is not int or not 0 <= e[f] <= hi:
                rep.err('%s : legend[%s].%s' % (where, ch, f))
    if {c for r in rows for c in r} - set(legend):
        rep.err('%s : caractères hors légende' % where)
        return
    for rule in m.get('tile_rules', []):
        _check_cond(rule.get('if', {}), names, rep, where + ' tile_rules', consts)
        for x, y, ch in rule.get('set', []):
            if not (0 <= x < w and 0 <= y < h) or ch not in legend:
                rep.err('%s : tile_rules : (%s,%s,%r) invalide' % (where, x, y, ch))
                return
    taken = {}
    ents = ([('npc', o) for o in m.get('npcs', [])] + [('sign', o) for o in m.get('signs', [])] +
            [('trainer', o) for o in m.get('trainers', [])] + [('warp', o) for o in m.get('warps', [])] +
            [('coord', o) for o in m.get('coord_events', [])])
    for kind, e in ents:
        x, y = e.get('x'), e.get('y')
        if type(x) is not int or type(y) is not int or not (0 <= x < w and 0 <= y < h):
            rep.err('%s : %s %s hors carte' % (where, kind, e.get('id')))
            continue
        if kind != 'coord':
            if (x, y) in taken:
                rep.err('%s : %s %s sur (%d,%d) déjà prise par %s' % (where, kind, e.get('id'), x, y, taken[(x, y)]))
            taken[(x, y)] = '%s:%s' % (kind, e.get('id'))
        if 'id' in e and not ee_pack.ID_RE.match(e['id']):
            rep.err('%s : id invalide %r' % (where, e['id']))
    for o in m.get('npcs', []):
        if 'visible_if' in o:
            _check_cond(o['visible_if'], names, rep, where + ' npc ' + o['id'], consts)
            if o.get('hide_flag') not in names.flags:
                rep.err('%s : npc %s : visible_if exige hide_flag (flag du pack)' % (where, o['id']))
        if ('dialogue' in o) == ('script' in o):
            rep.err('%s : npc %s : dialogue OU script' % (where, o['id']))
    for s in m.get('signs', []):
        if ('dialogue' in s) == ('script' in s):
            rep.err('%s : sign %s : dialogue OU script' % (where, s['id']))
    for c in m.get('coord_events', []):
        if 'if' in c:
            _check_cond(c['if'], names, rep, where + ' coord ' + c['id'], consts)
        trig = c.get('trigger', {'var': 'VAR_TEMP_1', 'value': 0})
        if trig['var'] not in names.vars and not re.fullmatch(r'VAR_TEMP_[0-9A-F]', trig['var']):
            rep.err('%s : coord %s : trigger.var = var du pack ou VAR_TEMP_x' % (where, c['id']))
    # warps: destination exists and is reciprocal
    for i, wp in enumerate(m.get('warps', [])):
        to = wp.get('to', {})
        dest = all_maps.get(to.get('map'))
        if dest is None:
            rep.err('%s : warp %s : destination %s inconnue (carte du pack)' % (where, wp.get('id'), to.get('map')))
            continue
        dw = [x for x in dest.get('warps', []) if x.get('id') == to.get('warp')]
        if not dw:
            rep.err('%s : warp %s : warp %s absent de %s' % (where, wp.get('id'), to.get('warp'), dest['name']))
            continue
        back = dw[0].get('to', {})
        if not wp.get('one_way') and (back.get('map') != m['name'] or back.get('warp') != wp.get('id')):
            rep.err('%s : warp %s -> %s/%s non réciproque' % (where, wp.get('id'), dest['name'], to.get('warp')))
        ch = rows[wp['y']][wp['x']]
        if tree:
            beh = warp_behaviour(tree, m, legend[ch]['metatile'])
            if beh is None:
                # closed warp: blocking tile, opened by a tile rule that sets a warp tile there
                for r in m.get('tile_rules', []):
                    for x, y, c2 in r.get('set', []):
                        if (x, y) == (wp['x'], wp['y']) and legend[ch]['collision'] == 1:
                            beh = beh or warp_behaviour(tree, m, legend[c2]['metatile'])
                if beh is not None:
                    beh += ' (ouvert par tile_rules, fermé et bloquant sinon)'
            if beh is None:
                rep.err('%s : warp %s : la tuile %r (metatile %d) n\'a pas de comportement de warp dans l\'arbre' % (
                    where, wp.get('id'), ch, legend[ch]['metatile']))
            else:
                rep.ok('%s : warp %s sur %s' % (where, wp.get('id'), beh))
    # reachability per tile-rule scenario
    def attach_edges(mm):
        out = []
        for att in mm.get('attach', []):
            if tree:
                out += ee_pack.neighbour_open_edge({'map': mm}, att, tree)
            else:
                side = att['direction']
                out += [(x, y) for y in range(h) for x in range(w)
                        if mm['legend'][mm['rows'][y][x]]['collision'] == 0 and
                        ((side == 'left' and x == 0) or (side == 'right' and x == w - 1) or
                         (side == 'up' and y == 0) or (side == 'down' and y == h - 1))]
        return out
    access = m.get('access')
    via_warp = bool(access) and access.get('via') == 'warp'
    wents = warp_entries(m, legend)
    if access and not m.get('attach') and not via_warp:
        rep.err('%s : access exige une connexion publique (attach) ou via=warp' % where)
    if via_warp and m.get('attach'):
        rep.err('%s : access via=warp : aucune connexion de carte permise (attach)' % where)
    if not m.get('attach') and not wents:
        rep.err('%s : aucune entrée (attach ou warps)' % where)
        return
    for bits, srows in scenarios(m, names):
        sm = dict(m, rows=srows)
        sshim = {'map': sm}
        grid = ee_pack.walkable_grid(sshim)
        attach_entries = attach_edges(sm)
        entries = attach_entries + [e for e, _ in wents]
        if not entries:
            rep.err('%s : aucune entrée (attach ou warps)' % where)
            return
        reached, back = reach_z(sm, entries)
        stuck = reached - back
        tag = 'règles %s' % ''.join('1' if b else '0' for b in bits) if bits else 'statique'
        if stuck:
            rep.err('%s [%s] : softlock : %d tuile(s) sans retour (ex. %s)' % (where, tag, len(stuck), sorted(stuck)[0]))
        full_open = all(bits)
        if full_open or not bits:
            for kind, e in ents:
                if kind in ('coord',):
                    if (e['x'], e['y']) not in reached:
                        rep.err('%s : déclencheur %s inaccessible' % (where, e['id']))
                    continue
                if kind == 'warp':
                    if not any(en in reached for en, wt in wents if wt == (e['x'], e['y'])):
                        rep.err('%s : warp %s inaccessible' % (where, e.get('id')))
                    continue
                adj = ee_pack.adjacent_walkable(e['x'], e['y'], w, h, grid)
                if not any(a in reached for a in adj) and (e['x'], e['y']) not in reached:
                    rep.err('%s : %s %s inaccessible' % (where, kind, e.get('id')))
        rep.ok('%s [%s] : %d tuiles atteintes, %d avec retour' % (where, tag, len(reached), len(back)))
        if access:
            # The lock is judged from the public entrances (vanilla connections): a warp of the
            # pack can only be reached from inside the guarded zone.
            ix, iy = access['inside']
            lock_idx = [i for i, r in enumerate(m.get('tile_rules', [])) if r.get('if') == access.get('open_if')]
            public, _ = reach_z(sm, attach_entries)
            if lock_idx and not bits[lock_idx[0]] and (ix, iy) in public:
                rep.err('%s [%s] : access : la zone (%d,%d) est atteignable verrou fermé' % (where, tag, ix, iy))
            if bits == tuple(True for _ in bits) and (ix, iy) not in reached:
                rep.err('%s : access : la zone (%d,%d) reste inaccessible verrou ouvert' % (where, ix, iy))
    if access:
        _check_cond(access.get('open_if', {}), names, rep, where + ' access', consts)
        if not _requires_flag(access.get('open_if', {}), 'FLAG_SYS_GAME_CLEAR'):
            rep.err('%s : access.open_if doit exiger FLAG_SYS_GAME_CLEAR (accès post-Ligue)' % where)
        if via_warp:
            _check_warp_access(pack, m, access, rep, where)
        elif not any(r.get('if') == access.get('open_if') for r in m.get('tile_rules', [])):
            rep.err('%s : access.open_if doit être la condition d\'une tile_rule (verrou réel)' % where)
        else:
            rep.ok('%s : verrou d\'accès : zone %s fermée tant que open_if est faux' % (where, access['inside']))


def warp_paths(acts, scripts, conds=(), seen=()):
    """(target map, [conditions on the path]) of every `warp` action; `else` adds a negation."""
    for a in acts:
        (k, v), = a.items()
        if k == 'warp':
            yield v.get('map'), list(conds)
        elif k == 'if':
            yield from warp_paths(v.get('then', []), scripts, conds + (v['cond'],), seen)
            yield from warp_paths(v.get('else', []), scripts, conds + ({'not': v['cond']},), seen)
            # Either branch may change state before later actions.
            conds = ()
        elif k == 'call':
            if v not in seen:
                yield from warp_paths(scripts.get(v, []), scripts, conds, seen + (v,))
            conds = ()
        elif k in ('set', 'clear', 'toggle', 'setvar', 'addvar', 'step', 'difficulty_freeze'):
            conds = ()
        elif isinstance(v, dict):
            for sub in ('then', 'else', 'yes', 'no', 'after', 'already', 'fail'):
                if isinstance(v.get(sub), list):
                    yield from warp_paths(v[sub], scripts, conds, seen)
            conds = ()


def _cond_flags(cond, out=None):
    out = [] if out is None else out
    (k, v), = cond.items()
    if k == 'flag':
        out.append(v)
    elif k == 'all':
        for c in v:
            _cond_flags(c, out)
    return out


def _check_warp_access(pack, m, access, rep, where):
    """Access by scripted warp only: no map connection anywhere in the pack, and every warp of an
    adapter script into a pack map sits under a condition that requires each flag of open_if
    (FLAG_SYS_GAME_CLEAR among them). Before the League no script can therefore enter the pack."""
    guard = access.get('open_if', {})
    need = _cond_flags(guard)
    if not _requires_flag(guard, 'FLAG_SYS_GAME_CLEAR'):
        return  # reported by the open_if check
    if any(mm.get('attach') for mm in pack['maps']):
        rep.err('%s : access via=warp : une carte du pack a une connexion (attach)' % where)
    ids = {mm['name'] for mm in pack['maps']} | {mm['id'] for mm in pack['maps']}
    scripts = pack.get('scripts', {})
    entries = 0
    for ad in pack.get('adapters', []):
        lists = ([('coord ' + c['id'], c['script']) for c in ad.get('coord_events', [])] +
                 [('npc ' + o['id'], o['script']) for o in ad.get('npcs', []) if 'script' in o] +
                 [('sign ' + o['id'], o['script']) for o in ad.get('signs', []) if 'script' in o] +
                 [('hook ' + h['id'], h['script']) for h in ad.get('object_hooks', [])])
        for label, acts in lists:
            for target, conds in warp_paths(acts, scripts):
                if target not in ids:
                    continue
                if not _flag_implies(conds, guard):
                    rep.err('%s : access via=warp : %s (%s) entre dans %s sans exiger %s' % (
                        where, label, ad['map'], target, str(guard)))
                elif target in (m['name'], m['id']):
                    entries += 1
    if not entries:
        rep.err('%s : access via=warp : aucun warp d\'adaptateur vers cette carte' % where)
    else:
        rep.ok('%s : accès par %d warp(s) scripté(s), tous sous %s ; aucune connexion de carte' % (
            where, entries, ' + '.join(need)))


def _flag_implies(conditions, guard):
    """Prove implication for bounded flag-only conditions; unsupported forms fail closed."""
    def refs(c):
        if not isinstance(c, dict) or len(c) != 1:
            raise ValueError()
        k, v = next(iter(c.items()))
        if k in ('flag', 'not_flag') and isinstance(v, str):
            return {v}
        if k in ('all', 'any') and isinstance(v, list) and v:
            return set().union(*(refs(x) for x in v))
        if k == 'not':
            return refs(v)
        raise ValueError()
    try:
        flags = sorted(set().union(refs(guard), *(refs(c) for c in conditions)))
        if len(flags) > 12:
            return False
        for bits in itertools.product((False, True), repeat=len(flags)):
            state = State(flags=dict(zip(flags, bits)))
            if all(eval_cond(c, state, None) for c in conditions) and not eval_cond(guard, state, None):
                return False
        return True
    except (ValueError, KeyError, TypeError):
        return False


def _requires_flag(cond, flag):
    """True when cond can only hold with `flag` set (conjunctive form)."""
    if not isinstance(cond, dict) or len(cond) != 1:
        return False
    (k, v), = cond.items()
    if k == 'flag':
        return v == flag
    if k == 'all':
        return any(_requires_flag(c, flag) for c in v)
    if k == 'any':
        return all(_requires_flag(c, flag) for c in v)
    return False


_BEHAVIOURS = {}


def metatile_behaviours(tree):
    """{value: MB_NAME} from the enum of include/constants/metatile_behaviors.h."""
    if tree not in _BEHAVIOURS:
        text = ee_tree.read_text(Path(tree) / 'include/constants/metatile_behaviors.h')
        body = re.search(r'enum\s*\{(.*?)\}', text, re.S).group(1)
        out, cur = {}, -1
        for item in re.sub(r'//.*', '', body).split(','):
            item = item.strip()
            if not item:
                continue
            name, _, val = item.partition('=')
            cur = int(val.strip(), 0) if val.strip() else cur + 1
            out[cur] = name.strip()
        _BEHAVIOURS[tree] = out
    return _BEHAVIOURS[tree]


def warp_behaviour(tree, m, metatile):
    attr = ee_tree.metatile_attribute(tree, m['primary'], m['secondary'], metatile)
    name = metatile_behaviours(tree).get(attr & 0xFF, '')
    return name if re.search(r'DOOR|ARROW_WARP|LADDER|ESCALATOR|STAIRS|WARP', name) else None


def check_puzzle(pack, names, rep, ctx):
    pz = pack.get('puzzle')
    if not pz:
        return
    bits = names.masks.get(pz.get('mask'))
    if not bits:
        rep.err('puzzle : mask inconnu %s' % pz.get('mask'))
        return
    lock = pz.get('lock')
    if lock not in names.flags:
        rep.err('puzzle : lock doit être un flag du pack')
        return
    controls = []
    for cid in pz.get('controls', []):
        o = ctx['objects'].get(cid) or next((s for m in pack['maps'] for s in m.get('signs', []) if s['id'] == cid), None)
        if not o or 'script' not in o:
            rep.err('puzzle : commande %s sans script' % cid)
            return
        controls.append((cid, o['script']))
    req = list(pz.get('requires', []))
    for f in req:
        if f not in names.flags:
            rep.err('puzzle : requires %s : flag du pack attendu' % f)
            return
    world = {'FLAG_SYS_GAME_CLEAR': True}
    tracked = list(bits) + [lock]

    def step(state_key, reqv):
        s = State(dict(zip(tracked, state_key)), world=world)
        for f, b in zip(req, reqv):
            s.flags[f] = b
        out = []
        for cid, script in controls:
            for e in run(script, s, pack, names):
                out.append((cid, e.key(tracked), e))
        return out
    n = len(bits)
    initial = tuple([False] * (n + 1))
    solved_masks = set()
    for reqv in itertools.product((False, True), repeat=len(req)):
        complete = all(reqv)
        seen, q, edges = {initial}, deque([initial]), {}
        while q:
            k = q.popleft()
            edges[k] = []
            for cid, nk, e in step(k, reqv):
                edges[k].append(nk)
                if k[-1] and not nk[-1]:
                    rep.err('puzzle : la commande %s rouvre le verrou' % cid)
                if not k[-1] and nk[-1]:
                    if not complete:
                        rep.err('puzzle : verrou engagé sans les observations requises (%s)' % (reqv,))
                    solved_masks.add(nk[:-1])
                if nk not in seen:
                    seen.add(nk)
                    q.append(nk)
        # every unlocked state can come back to all-closed; every state can reach the lock when complete
        rev = {k: set() for k in edges}
        for a, ts in edges.items():
            for t in ts:
                rev.setdefault(t, set()).add(a)

        def back_from(targets):
            found, qq = set(targets), deque(targets)
            while qq:
                for p in rev.get(qq.popleft(), ()):
                    if p not in found:
                        found.add(p)
                        qq.append(p)
            return found
        zero = tuple([False] * n + [False])
        can_zero = back_from([zero])
        for k in seen:
            if not k[-1] and k not in can_zero:
                rep.err('puzzle : état %s sans retour à 000' % _bits(k[:-1]))
        if complete:
            locked = [k for k in seen if k[-1]]
            if not locked:
                rep.err('puzzle : aucune combinaison n\'engage le verrou (impasse)')
            can_lock = back_from(locked)
            for k in seen:
                if k not in can_lock:
                    rep.err('puzzle : état %s ne peut plus atteindre la solution (impasse)' % _bits(k[:-1]))
            rep.ok('puzzle : %d états explorés (observations complètes), %d verrouillés' % (len(seen), len(locked)))
        else:
            if any(k[-1] for k in seen):
                rep.err('puzzle : verrou atteignable sans observations complètes')
    if len(solved_masks) != 1:
        rep.err('puzzle : solution non unique : %s' % sorted(_bits(s) for s in solved_masks))
    else:
        sol = _bits(next(iter(solved_masks)))
        want = pz.get('solution')
        if want is not None and want != sol:
            rep.err('puzzle : solution calculée %s, déclarée %s' % (sol, want))
        else:
            rep.ok('puzzle : solution unique %s (bit 0 = %s, à droite), retour à 000 depuis tout état' % (sol, bits[0]))


def _bits(t):
    return ''.join('1' if b else '0' for b in reversed(t))


def check_journal(pack, names, rep):
    j = pack.get('journal')
    if not j:
        return
    sv = j.get('step_var')
    if sv not in names.vars:
        rep.err('journal : step_var doit être une var du pack')
        return
    mx = j.get('max_step')
    if type(mx) is not int or not 1 <= mx <= 32:
        rep.err('journal : max_step 1..32')
        return
    entries = j.get('entries', [])
    if j.get('default') not in pack['dialogues']:
        rep.err('journal : default : dialogue inconnu')
    shown = set()
    for s in range(mx + 1):
        st = State(vars_={sv: s})
        for i, e in enumerate(entries):
            if eval_cond(e['if'], st, names):
                shown.add(i)
                break
    for i, e in enumerate(entries):
        if e.get('dialogue') not in pack['dialogues']:
            rep.err('journal : entrée %d : dialogue inconnu' % i)
        if i not in shown:
            rep.err('journal : entrée %d jamais affichée pour step 0..%d (ordre ou condition)' % (i, mx))
    rep.ok('journal : %d entrées, étapes 0..%d couvertes' % (len(entries), mx))


def _validate(pack, tree, table, rep):
    err, ok = rep.err, rep.ok
    if pack.get('schema') != SCHEMA:
        err('schema : %s attendu' % SCHEMA)
        return
    for owner in pack.get('maps', []) + pack.get('adapters', []):
        for event in owner.get('coord_events', []):
            if 'passage' in event:
                passage = event['passage']
                if event.get('lock', True) is not True:
                    err('passage %s : lock doit être actif pour le dialogue de refus' % event.get('id'))
                if not isinstance(passage, dict) or not all(k in passage for k in ('open_if', 'to', 'refusal')):
                    err('passage %s : open_if, to et refusal requis' % event.get('id'))
                    return
                if 'script' in event and event['script'] != _passage_actions(passage):
                    err('passage %s : script et passage incompatibles' % event.get('id'))
                _check_cond(passage['open_if'], Names(pack), rep, 'passage ' + str(event.get('id')), None)
                if owner in pack.get('adapters', []) and not _requires_flag(event.get('if', {}), 'FLAG_SYS_GAME_CLEAR'):
                    err('passage %s : adaptateur vanilla exige if FLAG_SYS_GAME_CLEAR pour préserver l’acte I' % event.get('id'))
    expand(pack)
    if not ee_pack.ID_RE.match(str(pack.get('id', ''))):
        err('id : a-z0-9_, 2 à 24 caractères')
        return
    table = table or load_native_table()
    names = Names(pack)
    resolve_state(pack, table, rep)
    if tree:
        problems = ee_ids.verify_against_tree(table, tree)
        for p in problems:
            err('native_ids : ' + p)
        if not problems:
            ok('native_ids.json : %d flags et %d vars re-vérifiés libres dans l\'arbre' % (len(table['flags']), len(table['vars'])))
    else:
        rep.warn('native_ids.json non re-vérifié contre l\'arbre (NOT MEASURED sans --tree)')
    for mname, bits in names.masks.items():
        if not bits or len(bits) > 16 or any(b not in names.flags for b in bits) or len(set(bits)) != len(bits):
            err('masks.%s : 1 à 16 flags distincts du pack' % mname)
    consts = ee_tree.all_constants(tree) | _enum_names(tree) if tree else None
    if not tree:
        rep.warn('constantes (sons, objets, espèces, sprites) non vérifiées : pas d\'arbre')

    def need(name, what):
        if consts is not None and name not in consts:
            err('%s inconnu dans l\'arbre : %s' % (what, name))
    maps = pack.get('maps', [])
    if not maps:
        err('maps : au moins une carte')
        return
    all_maps = {m['name']: m for m in maps}
    if len(all_maps) != len(maps):
        err('maps : noms dupliqués')
    ctx = map_ctx(pack)
    ctx['rewards'] = []
    # object ids are global to the pack (local ids, labels)
    ids = [o['id'] for m in maps for k in ('npcs', 'signs', 'trainers', 'coord_events') for o in m.get(k, [])]
    ids += [o['id'] for ad in pack.get('adapters', []) for k in ('npcs', 'signs', 'coord_events', 'object_hooks')
            for o in ad.get(k, [])]
    ids += [t['id'] for t in pack.get('battle_trainers', [])]
    dup = {i for i in ids if ids.count(i) > 1}
    if dup:
        err('ids dupliqués dans le pack : %s' % ', '.join(sorted(dup)))
    for m in maps:
        check_map(pack, m, names, tree, rep, consts, all_maps)
        for t in m.get('trainers', []):
            check_trainer(t, rep, need, 'difficulty' in pack, tree)
            if not 1 <= t.get('sight', 0) <= 8:
                err('trainer %s : sight 1..8' % t['id'])
        for o in m.get('npcs', []):
            need(o['gfx'], 'sprite')
        for f in ('music', 'region_map_section', 'weather', 'map_type'):
            need(m[f], f)
        enc = m.get('encounters', {}).get('land')
        if enc:
            if len(enc.get('mons', [])) != 12:
                err('%s : encounters.land : 12 emplacements' % m['name'])
            for mon in enc.get('mons', []):
                need(mon['species'], 'espèce')
            if not any(m['legend'][c].get('grass') for r in m['rows'] for c in r):
                err('%s : encounters.land sans hautes herbes' % m['name'])
    for t in pack.get('battle_trainers', []):
        check_trainer(t, rep, need, 'difficulty' in pack, tree)
    for t in ctx['trainers'].values():
        for f in ('intro', 'defeat', 'post'):
            if f in t and t[f] not in pack['dialogues']:
                err('trainer %s : dialogue %s inconnu' % (t['id'], t[f]))
    for ad in pack.get('adapters', []):
        if not str(ad.get('map', '')).startswith('MAP_'):
            err('adapter : map MAP_* vanilla attendue')
            continue
        if ad['map'] in {m['id'] for m in maps}:
            err('adapter %s : vise une carte du pack' % ad['map'])
        if tree:
            try:
                _, vdata = ee_tree.map_json(tree, ad['map'])
                vw, vh, vblocks = ee_tree.layout_blocks(tree, vdata['layout'])
                vtaken = {(o['x'], o['y']) for o in vdata.get('object_events', [])
                          if not str(o.get('local_id', '')).startswith('LOCALID_EE_')}
                for o in ad.get('npcs', []) + ad.get('coord_events', []):
                    if not (0 <= o['x'] < vw and 0 <= o['y'] < vh) or (vblocks[o['y'] * vw + o['x']] >> 10) & 3:
                        err('adapter %s : %s (%d,%d) hors carte ou tuile bloquante' % (ad['map'], o['id'], o['x'], o['y']))
                    elif o in ad.get('npcs', []) and (o['x'], o['y']) in vtaken:
                        err('adapter %s : %s sur un objet vanilla' % (ad['map'], o['id']))
            except ee_tree.TreeError as exc:
                err('adapter : %s' % exc)
        for c in ad.get('coord_events', []):
            if 'if' in c:
                _check_cond(c['if'], names, rep, 'adapter coord ' + c['id'], consts)
            if c.get('trigger', {}).get('var') not in names.vars:
                err('adapter %s : coord %s : trigger.var doit être une var du pack (jamais une var vanilla)' % (
                    ad['map'], c.get('id')))
        for o in ad.get('npcs', []):
            need(o['gfx'], 'sprite')
            if 'visible_if' in o:
                _check_cond(o['visible_if'], names, rep, 'adapter npc ' + o['id'], consts)
                if o.get('hide_flag') not in names.flags:
                    err('adapter npc %s : visible_if exige hide_flag' % o['id'])
        for hk in ad.get('object_hooks', []):
            if not ee_pack.ID_RE.match(str(hk.get('id', ''))) or not re.fullmatch(r'\w+', str(hk.get('object', ''))):
                err('adapter %s : object_hooks : id et object (label du script vanilla) requis' % ad['map'])
                continue
            _check_cond(hk.get('if', {}), names, rep, 'adapter hook ' + hk['id'], consts)
            if not _requires_flag(hk.get('if', {}), 'FLAG_SYS_GAME_CLEAR'):
                err('adapter hook %s : la condition doit exiger FLAG_SYS_GAME_CLEAR (script vanilla intact avant la Ligue)'
                    % hk['id'])
            if tree:
                try:
                    _, vdata = ee_tree.map_json(tree, ad['map'])
                    hooked = names.obj_label('A%d' % pack['adapters'].index(ad), hk['id'])
                    objs = [o for o in vdata.get('object_events', []) if o.get('script') in (hk['object'], hooked)]
                    if len(objs) != 1:
                        err('adapter %s : hook %s : %d objet(s) portent le script %s (1 attendu)' % (
                            ad['map'], hk['id'], len(objs), hk['object']))
                    else:
                        ok('adapter %s : hook %s : objet vanilla (%d,%d) redirigé, repli goto %s' % (
                            ad['map'], hk['id'], objs[0]['x'], objs[0]['y'], hk['object']))
                except ee_tree.TreeError as exc:
                    err('adapter : %s' % exc)
        ok('adapter %s : ajouts seulement (%d PNJ, %d panneaux, %d déclencheurs)' % (
            ad['map'], len(ad.get('npcs', [])), len(ad.get('signs', [])), len(ad.get('coord_events', []))))
    for where, m, kind, acts in iter_scripts(pack):
        _check_actions(acts, names, pack, rep, where, m, kind, ctx, consts)
    _call_graph_acyclic(pack, rep)
    # reward unicity: one guard per reward id, one reward per guard
    seen_ids, seen_guards = {}, {}
    for rid, guard, where in ctx['rewards']:
        if rid in seen_ids:
            err('récompense %s remise par deux scripts (%s, %s)' % (rid, seen_ids[rid], where))
        if guard in seen_guards and seen_guards[guard] != rid:
            err('flag de garde %s partagé par deux récompenses' % guard)
        seen_ids[rid], seen_guards[guard] = where, rid
    writes = _flag_writes(pack)
    for rid, guard, where in ctx['rewards']:
        if writes.get(guard, 0) > 0:
            err('flag de garde %s aussi modifié hors de sa récompense' % guard)
    if ctx['rewards']:
        ok('récompenses : %d, chacune gardée par un flag distinct' % len(ctx['rewards']))
    # dialogues
    for key, dlg in pack['dialogues'].items():
        if isinstance(dlg, dict):
            for i, var in enumerate(dlg.get('variants', [])):
                _check_cond(var.get('if', {}), names, rep, 'dialogue %s variante %d' % (key, i), consts)
            if 'default' not in dlg:
                err('dialogue %s : default requis' % key)
    ee_pack.check_texts({'dialogues': flat_dialogues(pack)}, tree, rep)
    check_puzzle(pack, names, rep, ctx)
    check_journal(pack, names, rep)
    if 'difficulty' in pack:
        dv = pack['difficulty'].get('var')
        if names.vars.get(dv) != DIFFICULTY_KEY:
            err('difficulty.var doit être une var du pack liée à %s (difficulty_ref)' % DIFFICULTY_KEY)
        if tree:
            if not difficulty_patch_present(tree):
                rep.warn('patch %s absent de l\'arbre : ee apply --patches le posera dans la copie' % DIFFICULTY_PATCH)
            else:
                alias = ee_tree.defined_names(tree, 'include/constants/vars.h').get(DIFFICULTY_ALIAS)
                want = table['vars'][DIFFICULTY_KEY]['symbol']
                if alias != want:
                    err('%s vaut %s dans l\'arbre, native_ids.json lie %s à %s' % (DIFFICULTY_ALIAS, alias, DIFFICULTY_KEY, want))
                else:
                    ok('difficulté : %s = %s (patch présent)' % (DIFFICULTY_ALIAS, want))


def _enum_names(tree):
    ee_pack._in_other_headers(tree, '')
    return ee_pack._HEADER_CACHE[tree]


def _flag_writes(pack):
    """Count set/clear/toggle of each flag outside reward guards."""
    out = {}

    def walk(acts):
        for a in acts:
            (k, v), = a.items()
            if k in ('set', 'clear', 'toggle'):
                out[v] = out.get(v, 0) + 1
            elif isinstance(v, dict):
                for key in ('then', 'else', 'yes', 'no', 'after', 'fail', 'already'):
                    if key in v:
                        walk(v[key])
    for _, _, _, acts in iter_scripts(pack):
        walk(acts)
    return out


def difficulty_patch_present(tree):
    p = Path(tree) / 'src' / 'battle_main.c'
    return p.exists() and 'EeTrainerMonLevel' in ee_tree.read_text(p)


# ---------------------------------------------------------------------------
# generation


def _passage_actions(p):
    return [{'if': {'cond': p['open_if'], 'then': [{'warp': p['to']}],
                    'else': [{'msg': p['refusal']}]}}]


def expand(pack):
    """Derived content: the journal becomes the named script `journal` (idempotent)."""
    for owner in pack.get('maps', []) + pack.get('adapters', []):
        for event in owner.get('coord_events', []):
            if 'passage' in event:
                p = event['passage']
                if isinstance(p, dict) and all(k in p for k in ('open_if', 'to', 'refusal')):
                    event.setdefault('script', _passage_actions(p))
    j = pack.get('journal')
    if j and 'journal' not in pack.setdefault('scripts', {}):
        acts = [{'if': {'cond': e['if'], 'then': [{'msg': e['dialogue']}, {'stop': True}]}} for e in j.get('entries', [])]
        pack['scripts']['journal'] = acts + [{'msg': j['default']}]
    return pack


def _text_blocks(pack, names, charmap, encode_text_block):
    out = []
    for key, dlg in pack['dialogues'].items():
        if isinstance(dlg, list):
            out.append(encode_text_block(names.text(key), dlg, charmap))
        else:
            for i, var in enumerate(dlg['variants']):
                out.append(encode_text_block(names.text(key, i), var['pages'], charmap))
            out.append(encode_text_block(names.text(key, 'D'), dlg['default'], charmap))
    return out


def _cond_script(names, label, rules):
    """`rules` = [(cond, [lines when true], [lines when false])] -> a `return` script."""
    em = Emitter(names, label)
    for cond, yes, no in rules:
        t, f, done = em.label(), em.label(), em.label()
        em.cond(cond, t, f)
        em.mark(t)
        for line in yes:
            em.put(line)
        em.put('goto %s' % done)
        em.mark(f)
        for line in no:
            em.put(line)
        em.mark(done)
    em.put('return')
    return '%s::\n%s\n' % (label, '\n'.join(em.lines))


def object_label(m_or_adapter, obj_id, names, adapter_idx=None):
    if adapter_idx is None:
        return '%s_EventScript_%s' % (m_or_adapter['name'], camel(obj_id))
    return names.obj_label('A%d' % adapter_idx, obj_id)


def _entity_script(names, label, e, kind, ctx):
    if 'script' in e:
        return compile_script(names, label, e['script'], ctx, kind)
    dlg = names.pack['dialogues'][e['dialogue']]
    if isinstance(dlg, list):
        box = 'MSGBOX_NPC' if kind == 'npc' else 'MSGBOX_SIGN'
        return '%s::\n\tmsgbox %s, %s\n\tend\n' % (label, names.text(e['dialogue']), box)
    return compile_script(names, label, [{'msg': e['dialogue']}], ctx, kind)


def map_scripts(pack, m, names, ctx, trainer_consts):
    name = m['name']
    head = ['%s_MapScripts::' % name]
    body = []
    visible = [o for o in m.get('npcs', []) if 'visible_if' in o]
    if m.get('tile_rules'):
        head.append('\tmap_script MAP_SCRIPT_ON_LOAD, %s_OnLoad' % name)
        body.append('%s_OnLoad:\n\tcall %s_EventScript_EeTiles\n\tend\n' % (name, name))
        rules = []
        for r in m['tile_rules']:
            yes = []
            for x, y, ch in r['set']:
                e = m['legend'][ch]
                yes.append('setmetatile %d, %d, %d, %s' % (x, y, e['metatile'], 'TRUE' if e['collision'] else 'FALSE'))
            rules.append((r['if'], yes, []))
        body.append(_cond_script(names, '%s_EventScript_EeTiles' % name, rules))
    if visible:
        head.append('\tmap_script MAP_SCRIPT_ON_TRANSITION, %s_OnTransition' % name)
        body.append('%s_OnTransition:\n\tcall %s_EventScript_EeVisible\n\tend\n' % (name, name))
        body.append(_cond_script(names, '%s_EventScript_EeVisible' % name, [
            (o['visible_if'], ['clearflag %s' % names.flag(o['hide_flag'])], ['setflag %s' % names.flag(o['hide_flag'])])
            for o in visible]))
    head.append('\t.byte 0\n')
    mctx = dict(ctx, map=m)
    for o in m.get('npcs', []):
        body.append(_entity_script(names, object_label(m, o['id'], names), o, 'npc', mctx))
    for o in m.get('signs', []):
        body.append(_entity_script(names, object_label(m, o['id'], names), o, 'sign', mctx))
    for c in m.get('coord_events', []):
        body.append(compile_script(names, object_label(m, c['id'], names), c['script'], mctx,
                                   'coord' if c.get('lock', True) else 'coord_free', guard=c.get('if')))
    for t in m.get('trainers', []):
        body.append('%s::\n\ttrainerbattle_single %s, %s, %s\n\tmsgbox %s, MSGBOX_AUTOCLOSE\n\tend\n' % (
            object_label(m, t['id'], names), trainer_consts[t['id']], names.text(t['intro']), names.text(t['defeat']),
            names.text(t['post'])))
    return '\n'.join(head) + '\n' + '\n'.join(body)


def shared_scripts(pack, names, ctx, charmap, encode_text_block, hooks):
    """Named scripts, adapter scripts, hook wrappers and every text of the pack."""
    out = ['@ ee-pack/2 %s : scripts partagés et textes' % pack['id'], '']
    for sname, acts in pack.get('scripts', {}).items():
        out.append(compile_script(names, names.script(sname), acts, dict(ctx, map=None), 'sub'))
    for i, ad in enumerate(pack.get('adapters', [])):
        actx = dict(ctx, map=None)
        for o in ad.get('npcs', []):
            out.append(_entity_script(names, object_label(ad, o['id'], names, i), o, 'npc', actx))
        for o in ad.get('signs', []):
            out.append(_entity_script(names, object_label(ad, o['id'], names, i), o, 'sign', actx))
        for c in ad.get('coord_events', []):
            out.append(compile_script(names, object_label(ad, c['id'], names, i), c['script'], actx,
                                      'coord' if c.get('lock', True) else 'coord_free', guard=c.get('if')))
        for hk in ad.get('object_hooks', []):
            label = names.obj_label('A%d' % i, hk['id'])
            em = Emitter(names, label)
            t, f = em.label(), em.label()
            em.cond(hk['if'], t, f)
            em.mark(f)
            em.put('goto %s' % hk['object'])
            em.mark(t)
            em.put('goto %s_Run' % label)
            out.append('%s::\n%s\n' % (label, '\n'.join(em.lines)))
            out.append(compile_script(names, label + '_Run', hk['script'], dict(actx, vanilla=hk['object']), 'npc'))
        visible = [o for o in ad.get('npcs', []) if 'visible_if' in o]
        if visible:
            part = names.obj_label('A%d' % i, 'visible')
            out.append(_cond_script(names, part, [
                (o['visible_if'], ['clearflag %s' % names.flag(o['hide_flag'])], ['setflag %s' % names.flag(o['hide_flag'])])
                for o in visible]))
            hook = hooks.get(ad['map'])
            if hook:
                out.append('%s::\n\tcall %s\n\t%s\n' % (hook['label'], part,
                                                         'goto %s' % hook['orig'] if hook['orig'] else 'end'))
    out += _text_blocks(pack, names, charmap, encode_text_block)
    return '\n'.join(out) + '\n'


def object_event(names, o, label, trainer=False):
    return {'local_id': names.localid(o['id']), 'graphics_id': o['gfx'], 'x': o['x'], 'y': o['y'],
            'elevation': o.get('elevation', 3),
            'movement_type': o.get('movement', 'MOVEMENT_TYPE_FACE_DOWN'), 'movement_range_x': 0, 'movement_range_y': 0,
            'trainer_type': 'TRAINER_TYPE_NORMAL' if trainer else 'TRAINER_TYPE_NONE',
            'trainer_sight_or_berry_tree_id': str(o.get('sight', 0)), 'script': label,
            'flag': names.flag(o['hide_flag']) if o.get('hide_flag') else '0'}


def coord_event(names, c, label):
    trig = c.get('trigger', {'var': 'VAR_TEMP_1', 'value': 0})
    return {'type': 'trigger', 'x': c['x'], 'y': c['y'], 'elevation': 0, 'var': names.var(trig['var']),
            'var_value': str(trig['value']), 'script': label}


def map_json_v2(pack, m, names):
    obj = [object_event(names, o, object_label(m, o['id'], names)) for o in m.get('npcs', [])]
    obj += [object_event(names, t, object_label(m, t['id'], names), trainer=True) for t in m.get('trainers', [])]
    bg = [{'type': 'sign', 'x': s['x'], 'y': s['y'], 'elevation': 0, 'player_facing_dir': 'BG_EVENT_PLAYER_FACING_ANY',
           'script': object_label(m, s['id'], names)} for s in m.get('signs', [])]
    maps = {x['name']: x for x in pack['maps']}
    warps = []
    for wp in m.get('warps', []):
        dest = maps[wp['to']['map']]
        idx = [x['id'] for x in dest['warps']].index(wp['to']['warp'])
        warps.append({'x': wp['x'], 'y': wp['y'], 'elevation': 0, 'dest_map': dest['id'], 'dest_warp_id': str(idx)})
    return {'id': m['id'], 'name': m['name'], 'layout': m['layout_id'], 'music': m['music'],
            'region_map_section': m['region_map_section'], 'requires_flash': m['requires_flash'],
            'weather': m['weather'], 'map_type': m['map_type'], 'allow_cycling': m['allow_cycling'],
            'allow_escaping': m['allow_escaping'], 'allow_running': m['allow_running'],
            'show_map_name': m['show_map_name'], 'battle_scene': m['battle_scene'],
            'connections': [{'map': a['map'], 'offset': a['offset'], 'direction': a['direction']} for a in m.get('attach', [])],
            'object_events': obj, 'warp_events': warps,
            'coord_events': [coord_event(names, c, object_label(m, c['id'], names)) for c in m.get('coord_events', [])],
            'bg_events': bg}


def adapt_vanilla_map_json(data, ad, idx, names):
    """Append the adapter's events to a vanilla map.json; drop this pack's previous ones (idempotent)."""
    prefix = 'EeQ_%s_' % names.cc
    lid = 'LOCALID_EE_%s_' % names.up
    data['object_events'] = [o for o in data.get('object_events', []) if not str(o.get('local_id', '')).startswith(lid)]
    data['bg_events'] = [b for b in data.get('bg_events', []) if not str(b.get('script', '')).startswith(prefix)]
    data['coord_events'] = [c for c in data.get('coord_events', []) if not str(c.get('script', '')).startswith(prefix)]
    data['object_events'] += [object_event(names, o, object_label(ad, o['id'], names, idx)) for o in ad.get('npcs', [])]
    data['bg_events'] += [{'type': 'sign', 'x': s['x'], 'y': s['y'], 'elevation': 0,
                           'player_facing_dir': 'BG_EVENT_PLAYER_FACING_ANY',
                           'script': object_label(ad, s['id'], names, idx)} for s in ad.get('signs', [])]
    data['coord_events'] += [coord_event(names, c, object_label(ad, c['id'], names, idx)) for c in ad.get('coord_events', [])]
    for hk in ad.get('object_hooks', []):
        label = names.obj_label('A%d' % idx, hk['id'])
        hits = [o for o in data['object_events'] if o.get('script') in (hk['object'], label)]
        if len(hits) != 1:
            raise QuestError('hook %s : %d objet(s) avec le script %s' % (hk['id'], len(hits), hk['object']))
        hits[0]['script'] = label
    return data


# [ \t] only: `\s` would swallow the newline and glue the next header line (seen with two hooks)
HOOK_RE = r'^\tmap_script MAP_SCRIPT_ON_TRANSITION, (\w+)(?:[ \t]*@ ee:hook (\w+) orig=(\w+))?[ \t]*$'


def unhook_pack(text, pack_id):
    """Undo this pack's `@ ee:hook` header lines (orig restored, orig=none dropped): re-apply starts clean."""
    def back(mm):
        return '' if mm.group(2) == 'none' else '\tmap_script MAP_SCRIPT_%s, %s\n' % (mm.group(1), mm.group(2))
    return re.sub(r'^\tmap_script MAP_SCRIPT_(\w+), \w+[ \t]*@ ee:hook %s orig=(\w+)[ \t]*\n' % re.escape(pack_id),
                  back, text, flags=re.M)


def hook_on_transition(text, header, label, pack_id, kind='ON_TRANSITION'):
    """Redirect a vanilla map's ON_TRANSITION to `label` (which calls our part then goes to the original).

    Returns (new_text, original_label or None). Re-applying keeps the recorded original.
    """
    start = text.index(header + '::')
    end = text.index('\t.byte 0', start)
    block = text[start:end]
    m = re.search(HOOK_RE.replace('ON_TRANSITION', kind), block, re.M)
    if m:
        orig = m.group(3) if m.group(2) == pack_id else m.group(1)
        if m.group(2) == pack_id and orig == 'none':
            orig = None
        new_line = '\tmap_script MAP_SCRIPT_%s, %s @ ee:hook %s orig=%s' % (kind, label, pack_id, orig or 'none')
        block = block[:m.start()] + new_line + block[m.end():]
    else:
        orig = None
        block += '\tmap_script MAP_SCRIPT_%s, %s @ ee:hook %s orig=none\n' % (kind, label, pack_id)
    return text[:start] + block + text[end:], orig
