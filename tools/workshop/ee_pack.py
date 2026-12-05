#!/usr/bin/env python3
"""Content pack: template, loading and validation (python3 stdlib only).

A pack is a directory holding pack.json (schema ee-pack/1): one new map with
its layout (ASCII rows + legend), NPCs, signs, trainers, warps, a land
encounter table and FR dialogues as pages of lines. `validate` never writes.
"""
import json
import re
import sys
from collections import deque
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import ee_tree  # noqa: E402
import ee_validate  # noqa: E402

SCHEMA = 'ee-pack/1'
ID_RE = re.compile(r'^[a-z][a-z0-9_]{1,23}$')
MAP_NAME_RE = re.compile(r'^Ee[A-Z][A-Za-z0-9]{1,30}$')
DIRS = {'up': (0, -1), 'down': (0, 1), 'left': (-1, 0), 'right': (1, 0)}
OPPOSITE = {'up': 'down', 'down': 'up', 'left': 'right', 'right': 'left'}
EXTENDED_GROUP = 'gMapGroup_Extended'
LINES_PER_PAGE = 2
FALLBACK_MAX_MAP_DATA = 10240  # include/fieldmap.h MAX_MAP_DATA_SIZE of the pinned tree


class PackError(ValueError):
    pass


def snake_upper(name):
    return re.sub(r'(?<!^)(?=[A-Z])', '_', name).upper()


def template(pack_id, width=20, height=20, attach='MAP_ROUTE101:right'):
    """A small fictional route: tree ring, grass, a tall-grass patch, 1 NPC,
    1 sign, 1 trainer and an encounter table. Tiles come from the vanilla
    General/Petalburg tilesets only (ids measured on Route 101)."""
    if not ID_RE.match(pack_id):
        raise PackError('id de pack invalide (a-z, 0-9, _ ; 2 à 24 car.) : %r' % pack_id)
    if width < 12 or height < 10:
        raise PackError('gabarit : au moins 12 x 10')
    camel = ''.join(p.capitalize() for p in pack_id.split('_'))
    name = 'Ee' + camel
    amap, _, side = attach.partition(':')
    side = side or 'right'
    if side not in DIRS:
        raise PackError('direction inconnue : %s' % side)
    # neighbour is on `side` of the NEW map, so the entrance is on that edge
    rows = []
    mid = height // 2
    for y in range(height):
        row = []
        for x in range(width):
            edge = x in (0, width - 1) or y in (0, height - 1)
            gate = {'left': x == 0, 'right': x == width - 1, 'up': y == 0, 'down': y == height - 1}[side]
            lane = abs((y if side in ('left', 'right') else x) - (mid if side in ('left', 'right') else width // 2)) <= 1
            if edge and not (gate and lane):
                row.append('T')
            elif width // 2 - 3 <= x <= width // 2 + 2 and mid - 4 <= y <= mid - 1:
                row.append('g')
            else:
                row.append('.')
        rows.append(''.join(row))
    # tree glyphs are 2x2 in the art; the template uses the single tree
    # metatile pair 0x1d4/0x1d5 + 0x1dc/0x1dd keyed by position parity
    legend = {'.': {'name': 'herbe', 'metatile': 1, 'collision': 0, 'elevation': 3},
              'g': {'name': 'hautes herbes', 'metatile': 13, 'collision': 0, 'elevation': 3, 'grass': True},
              'T': {'name': 'arbre', 'metatile': 468, 'collision': 1, 'elevation': 0, 'tree': True}}
    cx, cy = width // 2, mid
    return {
        'schema': SCHEMA,
        'id': pack_id,
        'title_fr': 'Route fictive %s' % camel,
        'map': {
            'name': name, 'id': 'MAP_' + snake_upper(name), 'group': EXTENDED_GROUP, 'num': 0,
            'layout_id': 'LAYOUT_' + snake_upper(name),
            'primary': 'gTileset_General', 'secondary': 'gTileset_Petalburg',
            'music': 'MUS_ROUTE101', 'weather': 'WEATHER_SUNNY', 'map_type': 'MAP_TYPE_ROUTE',
            'region_map_section': 'MAPSEC_ROUTE_101', 'battle_scene': 'MAP_BATTLE_SCENE_NORMAL',
            'requires_flash': False, 'allow_cycling': True, 'allow_escaping': False,
            'allow_running': True, 'show_map_name': True,
            'width': width, 'height': height, 'border': [468, 469, 476, 477],
            'legend': legend, 'rows': rows},
        'attach': [{'map': amap, 'direction': side, 'offset': 0}],
        'npcs': [{'id': 'guide', 'gfx': 'OBJ_EVENT_GFX_BOY_1', 'x': cx - 4, 'y': cy + 2,
                  'movement': 'MOVEMENT_TYPE_LOOK_AROUND', 'dialogue': 'guide'}],
        'signs': [{'id': 'panneau', 'x': cx - 6, 'y': cy - 1, 'dialogue': 'panneau'}],
        'trainers': [{'id': 'gamin', 'name': 'GAMIN', 'class': 'TRAINER_CLASS_YOUNGSTER',
                      'pic': 'TRAINER_PIC_YOUNGSTER', 'music': 'TRAINER_ENCOUNTER_MUSIC_MALE',
                      'gfx': 'OBJ_EVENT_GFX_YOUNGSTER', 'x': cx + 4, 'y': cy + 3, 'sight': 3,
                      'movement': 'MOVEMENT_TYPE_FACE_LEFT',
                      'party': [{'species': 'SPECIES_POOCHYENA', 'level': 4},
                                {'species': 'SPECIES_WURMPLE', 'level': 4}],
                      'intro': 'gamin_intro', 'defeat': 'gamin_defeat', 'post': 'gamin_post'}],
        'warps': [],
        'encounters': {'land': {'rate': 20, 'mons': (
            [{'species': 'SPECIES_ZIGZAGOON', 'min': 3, 'max': 4}] * 4 +
            [{'species': 'SPECIES_WURMPLE', 'min': 3, 'max': 4}] * 4 +
            [{'species': 'SPECIES_POOCHYENA', 'min': 3, 'max': 4}] * 2 +
            [{'species': 'SPECIES_ZIGZAGOON', 'min': 4, 'max': 5}] * 2)}},
        'dialogues': {
            'guide': [["Cette route est toute neuve,", "personne ne la connaît encore."],
                      ["Prends garde aux hautes herbes", "au centre du chemin !"]],
            'panneau': [["ROUTE FICTIVE", "Vers l'ouest : ROUTE 101"]],
            'gamin_intro': [["Hé ! Ton regard a croisé", "le mien : on se bat !"]],
            'gamin_defeat': [["Aïe ! Ma tactique", "s'est envolée..."]],
            'gamin_post': [["Mes POKéMON se reposent", "déjà. Pas toi ?"]]},
        'acts': {'I': {'open': True}, 'II': {'open': True}, 'III': {'open': True}},
    }


def load(path):
    path = Path(path)
    if path.is_dir():
        path = path / 'pack.json'
    try:
        return json.loads(path.read_text(encoding='utf-8'), object_pairs_hook=ee_validate.pairs_unique)
    except (OSError, ValueError) as exc:
        raise PackError('lecture de %s : %s' % (path, exc))


def dumps(pack):
    return json.dumps(pack, ensure_ascii=False, indent=2) + '\n'


class Report:
    def __init__(self):
        self.errors, self.warnings, self.checks = [], [], []

    def err(self, msg):
        self.errors.append(msg)

    def warn(self, msg):
        self.warnings.append(msg)

    def ok(self, msg):
        self.checks.append(msg)


def block(pack, ch):
    e = pack['map']['legend'][ch]
    return e['metatile'] | (e['collision'] << 10) | (e['elevation'] << 12)


def blocks(pack):
    m = pack['map']
    return [block(pack, ch) for row in m['rows'] for ch in row]


def border_blocks(pack):
    # border.bin: 4 u16 = metatile id only, collision 0, elevation 0 (as vanilla)
    return list(pack['map']['border'])


def walkable_grid(pack):
    m = pack['map']
    return [[m['legend'][ch]['collision'] == 0 for ch in row] for row in m['rows']]


def entry_tiles(pack, neighbour_edges):
    """Tiles where the player arrives from an attached map (or warp arrival)."""
    return neighbour_edges


def _check_int(rep, value, lo, hi, where):
    if type(value) is not int or not lo <= value <= hi:
        rep.err('%s : entier dans [%d, %d] attendu' % (where, lo, hi))
        return False
    return True


def neighbour_open_edge(pack, att, tree):
    """Shared walkable tiles (new-map coords) between the pack and a vanilla neighbour."""
    m = pack['map']
    path, nmap = ee_tree.map_json(tree, att['map'])
    nw, nh, nblocks = ee_tree.layout_blocks(tree, nmap['layout'])
    side, off = att['direction'], att['offset']
    w, h = m['width'], m['height']
    grid = walkable_grid(pack)
    shared = []
    # `side` is where the neighbour lies relative to the new map; offset moves
    # the neighbour's origin along the shared edge (mapjson convention: the
    # neighbour's coordinate = new coordinate - offset)
    if side in ('left', 'right'):
        nx = nw - 1 if side == 'left' else 0
        x = 0 if side == 'left' else w - 1
        for y in range(h):
            ny = y - off
            if 0 <= ny < nh and grid[y][x] and (nblocks[ny * nw + nx] >> 10) & 3 == 0:
                shared.append((x, y))
    else:
        ny = nh - 1 if side == 'up' else 0
        y = 0 if side == 'up' else h - 1
        for x in range(w):
            nx = x - off
            if 0 <= nx < nw and grid[y][x] and (nblocks[ny * nw + nx] >> 10) & 3 == 0:
                shared.append((x, y))
    return shared


def reachability(pack, entries, exits):
    """Directed tile graph: BFS from entries, then reverse BFS from exits.

    A tile with legend `ledge: <dir>` can only be entered moving in <dir>.
    Returns (reached, can_leave).
    """
    m = pack['map']
    w, h = m['width'], m['height']
    leg = m['legend']
    rows = m['rows']

    def passable(x, y):
        return 0 <= x < w and 0 <= y < h and leg[rows[y][x]]['collision'] == 0

    def step_ok(x, y, d):
        nx, ny = x + DIRS[d][0], y + DIRS[d][1]
        if not passable(nx, ny):
            return None
        ledge = leg[rows[ny][nx]].get('ledge')
        if ledge and ledge != d:
            return None
        return nx, ny

    fwd = {}
    for y in range(h):
        for x in range(w):
            if passable(x, y):
                fwd[(x, y)] = [t for t in (step_ok(x, y, d) for d in DIRS) if t]
    rev = {k: [] for k in fwd}
    for a, ts in fwd.items():
        for t in ts:
            rev[t].append(a)

    def bfs(start, graph):
        seen = set(s for s in start if s in graph)
        q = deque(seen)
        while q:
            for t in graph[q.popleft()]:
                if t not in seen:
                    seen.add(t)
                    q.append(t)
        return seen
    return bfs(entries, fwd), bfs(exits, rev)


def adjacent_walkable(x, y, w, h, grid):
    return [(x + dx, y + dy) for dx, dy in DIRS.values()
            if 0 <= x + dx < w and 0 <= y + dy < h and grid[y + dy][x + dx]]


def manifest_for_graph(pack, registry_ids):
    """Build the schema-1 manifest ee_validate checks (acts I/II/III graph)."""
    m = pack['map']
    neighbours = [a['map'] for a in pack['attach']]
    ids = [m['id']] + [n for n in neighbours if n != m['id']]
    maps = [{'id': i, 'group': 1000, 'num': n} for n, i in enumerate(dict.fromkeys(ids))]
    acts = {}
    for act in ('I', 'II', 'III'):
        state = pack['acts'][act]
        arcs = []
        if state['open']:
            for n in neighbours:
                arcs += [{'from': n, 'to': m['id']}, {'from': m['id'], 'to': n}]
        start = neighbours[0] if neighbours else m['id']
        acts[act] = {'start': start, 'safe': [start],
                     'goals': [m['id']] if state['open'] else [start], 'connections': arcs}
    reg = registry_ids or {'flags': [1000000], 'vars': [1100000], 'trainers': [1200000], 'texts': [1300000]}
    for k, base in (('flags', 1000000), ('vars', 1100000), ('trainers', 1200000), ('texts', 1300000)):
        reg.setdefault(k, [base])
    return {'schema': 1, 'registry': reg, 'maps': maps, 'acts': acts}


def check_trainer_options(mon, rep, where, tree=None):
    """Reject options that would otherwise be silently dropped by generation."""
    if 'iv' in mon and (type(mon['iv']) is not int or not 0 <= mon['iv'] <= 31):
        rep.err('%s : iv doit être un entier uniforme de 0 à 31' % where)
    if 'held_item' in mon:
        item = mon['held_item']
        if not isinstance(item, str) or not re.fullmatch(r'ITEM_[A-Z0-9_]+', item):
            rep.err('%s : held_item doit être une constante ITEM_*' % where)
        elif not tree:
            rep.err('%s : held_item exige --tree pour vérifier la constante' % where)
        elif not (Path(tree) / 'include/constants/items.h').is_file():
            rep.err('%s : fichier include/constants/items.h introuvable' % where)
        elif item not in ee_tree.defined_names(tree, 'include/constants/items.h'):
            rep.err('%s : objet inconnu %s' % (where, item))
    if 'moves' in mon:
        moves = mon['moves']
        if not isinstance(moves, list) or not 1 <= len(moves) <= 4:
            rep.err('%s : moves doit contenir 1 à 4 attaques' % where)
        else:
            known = set(json.loads((HERE / 'data/moves_gen3.json').read_text(encoding='utf-8'))['moves'])
            for move in moves:
                if not isinstance(move, str) or move not in known:
                    rep.err('%s : attaque inconnue %r' % (where, move))
    for key in ('ability', 'nature'):
        if key in mon:
            rep.err('%s : %s non pris en charge ; génération refusée' % (where, key))


def check_party_moves(t, rep):
    party = t['party']
    if any('moves' in mon for mon in party) and any('moves' not in mon for mon in party):
        rep.err('trainer %s : moves doit être déclaré pour chaque Pokémon de l’équipe' % t['id'])


def validate(pack, tree=None, registry_ids=None):
    if isinstance(pack, dict) and pack.get('schema') == 'ee-pack/2':
        import ee_quest  # noqa: E402  (ee-pack/2 lives in its own module; ee-pack/1 below is unchanged)
        return ee_quest.validate(pack, tree=tree)
    rep = Report()
    err = rep.err
    try:
        _validate(pack, tree, registry_ids, rep)
    except (KeyError, TypeError, AttributeError) as exc:
        err('structure invalide : %s %s' % (type(exc).__name__, exc))
    return rep


def _validate(pack, tree, registry_ids, rep):
    err, ok, warn = rep.err, rep.ok, rep.warn
    if pack.get('schema') != SCHEMA:
        err('schema : %s attendu' % SCHEMA)
        return
    if 'usage_warning' in pack:
        if isinstance(pack['usage_warning'], str) and pack['usage_warning'].strip():
            warn(pack['usage_warning'])
        else:
            err('usage_warning : texte non vide attendu')
    if not ID_RE.match(str(pack.get('id', ''))):
        err('id : a-z0-9_, 2 à 24 caractères')
    m = pack['map']
    if not MAP_NAME_RE.match(m['name']):
        err('map.name : préfixe Ee + CamelCase (ex. EeAube)')
    if m['id'] != 'MAP_' + snake_upper(m['name']):
        err('map.id doit être MAP_ + nom en MAJUSCULES_SNAKE : %s' % ('MAP_' + snake_upper(m['name'])))
    if m['layout_id'] != 'LAYOUT_' + snake_upper(m['name']):
        err('map.layout_id doit être LAYOUT_ + nom MAJUSCULES_SNAKE')
    if m['group'] != EXTENDED_GROUP:
        err('map.group : le groupe réservé %s est obligatoire' % EXTENDED_GROUP)
    _check_int(rep, m['num'], 0, 255, 'map.num')
    w, h = m['width'], m['height']
    _check_int(rep, w, 1, 255, 'map.width')
    _check_int(rep, h, 1, 255, 'map.height')
    cap = FALLBACK_MAX_MAP_DATA
    if tree:
        cap = ee_tree.define_int(tree, 'include/fieldmap.h', 'MAX_MAP_DATA_SIZE')
        ok('MAX_MAP_DATA_SIZE=%d lu dans l\'arbre' % cap)
    else:
        warn('MAX_MAP_DATA_SIZE non lu (pas d\'arbre) : %d supposé' % cap)
    if (w + 15) * (h + 14) > cap:
        err('carte trop grande : (w+15)*(h+14)=%d > %d' % ((w + 15) * (h + 14), cap))
    rows, legend = m['rows'], m['legend']
    if len(rows) != h or any(len(r) != w for r in rows):
        err('rows : %d lignes de %d caractères attendues' % (h, w))
        return
    for ch, e in legend.items():
        if len(ch) != 1:
            err('legend : clé d\'un seul caractère : %r' % ch)
        _check_int(rep, e.get('metatile'), 0, 0x3FF, 'legend[%s].metatile' % ch)
        _check_int(rep, e.get('collision'), 0, 3, 'legend[%s].collision' % ch)
        _check_int(rep, e.get('elevation'), 0, 15, 'legend[%s].elevation' % ch)
        if e.get('ledge') not in (None, 'up', 'down', 'left', 'right'):
            err('legend[%s].ledge : up/down/left/right' % ch)
    unknown = {c for r in rows for c in r} - set(legend)
    if unknown:
        err('rows : caractères absents de legend : %s' % ''.join(sorted(unknown)))
        return
    if len(m['border']) != 4 or any(type(v) is not int or not 0 <= v < 0x400 for v in m['border']):
        err('map.border : 4 metatiles (0-1023)')
    ok('layout %dx%d, %d tuiles légendées' % (w, h, w * h))
    grid = walkable_grid(pack)

    # ids and ownership
    names = []
    taken = {}
    ents = ([('npc', n) for n in pack['npcs']] + [('sign', s) for s in pack['signs']] +
            [('trainer', t) for t in pack['trainers']] + [('warp', p) for p in pack['warps']])
    for kind, e in ents:
        x, y = e.get('x'), e.get('y')
        if not (_check_int(rep, x, 0, w - 1, kind + '.x') and _check_int(rep, y, 0, h - 1, kind + '.y')):
            continue
        ident = e.get('id') or 'warp%d_%d' % (x, y)
        if kind != 'warp':
            if not ID_RE.match(ident):
                err('%s.id invalide : %r' % (kind, ident))
            names.append(ident)
        if (x, y) in taken:
            err('%s %s : tuile (%d,%d) déjà prise par %s' % (kind, ident, x, y, taken[(x, y)]))
        taken[(x, y)] = '%s:%s' % (kind, ident)
        if kind in ('npc', 'trainer') and not grid[y][x]:
            err('%s %s : posé sur une tuile bloquante (%d,%d)' % (kind, ident, x, y))
    if len(names) != len(set(names)):
        err('ids npc/sign/trainer dupliqués')
    text_ids = set(pack['dialogues'])
    for kind, e in ents:
        for field in ('dialogue', 'intro', 'defeat', 'post'):
            if field in e and e[field] not in text_ids:
                err('%s %s : dialogue inconnu %s' % (kind, e.get('id'), e[field]))
    used = {e[f] for kind, e in ents for f in ('dialogue', 'intro', 'defeat', 'post') if f in e}
    for unused in sorted(text_ids - used):
        warn('dialogue non référencé : %s' % unused)

    # act flags
    for act in ('I', 'II', 'III'):
        st = pack['acts'].get(act)
        if not isinstance(st, dict) or type(st.get('open')) is not bool:
            err('acts.%s.open : booléen attendu' % act)
        elif not st['open']:
            err('acts.%s.open=false : le verrouillage par acte n\'est pas implémenté' % act)

    # trainers
    consts = ee_tree.all_constants(tree) if tree else None
    if not tree:
        warn('constantes (espèces, GFX, classes, MAPSEC...) non vérifiées : pas d\'arbre')

    def need(name, what):
        if consts is not None and name not in consts and not _in_other_headers(tree, name):
            err('%s inconnu dans l\'arbre : %s' % (what, name))
    for t in pack['trainers']:
        check_party_moves(t, rep)
        if not 1 <= len(t['party']) <= 6:
            err('trainer %s : 1 à 6 Pokémon' % t['id'])
        for mon in t['party']:
            check_trainer_options(mon, rep, 'trainer %s' % t['id'], tree)
            _check_int(rep, mon.get('level'), 1, 100, 'trainer %s niveau' % t['id'])
            need(mon['species'], 'espèce')
        need(t['class'], 'classe')
        need(t['pic'], 'image')
        need(t['gfx'], 'sprite')
        _check_int(rep, t['sight'], 1, 8, 'trainer %s sight' % t['id'])
        if not re.fullmatch(r'[A-Z .\'-]{1,10}', t['name']):
            err('trainer %s : nom 1 à 10 caractères MAJUSCULES' % t['id'])
    for n in pack['npcs']:
        need(n['gfx'], 'sprite')
    need(m['music'], 'musique')
    need(m['region_map_section'], 'section de carte')
    need(m['weather'], 'météo')
    need(m['map_type'], 'type de carte')
    for p in pack['warps']:
        need(p.get('dest_map', ''), 'destination de warp')

    # encounters
    enc = pack.get('encounters', {}).get('land')
    if enc:
        mons = enc['mons']
        if len(mons) != 12:
            err('encounters.land : exactement 12 emplacements (taux vanilla 20,20,10,10,10,10,5,5,4,4,1,1)')
        _check_int(rep, enc['rate'], 1, 100, 'encounters.land.rate')
        for i, mon in enumerate(mons):
            need(mon['species'], 'espèce rencontre')
            if not (_check_int(rep, mon['min'], 1, 100, 'rencontre %d min' % i) and
                    _check_int(rep, mon['max'], 1, 100, 'rencontre %d max' % i) and mon['min'] <= mon['max']):
                err('rencontre %d : niveaux min<=max dans 1-100' % i)
        if not any(legend[c].get('grass') for r in rows for c in r):
            err('encounters.land défini mais aucune tuile "grass" dans la légende utilisée')
        ok('table de rencontres : 12 emplacements')

    # text
    check_texts(pack, tree, rep)

    # attach + tile level reachability
    entries = []
    for att in pack['attach']:
        if att['direction'] not in DIRS:
            err('attach.direction inconnue : %s' % att['direction'])
            continue
        _check_int(rep, att['offset'], -64, 64, 'attach.offset')
        if tree:
            shared = neighbour_open_edge(pack, att, tree)
            if not shared:
                err('attach %s : aucune tuile franchissable commune sur l\'arête (connexion inutilisable)' % att['map'])
            entries += shared
            ok('attach %s : %d tuile(s) d\'arête communes' % (att['map'], len(shared)))
        else:
            side = att['direction']
            edge = [(x, y) for y in range(h) for x in range(w) if grid[y][x] and
                    ((side == 'left' and x == 0) or (side == 'right' and x == w - 1) or
                     (side == 'up' and y == 0) or (side == 'down' and y == h - 1))]
            entries += edge
            warn('attach %s : arête voisine non lue (pas d\'arbre), arête locale utilisée' % att['map'])
    exits = list(entries) + [(p['x'], p['y']) for p in pack['warps'] if grid[p['y']][p['x']]]
    if not entries:
        err('aucune entrée dans la carte : ajouter attach ou warps')
    else:
        reached, can_leave = reachability(pack, entries, exits)
        for kind, e in ents:
            tgt = (e['x'], e['y'])
            if kind == 'warp':
                if tgt not in reached:
                    err('warp (%d,%d) inaccessible depuis les entrées' % tgt)
                continue
            if not any(a in reached for a in adjacent_walkable(e['x'], e['y'], w, h, grid)) and tgt not in reached:
                err('%s %s inaccessible depuis les entrées' % (kind, e['id']))
        stuck = reached - can_leave
        if stuck:
            err('softlock possible : %d tuile(s) atteignables sans retour vers une sortie (ex. %s)' %
                (len(stuck), sorted(stuck)[0]))
        ok('accessibilité tuile par tuile : %d tuiles atteintes, %d avec retour' % (len(reached), len(can_leave)))
        if enc:
            gr = [(x, y) for y in range(h) for x in range(w) if legend[rows[y][x]].get('grass')]
            if not any(g in reached for g in gr):
                err('hautes herbes inaccessibles : table de rencontres inutilisable')
    try:
        ee_validate.validate(manifest_for_graph(pack, registry_ids))
        ok('graphe d\'actes I/II/III (ee_validate)')
    except ee_validate.Invalid as exc:
        err('graphe d\'actes : %s' % exc)


_HEADER_CACHE = {}


def _in_other_headers(tree, name):
    """Constants declared outside include/constants (enums, MAP_ ids)."""
    if tree not in _HEADER_CACHE:
        names = set()
        for rel in ('include/constants/map_groups.h', 'include/constants/species.h', 'include/constants/trainers.h',
                    'include/constants/event_objects.h', 'include/constants/region_map_sections.h',
                    'include/constants/songs.h', 'include/constants/weather.h', 'include/global.fieldmap.h'):
            p = Path(tree) / rel
            if p.exists():
                names.update(re.findall(r'^\s*#\s*define\s+(\w+)', ee_tree.read_text(p), re.M))
        # enum members (e.g. OBJ_EVENT_GFX_*, MAP_TYPE_*)
        for p in (Path(tree) / 'include').rglob('*.h'):
            names.update(re.findall(r'^\s*([A-Z][A-Z0-9_]{3,}),?\s*(?://.*)?$', ee_tree.read_text(p), re.M))
        _HEADER_CACHE[tree] = names
    return name in _HEADER_CACHE[tree]


def check_texts(pack, tree, rep):
    cm = widths = None
    limit = None
    lines = LINES_PER_PAGE
    if tree:
        cm = ee_tree.load_charmap(tree)
        widths = ee_tree.glyph_widths(tree)
        limit, lines = ee_tree.message_window(tree)
        vmax, count = ee_tree.vanilla_text_lines(tree, widths)
        rep.ok('texte : fenêtre de message %d px x %d lignes (src/menu.c) ; contrôle : plus longue ligne vanilla '
               'mesurée %d px sur %d chaînes' % (limit, lines, vmax, count))
        if vmax > limit:
            rep.warn('plus longue ligne vanilla (%d px) > fenêtre (%d px) : mesure à revoir' % (vmax, limit))
    else:
        rep.warn('longueur des textes NOT MEASURED (pas d\'arbre)')
    for key, pages in pack['dialogues'].items():
        if not isinstance(pages, list) or not pages:
            rep.err('dialogue %s : liste de pages non vide attendue' % key)
            continue
        for pi, page in enumerate(pages):
            if not isinstance(page, list) or not 1 <= len(page) <= lines:
                rep.err('dialogue %s page %d : 1 à %d lignes' % (key, pi + 1, lines))
                continue
            for line in page:
                if not isinstance(line, str):
                    rep.err('dialogue %s : ligne non textuelle' % key)
                    continue
                if cm is None:
                    continue
                try:
                    wpx = ee_tree.line_width(line, cm, widths)
                except ee_tree.TreeError as exc:
                    rep.err('dialogue %s : %s' % (key, exc))
                    continue
                if wpx > limit:
                    rep.err('dialogue %s page %d : ligne %r = %d px > %d px' % (key, pi + 1, line, wpx, limit))
