#!/usr/bin/env python3
"""Integrate a validated pack into a COPY of the pokeemerald tree.

Writes the engine's own source data: data/layouts/<Name>/{map,border}.bin and
layouts.json, data/maps/<Name>/{map.json,scripts.inc}, map_groups.json,
data/event_scripts.s, trainers, wild encounters, then runs the tree's own
mapjson and jsonproc. Never touches a tree that lacks the .ee-workcopy marker.
Re-applying the same pack is idempotent (marker blocks / upserts by id).
"""
import json
import re
import shutil
import struct
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import ee_pack  # noqa: E402
import ee_tree  # noqa: E402

MARKER = '.ee-workcopy'
STATE = Path('.ee') / 'registry.json'
VIRTUAL_BASE = {'flags': 1000000, 'vars': 1100000, 'trainers': 1200000, 'texts': 1300000}


class ApplyError(RuntimeError):
    pass


def _native_table():
    path = HERE / 'data' / 'native_ids.json'
    return json.loads(path.read_text(encoding='utf-8')) if path.exists() else {}


def jload(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))


def jdump(path, data):
    Path(path).write_text(json.dumps(data, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')


def prepare_tree(src, dst):
    """cp -a of a built tree into a work copy (mtimes kept: no needless rebuild)."""
    src, dst = Path(src), Path(dst)
    if dst.exists():
        raise ApplyError('destination existe déjà : %s' % dst)
    shutil.copytree(src, dst, symlinks=True, copy_function=shutil.copy2)
    (dst / MARKER).write_text('work copy made by ee prepare-tree from %s\n' % src, encoding='utf-8')
    return dst


def require_copy(tree):
    if not (Path(tree) / MARKER).exists():
        raise ApplyError('%s n\'est pas une copie de travail (marqueur %s absent) : '
                         'utiliser `ee prepare-tree` ; l\'arbre d\'origine n\'est jamais modifié' % (tree, MARKER))


def load_registry(tree):
    p = Path(tree) / STATE
    return jload(p) if p.exists() else {'schema': 1, 'packs': {}, 'virtual_next': dict(VIRTUAL_BASE)}


def save_registry(tree, reg):
    p = Path(tree) / STATE
    p.parent.mkdir(exist_ok=True)
    jdump(p, reg)


def allocate(tree, pack, reg):
    """Native ids for the pack's trainers (+ optional flags/vars) from tree-verified pools."""
    entry = reg['packs'].setdefault(pack['id'], {'flags': {}, 'vars': {}, 'trainers': {}, 'virtual': {}})
    used_trainers = {v['value'] for p in reg['packs'].values() for v in p['trainers'].values()}
    count = ee_tree.define_int(tree, 'include/constants/opponents.h', 'TRAINERS_COUNT')
    base = reg.setdefault('trainers_base', None)
    if base is None:
        base = reg['trainers_base'] = count
    mx = ee_tree.define_int(tree, 'include/constants/opponents.h', 'MAX_TRAINERS_COUNT')
    nxt = base + len(used_trainers)
    for t in pack['trainers']:
        if t['id'] in entry['trainers']:
            continue
        if nxt >= mx:
            raise ApplyError('plage de dresseurs réservée épuisée (%d..%d)' % (base, mx - 1))
        entry['trainers'][t['id']] = {'const': 'TRAINER_EE_%s_%s' % (pack['id'].upper(), t['id'].upper()), 'value': nxt}
        nxt += 1
    for kind in ('flags', 'vars'):
        wanted = pack.get(kind, [])
        pool = None
        for name in wanted:
            if name in entry[kind]:
                continue
            if pool is None:
                taken = {v['native'] for p in reg['packs'].values() for v in p[kind].values()}
                reserved = {e['symbol'] for e in _native_table().get(kind, {}).values()}
                pool = [(n, v) for n, v in ee_tree.unused_pool(tree, kind) if n not in taken and n not in reserved]
            if not pool:
                raise ApplyError('plus de %s natif libre vérifié' % kind)
            native, value = pool.pop(0)
            entry[kind][name] = {'const': '%s_EE_%s_%s' % (kind[:-1].upper(), pack['id'].upper(), name.upper()),
                                 'native': native, 'value': value}
    for kind, names in (('trainers', [t['id'] for t in pack['trainers']]), ('texts', list(pack['dialogues']))):
        for n in names:
            key = '%s:%s' % (kind, n)
            if key not in entry['virtual']:
                entry['virtual'][key] = reg['virtual_next'][kind]
                reg['virtual_next'][kind] += 1
    return entry


def encode_text_block(label, pages, charmap):
    data = ee_tree.encode_pages(pages, charmap)
    lines = ['%s:' % label]
    for i in range(0, len(data), 16):
        lines.append('\t.byte ' + ','.join('0x%02X' % b for b in data[i:i + 16]))
    return '\n'.join(lines) + '\n'


def camel(pack):
    return pack['map']['name']


def scripts_inc(pack, entry, charmap):
    n = camel(pack)
    out = ['%s_MapScripts::' % n, '\t.byte 0', '']
    texts = []

    def tl(key):
        return '%s_Text_%s' % (n, ''.join(p.capitalize() for p in key.split('_')))
    for npc in pack['npcs']:
        out += ['%s_EventScript_%s::' % (n, ''.join(p.capitalize() for p in npc['id'].split('_'))),
                '\tmsgbox %s, MSGBOX_NPC' % tl(npc['dialogue']), '\tend', '']
    for sign in pack['signs']:
        out += ['%s_EventScript_%s::' % (n, ''.join(p.capitalize() for p in sign['id'].split('_'))),
                '\tmsgbox %s, MSGBOX_SIGN' % tl(sign['dialogue']), '\tend', '']
    for t in pack['trainers']:
        out += ['%s_EventScript_%s::' % (n, ''.join(p.capitalize() for p in t['id'].split('_'))),
                '\ttrainerbattle_single %s, %s, %s' % (entry['trainers'][t['id']]['const'], tl(t['intro']), tl(t['defeat'])),
                '\tmsgbox %s, MSGBOX_AUTOCLOSE' % tl(t['post']), '\tend', '']
    for key, pages in pack['dialogues'].items():
        texts.append(encode_text_block(tl(key), pages, charmap))
    return '\n'.join(out) + '\n' + '\n'.join(texts)


def event_script_label(pack, kind_id):
    return '%s_EventScript_%s' % (camel(pack), ''.join(p.capitalize() for p in kind_id.split('_')))


def map_json(pack, entry):
    m = pack['map']
    obj, bg = [], []
    for npc in pack['npcs']:
        obj.append({'graphics_id': npc['gfx'], 'x': npc['x'], 'y': npc['y'], 'elevation': 3,
                    'movement_type': npc['movement'], 'movement_range_x': 0, 'movement_range_y': 0,
                    'trainer_type': 'TRAINER_TYPE_NONE', 'trainer_sight_or_berry_tree_id': '0',
                    'script': event_script_label(pack, npc['id']), 'flag': '0'})
    for t in pack['trainers']:
        obj.append({'graphics_id': t['gfx'], 'x': t['x'], 'y': t['y'], 'elevation': 3,
                    'movement_type': t['movement'], 'movement_range_x': 0, 'movement_range_y': 0,
                    'trainer_type': 'TRAINER_TYPE_NORMAL', 'trainer_sight_or_berry_tree_id': str(t['sight']),
                    'script': event_script_label(pack, t['id']), 'flag': '0'})
    for s in pack['signs']:
        bg.append({'type': 'sign', 'x': s['x'], 'y': s['y'], 'elevation': 0,
                   'player_facing_dir': 'BG_EVENT_PLAYER_FACING_ANY', 'script': event_script_label(pack, s['id'])})
    warps = [{'x': p['x'], 'y': p['y'], 'elevation': 0, 'dest_map': p['dest_map'], 'dest_warp_id': str(p['dest_warp_id'])}
             for p in pack['warps']]
    conns = [{'map': a['map'], 'offset': a['offset'], 'direction': a['direction']} for a in pack['attach']]
    return {'id': m['id'], 'name': m['name'], 'layout': m['layout_id'], 'music': m['music'],
            'region_map_section': m['region_map_section'], 'requires_flash': m['requires_flash'],
            'weather': m['weather'], 'map_type': m['map_type'], 'allow_cycling': m['allow_cycling'],
            'allow_escaping': m['allow_escaping'], 'allow_running': m['allow_running'],
            'show_map_name': m['show_map_name'], 'battle_scene': m['battle_scene'],
            'connections': conns, 'object_events': obj, 'warp_events': warps, 'coord_events': [],
            'bg_events': bg}


def replace_block(path, begin, end, body, anchor=None, before=True):
    """Insert/replace `body` between marker lines; anchor = regex locating the insert point."""
    text = Path(path).read_text(encoding='utf-8')
    block = '%s\n%s%s\n' % (begin, body, end) if body else ''
    pat = re.compile(re.escape(begin) + r'\n.*?' + re.escape(end) + r'\n', re.S)
    if pat.search(text):
        text = pat.sub(lambda m: block, text)
    elif block:
        m = re.search(anchor, text, re.M)
        if not m:
            raise ApplyError('ancre introuvable dans %s : %s' % (path, anchor))
        pos = m.start() if before else m.end()
        text = text[:pos] + block + text[pos:]
    Path(path).write_text(text, encoding='utf-8')


def trainer_struct(t, const, charmap):
    name = ee_tree.encode_line(t['name'], charmap) + b'\xff'
    ident = 'sParty_Ee%s' % ''.join(p.capitalize() for p in (t['_pack'] + '_' + t['id']).split('_'))
    has_item = any('held_item' in mon for mon in t['party'])
    has_moves = any('moves' in mon for mon in t['party'])
    mons = ''
    for mon in t['party']:
        mons += '    {\n    .iv = %d,\n    .lvl = %d,\n    .species = %s,\n' % (
            (mon.get('iv', 0) * 255 + 30) // 31, mon['level'], mon['species'])
        if has_item:
            mons += '    .heldItem = %s,\n' % mon.get('held_item', 'ITEM_NONE')
        if has_moves:
            mons += '    .moves = {%s},\n' % ', '.join(mon['moves'])
        mons += '    },\n'
    kind = ('Item' if has_item else 'NoItem') + ('CustomMoves' if has_moves else 'DefaultMoves')
    macro = ('ITEM' if has_item else 'NO_ITEM') + ('_CUSTOM_MOVES' if has_moves else '_DEFAULT_MOVES')
    party = 'static const struct TrainerMon%s %s[] = {\n%s};\n' % (kind, ident, mons.rstrip(',\n') + '\n')
    entry = ('    [%s] =\n    {\n        .trainerClass = %s,\n        .encounterMusic_gender = %s,\n'
             '        .trainerPic = %s,\n        .trainerName = {%s},\n        .items = {},\n'
             '        .doubleBattle = FALSE,\n        .aiFlags = AI_SCRIPT_CHECK_BAD_MOVE,\n'
             '        .party = %s(%s),\n    },\n') % (
        const, t['class'], t['music'], t['pic'], ','.join('0x%02X' % b for b in name), macro, ident)
    return party, entry


def run(cmd, cwd, what):
    r = subprocess.run([str(c) for c in cmd], cwd=str(cwd), capture_output=True, text=True)
    if r.returncode != 0:
        raise ApplyError('%s a échoué (code %d) : %s' % (what, r.returncode, (r.stderr or r.stdout)[-600:]))
    return r.stdout


def apply(pack, tree, log=print, patches=None):
    if pack.get('schema') == 'ee-pack/2':
        return apply_v2(pack, tree, patches=patches)
    tree = Path(tree).resolve()
    require_copy(tree)
    rep = ee_pack.validate(pack, tree=str(tree))
    if rep.errors:
        raise ApplyError('validation échouée (%d erreur(s)) : %s' % (len(rep.errors), '; '.join(rep.errors[:5])))
    for t in pack['trainers']:
        t['_pack'] = pack['id']
    m = pack['map']
    name = m['name']
    cm = ee_tree.load_charmap(tree)
    reg = load_registry(tree)
    entry = allocate(tree, pack, reg)
    touched = []

    # layout
    ldir = tree / 'data' / 'layouts' / name
    ldir.mkdir(parents=True, exist_ok=True)
    bl = ee_pack.blocks(pack)
    (ldir / 'map.bin').write_bytes(struct.pack('<%dH' % len(bl), *bl))
    (ldir / 'border.bin').write_bytes(struct.pack('<4H', *ee_pack.border_blocks(pack)))
    layouts = jload(tree / 'data/layouts/layouts.json')
    lay = {'id': m['layout_id'], 'name': name + '_Layout', 'width': m['width'], 'height': m['height'],
           'primary_tileset': m['primary'], 'secondary_tileset': m['secondary'],
           'border_filepath': 'data/layouts/%s/border.bin' % name,
           'blockdata_filepath': 'data/layouts/%s/map.bin' % name}
    layouts['layouts'] = [e for e in layouts['layouts'] if e['id'] != lay['id']] + [lay]
    jdump(tree / 'data/layouts/layouts.json', layouts)
    touched += ['data/layouts/layouts.json', 'data/layouts/%s/' % name]

    # map
    mdir = tree / 'data' / 'maps' / name
    mdir.mkdir(parents=True, exist_ok=True)
    jdump(mdir / 'map.json', map_json(pack, entry))
    (mdir / 'scripts.inc').write_text(scripts_inc(pack, entry, cm), encoding='utf-8')
    touched.append('data/maps/%s/' % name)

    # group
    groups = jload(tree / 'data/maps/map_groups.json')
    g = groups.setdefault(m['group'], [])
    if name not in g:
        g.append(name)
    if m['group'] not in groups['group_order']:
        groups['group_order'].append(m['group'])
    if name not in groups['connections_include_order'] and pack['attach']:
        groups['connections_include_order'].append(name)
    num = g.index(name)
    entry['map_num'] = num
    jdump(tree / 'data/maps/map_groups.json', groups)
    touched.append('data/maps/map_groups.json')

    # event script include
    replace_block(tree / 'data/event_scripts.s', '\t@ ee:begin %s' % pack['id'], '\t@ ee:end %s' % pack['id'],
                  '\t.include "data/maps/%s/scripts.inc"\n' % name, anchor=r'^\t\.include "data/maps/Route101/scripts\.inc"')
    touched.append('data/event_scripts.s')

    # trainers
    ops = tree / 'include/constants/opponents.h'
    defs, parties, entries = '', '', ''
    for t in pack['trainers']:
        const = entry['trainers'][t['id']]['const']
        defs += '#define %-35s %d\n' % (const, entry['trainers'][t['id']]['value'])
        party, ent = trainer_struct(t, const, cm)
        parties += party + '\n'
        entries += ent
    b, e = '// ee:begin %s' % pack['id'], '// ee:end %s' % pack['id']
    replace_block(ops, b, e, defs, anchor=r'^// NOTE: Because each Trainer uses a flag')
    top = max([v['value'] for p in reg['packs'].values() for v in p['trainers'].values()] + [reg['trainers_base'] - 1]) + 1
    text = ops.read_text(encoding='utf-8')
    text = re.sub(r'(#define TRAINERS_COUNT\s+)\d+', lambda mm: mm.group(1) + str(top), text)
    ops.write_text(text, encoding='utf-8')
    replace_block(tree / 'src/data/trainer_parties.h', '// ee:begin %s' % pack['id'], '// ee:end %s' % pack['id'],
                  parties, anchor=r'\Z')
    replace_block(tree / 'src/data/trainers.h', '    // ee:begin %s' % pack['id'], '    // ee:end %s' % pack['id'],
                  entries, anchor=r'^\};\s*\Z')
    touched += ['include/constants/opponents.h', 'src/data/trainer_parties.h', 'src/data/trainers.h']

    # flags / vars aliases
    for kind, rel in (('flags', 'include/constants/flags.h'), ('vars', 'include/constants/vars.h')):
        body = ''.join('#define %-40s %s\n' % (v['const'], v['native']) for v in entry[kind].values())
        replace_block(tree / rel, '// ee:begin %s' % pack['id'], '// ee:end %s' % pack['id'], body, anchor=r'^#endif')
        if body:
            touched.append(rel)

    # wild encounters
    enc = pack.get('encounters', {}).get('land')
    wpath = tree / 'src/data/wild_encounters.json'
    wild = jload(wpath)
    grp = wild['wild_encounter_groups'][0]
    grp['encounters'] = [x for x in grp['encounters'] if x.get('map') != m['id']]
    if enc:
        grp['encounters'].append({'map': m['id'], 'base_label': 'gEe' + name[2:], 'land_mons': {
            'encounter_rate': enc['rate'],
            'mons': [{'min_level': x['min'], 'max_level': x['max'], 'species': x['species']} for x in enc['mons']]}})
    jdump(wpath, wild)
    touched.append('src/data/wild_encounters.json')

    # attached vanilla maps: reciprocal connection
    for a in pack['attach']:
        path, nmap = ee_tree.map_json(tree, a['map'])
        conns = [c for c in nmap.get('connections', []) if c['map'] != m['id']]
        conns.append({'map': m['id'], 'offset': -a['offset'], 'direction': ee_pack.OPPOSITE[a['direction']]})
        nmap['connections'] = conns
        jdump(path, nmap)
        touched.append(str(path.relative_to(tree)))

    # generators of the tree itself
    mj = tree / 'tools/mapjson/mapjson'
    jp = tree / 'tools/jsonproc/jsonproc'
    if not mj.exists() or not jp.exists():
        raise ApplyError('mapjson/jsonproc absents de l\'arbre (arbre non construit ?)')
    run([mj, 'layouts', 'emerald', 'data/layouts/layouts.json', 'data/layouts', 'include/constants'], tree, 'mapjson layouts')
    run([mj, 'groups', 'emerald', 'data/maps/map_groups.json', 'data/maps', 'include/constants'], tree, 'mapjson groups')
    dirs = [mdir] + [ee_tree.map_json(tree, a['map'])[0].parent for a in pack['attach']]
    for d in dirs:
        run([mj, 'map', 'emerald', d / 'map.json', 'data/layouts/layouts.json', d], tree, 'mapjson map ' + d.name)
    maps = sorted(str(p) for p in (tree / 'data/maps').glob('*/map.json'))
    run([mj, 'event_constants', 'emerald'] + maps + ['include/constants/map_event_ids.h'], tree, 'mapjson event_constants')
    run([jp, 'src/data/wild_encounters.json', 'src/data/wild_encounters.json.txt', 'src/data/wild_encounters.h'],
        tree, 'jsonproc wild_encounters')
    save_registry(tree, reg)
    applied = tree / '.ee' / 'applied.json'
    state = jload(applied) if applied.exists() else {}
    state[pack['id']] = {'map': m['id'], 'layout': m['layout_id'], 'group': m['group'], 'num': num,
                         'trainers': entry['trainers'], 'files': sorted(set(touched)),
                         'blockdata_hex': struct.pack('<%dH' % len(bl), *bl).hex(),
                         'texts': {k: ee_tree.encode_pages(v, cm).hex() for k, v in pack['dialogues'].items()}}
    jdump(applied, state)
    return state[pack['id']]


# ---------------------------------------------------------------------------
# ee-pack/2


def ensure_difficulty_patch(tree, patches):
    import ee_quest
    if ee_quest.difficulty_patch_present(tree):
        return False
    if not patches:
        raise ApplyError('le pack utilise des niveaux relatifs : patch %s absent de la copie ; relancer avec '
                         '--patches <dépôt>/patches/pokeemerald' % ee_quest.DIFFICULTY_PATCH)
    patch = Path(patches) / ee_quest.DIFFICULTY_PATCH
    run(['git', 'apply', '--whitespace=nowarn', patch], tree, 'git apply ' + patch.name)
    return True


def apply_v2(pack, tree, patches=None):
    import ee_quest
    tree = Path(tree).resolve()
    require_copy(tree)
    ee_quest.expand(pack)
    table = ee_quest.load_native_table()
    uses_relative = any(isinstance(mon.get('level'), dict) for t in ee_quest.map_ctx(pack)['trainers'].values()
                        for mon in t['party'])
    patched = ensure_difficulty_patch(tree, patches) if (uses_relative or 'difficulty' in pack) else False
    rep = ee_quest.validate(pack, tree=str(tree), table=table)
    if rep.errors:
        raise ApplyError('validation échouée (%d erreur(s)) : %s' % (len(rep.errors), '; '.join(rep.errors[:5])))
    names = ee_quest.Names(pack)
    cm = ee_tree.load_charmap(tree)
    reg = load_registry(tree)
    # logical keys: pilot range owned by one pack, global keys shared by name
    for kind in ('flags', 'vars'):
        for name, key in pack.get('state', {}).get(kind, {}).items():
            logical = int(key.split(':0x')[1], 16)
            for other, e in reg['packs'].items():
                if other == pack['id']:
                    continue
                for oname, okey in e.get('logical', {}).get(kind, {}).items():
                    if okey == key and (logical >= 0x100 or oname != name):
                        raise ApplyError('collision : %s (%s) déjà pris par le pack %s (%s)' % (key, name, other, oname))
    # trainers: one native slot each, same pool as ee-pack/1
    ctx = ee_quest.map_ctx(pack)
    shim = {'id': pack['id'], 'trainers': list(ctx['trainers'].values()), 'dialogues': pack['dialogues']}
    entry = allocate(tree, shim, reg)
    entry['logical'] = {k: dict(pack.get('state', {}).get(k, {})) for k in ('flags', 'vars')}
    consts = {tid: v['const'] for tid, v in entry['trainers'].items()}
    touched = []
    # aliases (flags.h / vars.h) inside this pack's ee block
    for kind, rel, prefix in (('flags', 'include/constants/flags.h', 'FLAG'), ('vars', 'include/constants/vars.h', 'VAR')):
        body = ''
        for name, key in pack.get('state', {}).get(kind, {}).items():
            if key == ee_quest.DIFFICULTY_KEY:
                continue    # VAR_EE_DIFFICULTY_REF comes from patch 0091
            body += '#define %-44s %s // %s\n' % ('%s_EE_%s_%s' % (prefix, pack['id'].upper(), name.upper()),
                                                  table[kind][key]['symbol'], key)
        replace_block(tree / rel, '// ee:begin %s' % pack['id'], '// ee:end %s' % pack['id'], body, anchor=r'^#endif')
        touched.append(rel)
    # trainers
    ops = tree / 'include/constants/opponents.h'
    defs = parties = entries = ''
    for tid, t in ctx['trainers'].items():
        t = dict(t, _pack=pack['id'], party=[dict(mon, level=(ee_quest.RELATIVE_LEVEL_BASE + mon['level']['ref_offset'])
                                                   if isinstance(mon['level'], dict) else mon['level'])
                                              for mon in t['party']])
        const = entry['trainers'][tid]['const']
        defs += '#define %-35s %d\n' % (const, entry['trainers'][tid]['value'])
        party, ent = trainer_struct(t, const, cm)
        parties += party + '\n'
        entries += ent
    b, e = '// ee:begin %s' % pack['id'], '// ee:end %s' % pack['id']
    replace_block(ops, b, e, defs, anchor=r'^// NOTE: Because each Trainer uses a flag')
    top = max([v['value'] for p in reg['packs'].values() for v in p['trainers'].values()] + [reg['trainers_base'] - 1]) + 1
    text = ops.read_text(encoding='utf-8')
    ops.write_text(re.sub(r'(#define TRAINERS_COUNT\s+)\d+', lambda mm: mm.group(1) + str(top), text), encoding='utf-8')
    replace_block(tree / 'src/data/trainer_parties.h', b, e, parties, anchor=r'\Z')
    replace_block(tree / 'src/data/trainers.h', '    ' + b, '    ' + e, entries, anchor=r'^\};\s*\Z')
    touched += ['include/constants/opponents.h', 'src/data/trainer_parties.h', 'src/data/trainers.h']
    # reconcile: drop this pack's hooks and connections left by an earlier version of the pack
    own_ids = {m['id'] for m in pack['maps']}
    for sc in (tree / 'data/maps').glob('*/scripts.inc'):
        if sc.parent.name.startswith('Ee'):
            continue
        txt = sc.read_text(encoding='utf-8')
        if '@ ee:hook %s ' % pack['id'] in txt:
            sc.write_text(ee_quest.unhook_pack(txt, pack['id']), encoding='utf-8')
            touched.append(str(sc.relative_to(tree)))
    for mj_path in (tree / 'data/maps').glob('*/map.json'):
        if mj_path.parent.name.startswith('Ee') or not any(i in mj_path.read_text(encoding='utf-8') for i in own_ids):
            continue
        data = jload(mj_path)
        kept = [c for c in data.get('connections') or [] if c.get('map') not in own_ids]
        if data.get('connections') and kept != data['connections']:
            data['connections'] = kept
            jdump(mj_path, data)
            touched.append(str(mj_path.relative_to(tree)))
    # adapters (vanilla maps): additive events + optional ON_TRANSITION hook
    hooks = {}
    adapter_dirs = []
    for i, ad in enumerate(pack.get('adapters', [])):
        path, data = ee_tree.map_json(tree, ad['map'])
        jdump(path, ee_quest.adapt_vanilla_map_json(data, ad, i, names))
        touched.append(str(path.relative_to(tree)))
        adapter_dirs.append(path.parent)
        if any('visible_if' in o for o in ad.get('npcs', [])):
            sc = path.parent / 'scripts.inc'
            label = names.obj_label('A%d' % i, 'hook')
            new, orig = ee_quest.hook_on_transition(sc.read_text(encoding='utf-8'), data['name'] + '_MapScripts',
                                                    label, pack['id'])
            sc.write_text(new, encoding='utf-8')
            hooks[ad['map']] = {'label': label, 'orig': orig}
            touched.append(str(sc.relative_to(tree)))
    # maps
    groups = jload(tree / 'data/maps/map_groups.json')
    layouts = jload(tree / 'data/layouts/layouts.json')
    wpath = tree / 'src/data/wild_encounters.json'
    wild = jload(wpath)
    grp = wild['wild_encounter_groups'][0]
    state = {}
    includes = ''
    mdirs = []
    for idx, m in enumerate(pack['maps']):
        name = m['name']
        mp = {'map': m}
        ldir = tree / 'data' / 'layouts' / name
        ldir.mkdir(parents=True, exist_ok=True)
        bl = ee_pack.blocks(mp)
        (ldir / 'map.bin').write_bytes(struct.pack('<%dH' % len(bl), *bl))
        (ldir / 'border.bin').write_bytes(struct.pack('<4H', *ee_pack.border_blocks(mp)))
        lay = {'id': m['layout_id'], 'name': name + '_Layout', 'width': m['width'], 'height': m['height'],
               'primary_tileset': m['primary'], 'secondary_tileset': m['secondary'],
               'border_filepath': 'data/layouts/%s/border.bin' % name,
               'blockdata_filepath': 'data/layouts/%s/map.bin' % name}
        layouts['layouts'] = [x for x in layouts['layouts'] if x.get('id') != lay['id']] + [lay]
        mdir = tree / 'data' / 'maps' / name
        mdir.mkdir(parents=True, exist_ok=True)
        mdirs.append(mdir)
        jdump(mdir / 'map.json', ee_quest.map_json_v2(pack, m, names))
        sc = ee_quest.map_scripts(pack, m, names, ctx, consts)
        if idx == 0:
            sc += '\n' + ee_quest.shared_scripts(pack, names, ctx, cm, encode_text_block, hooks)
        (mdir / 'scripts.inc').write_text(sc, encoding='utf-8')
        includes += '\t.include "data/maps/%s/scripts.inc"\n' % name
        g = groups.setdefault(m['group'], [])
        if name not in g:
            g.append(name)
        if m['group'] not in groups['group_order']:
            groups['group_order'].append(m['group'])
        if m.get('attach') and name not in groups['connections_include_order']:
            groups['connections_include_order'].append(name)
        grp['encounters'] = [x for x in grp['encounters'] if x.get('map') != m['id']]
        enc = m.get('encounters', {}).get('land')
        if enc:
            grp['encounters'].append({'map': m['id'], 'base_label': 'gEe' + name[2:], 'land_mons': {
                'encounter_rate': enc['rate'],
                'mons': [{'min_level': x['min'], 'max_level': x['max'], 'species': x['species']} for x in enc['mons']]}})
        for a in m.get('attach', []):
            path, nmap = ee_tree.map_json(tree, a['map'])
            nmap['connections'] = [c for c in nmap.get('connections', []) if c['map'] != m['id']] + [
                {'map': m['id'], 'offset': -a['offset'], 'direction': ee_pack.OPPOSITE[a['direction']]}]
            jdump(path, nmap)
            touched.append(str(path.relative_to(tree)))
            adapter_dirs.append(path.parent)
        files = ['data/layouts/%s/' % name, 'data/maps/%s/' % name, 'data/layouts/layouts.json',
                 'data/maps/map_groups.json', 'data/event_scripts.s', 'src/data/wild_encounters.json'] + touched
        texts = {}
        if idx == 0:
            for key, dlg in pack['dialogues'].items():
                pages = dlg if isinstance(dlg, list) else dlg['default']
                texts[key] = ee_tree.encode_pages(pages, cm).hex()
        state['%s:%s' % (pack['id'], name) if idx else pack['id']] = {
            'map': m['id'], 'layout': m['layout_id'], 'group': m['group'], 'num': g.index(name),
            'trainers': entry['trainers'] if idx == 0 else {}, 'files': sorted(set(files)),
            'blockdata_hex': struct.pack('<%dH' % len(bl), *bl).hex(), 'texts': texts, 'schema': 'ee-pack/2'}
    jdump(tree / 'data/layouts/layouts.json', layouts)
    jdump(tree / 'data/maps/map_groups.json', groups)
    jdump(wpath, wild)
    replace_block(tree / 'data/event_scripts.s', '\t@ ee:begin %s' % pack['id'], '\t@ ee:end %s' % pack['id'],
                  includes, anchor=r'^\t\.include "data/maps/Route101/scripts\.inc"')
    mj = tree / 'tools/mapjson/mapjson'
    jp = tree / 'tools/jsonproc/jsonproc'
    if not mj.exists() or not jp.exists():
        raise ApplyError('mapjson/jsonproc absents de l\'arbre (arbre non construit ?)')
    run([mj, 'layouts', 'emerald', 'data/layouts/layouts.json', 'data/layouts', 'include/constants'], tree, 'mapjson layouts')
    run([mj, 'groups', 'emerald', 'data/maps/map_groups.json', 'data/maps', 'include/constants'], tree, 'mapjson groups')
    for d in dict.fromkeys(mdirs + adapter_dirs):
        run([mj, 'map', 'emerald', d / 'map.json', 'data/layouts/layouts.json', d], tree, 'mapjson map ' + d.name)
    maps = sorted(str(p) for p in (tree / 'data/maps').glob('*/map.json'))
    run([mj, 'event_constants', 'emerald'] + maps + ['include/constants/map_event_ids.h'], tree, 'mapjson event_constants')
    run([jp, 'src/data/wild_encounters.json', 'src/data/wild_encounters.json.txt', 'src/data/wild_encounters.h'],
        tree, 'jsonproc wild_encounters')
    save_registry(tree, reg)
    applied = tree / '.ee' / 'applied.json'
    old = jload(applied) if applied.exists() else {}
    old = {k: v for k, v in old.items() if k != pack['id'] and not k.startswith(pack['id'] + ':')}
    old.update(state)
    jdump(applied, old)
    first = state[pack['id']]
    return dict(first, maps=[s['map'] for s in state.values()], patched=patched, hooks=hooks)
