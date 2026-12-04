#!/usr/bin/env python3
"""Contrat géométrique et exploration des scripts Anse, sans assets moteur.

La visée contrôle la composition en vue du dessus. Elle ne simule ni la
projection voxel ni l'occultation des sprites du moteur.
"""
import copy
import json
import sys
from collections import deque
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
WORKSHOP = HERE.parents[2]
sys.path.insert(0, str(WORKSHOP))
import ee_quest  # noqa: E402

VIEWS = ((5, 6), (6, 6))
BEACON = ((7, 8), (7, 7), (7, 6))
POINT = (9, 6)
POINT_TILES = {POINT: 'P'}
SUMMIT = (12, 6)
SUMMIT_TILES = {(x, y): ch for y, row in enumerate(('LRU', 'lru', 'bcd'), 6)
                for x, ch in enumerate(row, 11)}
TREE_IDS = dict(zip('ABCDEFGHIJ', (468, 469, 476, 477, 470, 471, 484, 485, 486, 487)))
# Coins de sable NO, NE, SO, SE. Les autres coins dessinent la mer.
# Famille General : bords 283–301, raccords rentrants 317/318/325/326.
SHORE = {'{': (283, 8), '^': (284, 12), '}': (285, 4),
         '<': (291, 10), '>': (293, 5), 'w': (299, 2),
         'e': (300, 3), 'j': (301, 1), '%': (317, 14),
         '&': (318, 13), 'q': (325, 11), 'Q': (326, 7)}
SEA_ROCKS = {'(': 336, ')': 337, '[': 344, ']': 345}
SLOPE = ((18, 13), (19, 13))
WALL_STEPS = ((14, 4), (15, 9))
PALIER = ((15, 3), (18, 12), (23, 11))
FLAGS = ('cap_alignment', 'cap_base')
POSITION = 'balise_position'


def line_cells(start, end):
    """Cases touchées par le segment entre centres, calcul rationnel exact."""
    cells = set()
    for x in range(min(start[0], end[0]), max(start[0], end[0]) + 1):
        for y in range(min(start[1], end[1]), max(start[1], end[1]) + 1):
            low, high = Fraction(0), Fraction(1)
            for a, b, cell in zip(start, end, (x, y)):
                if a == b:
                    if not cell - Fraction(1, 2) <= a <= cell + Fraction(1, 2):
                        high = -1
                        break
                else:
                    t = sorted(((cell - Fraction(1, 2) - a) / (b - a),
                                (cell + Fraction(1, 2) - a) / (b - a)))
                    low, high = max(low, t[0]), min(high, t[1])
            if low <= high:
                cells.add((x, y))
    return cells


def aligned(view, *points):
    """Même rayon et ordre proche → lointain, sans tolérance flottante."""
    dx, dy = points[-1][0] - view[0], points[-1][1] - view[1]
    distances = []
    for x, y in points:
        vx, vy = x - view[0], y - view[1]
        if vx * dy != vy * dx or vx * dx + vy * dy <= 0:
            return False
        distances.append(vx * vx + vy * vy)
    return all(a < b for a, b in zip(distances, distances[1:]))


def scene(pack, state):
    """Reconstitue les métatuiles comme au chargement natif de la carte."""
    m = copy.deepcopy(pack['maps'][0])
    rows = [list(row) for row in m['rows']]
    names = ee_quest.Names(pack)
    for rule in m.get('tile_rules', []):
        if ee_quest.eval_cond(rule['if'], state, names):
            for x, y, tile in rule['set']:
                rows[y][x] = tile
    m['rows'] = [''.join(row) for row in rows]
    return m


def sight_clear(m, view):
    # Les silhouettes à aligner sont les cibles, les autres obstacles sont exclus.
    targets = set(SUMMIT_TILES) | set(POINT_TILES)
    targets.update((x, y) for x, y in BEACON if m['rows'][y][x] == 'S')
    ray = line_cells(view, SUMMIT)
    actors = {(o['x'], o['y']) for o in m.get('npcs', [])}
    if actors & ray:
        return False
    for x, y in ray - targets - {view}:
        if m['legend'][m['rows'][y][x]]['collision']:
            return False
    return True


def routes(m):
    """Accessibilité avec élévations et PNJ fixes considérés bloquants."""
    occupied = copy.deepcopy(m)
    occupied['legend']['#'] = {'metatile': 1, 'collision': 1, 'elevation': 0}
    rows = [list(row) for row in occupied['rows']]
    for o in m['npcs']:
        rows[o['y']][o['x']] = '#'
    occupied['rows'] = [''.join(row) for row in rows]
    return ee_quest.reach_z(occupied, [tuple(m['access']['inside'])])


def observe(pack, state, event):
    names = ee_quest.Names(pack)
    if 'if' not in event or ee_quest.eval_cond(event['if'], state, names):
        return ee_quest.run(event['script'], state, pack, names)
    return [state.copy()]


def check_trees(m):
    errors, covered = [], set()
    rows, legend = m['rows'], m['legend']

    def at(x, y):
        return rows[y][x] if 0 <= x < m['width'] and 0 <= y < m['height'] else None

    for y, row in enumerate(rows):
        for x, ch in enumerate(row):
            if ch not in 'AE':
                continue
            left = at(x - 1, y) not in TREE_IDS
            right = at(x + 2, y) not in TREE_IDS
            top = ('E' if left else 'A') + ('F' if right else 'B')
            below = [at(x + dx, y + 2) in TREE_IDS for dx in (0, 1)]
            root = ('I' if left else 'G') + ('J' if right else 'H')
            bottom = 'CD' if all(below) else root
            if (at(x, y) != top[0] or at(x+1, y) != top[1] or
                    at(x, y+1) != bottom[0] or at(x+1, y+1) != bottom[1] or
                    any(below) != all(below)):
                errors.append('arbre incomplet ou raccord incohérent en (%d,%d)' % (x, y))
            if not any(below):
                for dx in (0, 1):
                    floor = legend.get(at(x + dx, y + 2), {})
                    if floor.get('metatile') not in (1, 4, 13) or floor.get('elevation') != 4:
                        errors.append('fond de racine sans herbe en (%d,%d)' % (x + dx, y + 1))
            covered.update((x + dx, y + dy) for dx in (0, 1) for dy in (0, 1))
    for y, row in enumerate(rows):
        for x, ch in enumerate(row):
            if ch in TREE_IDS and (x, y) not in covered:
                errors.append('arbre incomplet en (%d,%d)' % (x, y))
    for ch, mt in TREE_IDS.items():
        if legend.get(ch, {}).get('metatile') != mt:
            errors.append('métatuile arbre incorrecte : ' + ch)
    # Des clairières séparent les bosquets. Une bande unique en grille échoue.
    trees = {(x, y) for y, row in enumerate(rows) for x, ch in enumerate(row)
             if ch in TREE_IDS}
    groups = []
    while trees:
        group, pending = set(), [trees.pop()]
        while pending:
            x, y = pending.pop()
            group.add((x, y))
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                cell = (x + dx, y + dy)
                if cell in trees:
                    trees.remove(cell)
                    pending.append(cell)
        groups.append(group)
    if len(groups) < 3:
        errors.append('lisière uniforme : bosquets séparés manquants')
    return errors


def check_terrain(m):
    errors = []
    rows = m['rows']

    def at(x, y):
        return rows[y][x] if 0 <= x < m['width'] and 0 <= y < m['height'] else None

    expected = {'t': 175, 'T': 207, '~': 368, 'o': 226, 'n': 281,
                'v': 136, 'k': 144, 'K': 137, '.': 1, ',': 13,
                **SEA_ROCKS, **{ch: mt for ch, (mt, _) in SHORE.items()}}
    for ch, mt in expected.items():
        if m['legend'].get(ch, {}).get('metatile') != mt:
            errors.append('métatuile de terrain incorrecte : ' + ch)

    def corners(ch):
        if ch == '~' or ch in SEA_ROCKS:
            return 0
        return SHORE[ch][1] if ch in SHORE else 15

    for y, row in enumerate(rows):
        for x, ch in enumerate(row):
            # Deux cellules voisines doivent partager leurs coins de sable.
            bits = corners(ch)
            for dx, dy, pairs in ((1, 0, ((1, 0), (3, 2))),
                                  (0, 1, ((2, 0), (3, 1)))):
                other = at(x + dx, y + dy)
                if other is not None and any(((bits >> a) & 1) != ((corners(other) >> b) & 1)
                                             for a, b in pairs):
                    errors.append('raccord sable/mer incohérent en (%d,%d)' % (x, y))
            if ch in SHORE or ch == '~':
                tile = m['legend'][ch]
                if tile['elevation'] != 1 or tile['collision'] != 1:
                    errors.append('frange marine traversable à pied en (%d,%d)' % (x, y))
            if ch in SEA_ROCKS:
                dx, dy = {'(': (0,0), ')': (-1,0), '[': (0,-1), ']': (-1,-1)}[ch]
                if any(at(x+dx+ox, y+dy+oy) != glyph for ox,oy,glyph in
                       ((0,0,'('),(1,0,')'),(0,1,'['),(1,1,']'))):
                    errors.append('rocher marin incomplet en (%d,%d)' % (x,y))
    # Le rocher terrestre doit rester entouré de sable, avec son fond natif.
    x, y = POINT
    if any(at(x + dx, y + dy) != 's' for dx, dy in ((1,0),(-1,0),(0,1),(0,-1))):
        errors.append('pointe terrestre sans raccord de sable')
    for (x, y), ch in zip(SLOPE, ('t', 'T')):
        if at(x,y) != ch or at(x,y-1) != 'h' or at(x,y+1) != 's':
            errors.append('pente sans raccord sable/palier')
    for x, y in WALL_STEPS:
        if (at(x,y), at(x+1,y), at(x,y-1), at(x+1,y+1)) != ('k','K','v','v'):
            errors.append('décrochement de falaise incomplet en (%d,%d)' % (x, y))
    # Le profil bas de la terre comporte deux avancées séparées par une crique.
    depths = [max((y for y, row in enumerate(rows) if corners(row[x])), default=-1)
              for x in range(4, m['width'])]
    profile = [depth for i, depth in enumerate(depths) if i == 0 or depth != depths[i-1]]
    peaks = sum(a < b > c for a, b, c in zip(profile, profile[1:], profile[2:]))
    if peaks < 2:
        errors.append('côte uniforme : avancées et criques manquantes')
    return errors


def check(pack):
    errors = list(ee_quest.validate(pack).errors)
    if errors:
        return errors
    m, names = pack['maps'][0], ee_quest.Names(pack)
    reserved = {'flags': dict(zip(FLAGS, ('flag:0x0110', 'flag:0x0111'))),
                'vars': {POSITION: 'var:0x0102'}}
    if pack['state'] != reserved:
        return ['état réservé inattendu']
    errors.extend(check_trees(m))
    errors.extend(check_terrain(m))
    expected = {**SUMMIT_TILES, **POINT_TILES}
    if m['width'] < 24 or m['height'] < 18:
        return errors + ['dimensions insuffisantes pour la scène Anse']
    if m['border'] != [368] * 4:
        errors.append('bordure marine attendue : aucun arbre dans la mer')
    # setmetatile conserve l'élévation native : les trois supports doivent la partager.
    if any(m['legend'][ch]['elevation'] != 3 for ch in ('s', 'S')):
        errors.append('élévation incompatible avec le déplacement de la balise')
    for (x, y), ch in expected.items():
        if m['rows'][y][x] != ch:
            errors.append('repère absent ou déplacé en (%d,%d)' % (x, y))
    for ch, mt in dict(P=226, S=3, L=115, R=113, U=116, l=123, r=124,
                       u=125, b=121, c=145, d=122).items():
        if m['legend'].get(ch, {}).get('metatile') != mt or not m['legend'][ch]['collision']:
            errors.append('métatuile de repère incorrecte : ' + ch)
    events = m.get('coord_events', [])
    if {(e['x'], e['y']) for e in events} != set(VIEWS) or len(events) != len(VIEWS):
        errors.append('points de vue déplacés ou manquants')
    for view in VIEWS:
        solutions = [i for i, beacon in enumerate(BEACON) if aligned(view, beacon, POINT, SUMMIT)]
        if solutions != [2]:
            errors.append('alignement sans solution unique depuis %r' % (view,))
        # Contrôle des ancrages, sans prétendre mesurer les sprites du moteur.
        if any(abs(x - view[0]) > 7 or abs(y - view[1]) > 4
               for x, y in (BEACON[2], POINT, SUMMIT)):
            errors.append('ancrages hors du cadre 15x10 depuis %r' % (view,))
    for key, pages in ee_quest.flat_dialogues(pack).items():
        if any(len(page) != 2 or any('\n' in line for line in page) for page in pages):
            errors.append('dialogue incorrect : ' + key)

    controls = [o for o in m['npcs'] if o['id'] == 'maelle']
    signs = [o for o in m['signs'] if o['id'].startswith('balise_')]
    if len(controls) != 1 or {o['id'] for o in signs} != {'balise_0', 'balise_1', 'balise_2'}:
        errors.append('commandes de balise absentes')
    # L'action ne doit jamais pouvoir placer une collision sous le joueur.
    for o in controls:
        adjacent = {(o['x'] + dx, o['y'] + dy) for dx, dy in ((1,0),(-1,0),(0,1),(0,-1))}
        if adjacent & set(BEACON):
            errors.append('commande trop proche : balise déplaçable sur le joueur')
    for pos in range(3):
        st = ee_quest.State(vars_={POSITION: pos})
        layout = scene(pack, st)
        actual = {(x, y) for y, row in enumerate(layout['rows']) for x, ch in enumerate(row) if ch == 'S'}
        if actual != {BEACON[pos]}:
            errors.append('position %d : balise absente, déplacée ou dupliquée' % pos)
        if not all(sight_clear(layout, view) for view in VIEWS):
            errors.append('position %d : ligne de visée obstruée' % pos)
        reached, can_leave = routes(layout)
        if reached != can_leave:
            errors.append('position %d : trajet sans retour avec PNJ' % pos)
        if not set(VIEWS) <= reached & can_leave:
            errors.append('position %d : point de vue inaccessible ou sans retour' % pos)
        if not set(PALIER) <= reached & can_leave:
            errors.append('position %d : palier ou pente inaccessible' % pos)
        for o in layout['npcs'] + [s for s in layout['signs'] if (s['x'], s['y']) == BEACON[pos]]:
            adjacent = {(o['x'] + dx, o['y'] + dy) for dx, dy in ((1,0),(-1,0),(0,1),(0,-1))}
            if not adjacent & reached & can_leave:
                errors.append('position %d : interaction inaccessible : %s' % (pos, o['id']))
        for o in controls:
            ends = ee_quest.run(o['script'], st, pack, names)
            expected_positions = {pos, (pos + 1) % 3}
            if {s.var(POSITION) for s in ends} != expected_positions:
                errors.append('cycle ou refus incorrect : ' + o['id'])
            if any(s.var(POSITION) != pos and ('refresh',) not in s.events for s in ends):
                errors.append('balise déplacée sans rafraîchissement : ' + o['id'])
        for o in signs:
            if any(end.key(FLAGS, (POSITION,)) != st.key(FLAGS, (POSITION,))
                   for end in ee_quest.run(o['script'], st, pack, names)):
                errors.append('balise manipulable hors de la commande sûre')

    # Explore les scripts réels, leurs refus et la confirmation depuis les vues.
    start = ee_quest.State(vars_={POSITION: 0})
    pending, states, edges = deque([start]), {}, {}
    while pending:
        st = pending.popleft()
        key = st.key(FLAGS, (POSITION,))
        if key in states:
            continue
        states[key] = st
        if len(states) > 16:
            errors.append('état non borné de la balise')
            break
        ends = []
        for o in m['npcs'] + m['signs']:
            ends.extend(ee_quest.run(o.get('script', []), st, pack, names))
        for e in events:
            ends.extend(observe(pack, st, e))
        edges[key] = {s.key(FLAGS, (POSITION,)) for s in ends}
        pending.extend(ends)
        if st.flag('cap_base') and (st.var(POSITION) != 2 or not st.flag('cap_alignment')):
            errors.append('validation possible sans alignement')
        if st.flag('cap_base') and edges[key] != {key}:
            errors.append('balise validée encore mobile')
    solved = {k for k, s in states.items() if s.flag('cap_base')}
    finishable = set(solved)
    while True:
        previous = set(finishable)
        finishable.update(k for k, targets in edges.items() if targets & finishable)
        if previous == finishable:
            break
    if not solved or finishable != set(states):
        errors.append('solution inaccessible ou essai sans reprise')
    if {s.var(POSITION) for s in states.values()} != {0, 1, 2}:
        errors.append('positions de balise inaccessibles')
    return sorted(set(errors))


if __name__ == '__main__':
    problems = check(json.loads((HERE / 'pack.json').read_text(encoding='utf-8')))
    if problems:
        print('\n'.join(problems))
        sys.exit(1)
    print('PASS : repères, alignement unique, visées, trajets avec PNJ, arbres, scripts et clés réservées')
    print('NOT MEASURED : rendu moteur, occultation voxel, constantes et largeur des textes')
