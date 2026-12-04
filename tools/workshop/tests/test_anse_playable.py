"""Anse : repères réels, géométrie, expérimentation et reprise des essais."""
import importlib.util
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import ee_quest

DIR = ROOT / 'examples' / 'act2_playable' / 'anse'
spec = importlib.util.spec_from_file_location('check_anse', DIR / 'check_anse.py')
check_anse = importlib.util.module_from_spec(spec)
spec.loader.exec_module(check_anse)


def load():
    return json.loads((DIR / 'pack.json').read_text(encoding='utf-8'))


def replace_tile(pack, x, y, tile):
    m = pack['maps'][0]
    row = list(m['rows'][y])
    row[x] = tile
    m['rows'][y] = ''.join(row)


def state(pos=0, **flags):
    return ee_quest.State(flags=flags, vars_={check_anse.POSITION: pos})


def control(pack, st, ident='maelle'):
    m = pack['maps'][0]
    obj = next(o for o in m['npcs'] + m['signs'] if o['id'] == ident)
    return ee_quest.run(obj['script'], st, pack, ee_quest.Names(pack))


class AnsePlayable(unittest.TestCase):
    def test_structure_and_scripted_entry(self):
        p = load()
        self.assertEqual(check_anse.check(p), [])
        self.assertFalse(p['maps'][0]['warps'])
        self.assertEqual(p['maps'][0]['access']['inside'], [5, 9])
        self.assertTrue(any('accès par 1 warp' in s for s in ee_quest.validate(p).checks))

    def test_rejects_bad_scripted_destination(self):
        p = load()
        warp = p['adapters'][0]['npcs'][0]['script'][0]['if']['then'][0]['ask']['yes'][0]['warp']
        for x, y in ((0, 0), (99, 99)):
            with self.subTest(x=x, y=y):
                warp['x'], warp['y'] = x, y
                self.assertTrue(any('destination de warp scripté invalide' in e for e in ee_quest.validate(p).errors))

    def test_rejects_destination_blocked_by_tile_rule(self):
        p = load()
        p['maps'][0]['tile_rules'].append({'if': {'flag': 'cap_base'}, 'set': [[5, 9, 'S']]})
        self.assertTrue(any('destination de warp scripté bloquée par les règles' in e
                            for e in ee_quest.validate(p).errors))

    def test_guard_before_league(self):
        p = load()
        p['adapters'][0]['npcs'][0]['script'] = [{'warp': {'map': 'EeAnse', 'x': 5, 'y': 9}}]
        self.assertTrue(any('sans exiger' in e for e in ee_quest.validate(p).errors))

    def test_reserved_keys_only(self):
        for kind, name, key in (('flags', 'extra', 'flag:0x0112'), ('vars', 'extra', 'var:0x0103')):
            p = load()
            p['state'][kind][name] = key
            with self.subTest(kind=kind):
                self.assertIn('état réservé inattendu', check_anse.check(p))

    def test_unique_alignment_from_both_views_and_parallax(self):
        for view in check_anse.VIEWS:
            self.assertEqual([i for i, b in enumerate(check_anse.BEACON)
                              if check_anse.aligned(view, b, check_anse.POINT, check_anse.SUMMIT)], [2])
            nearby = (view[0], view[1] + 1)
            self.assertFalse(check_anse.aligned(nearby, check_anse.BEACON[2],
                                               check_anse.POINT, check_anse.SUMMIT))
        self.assertEqual(check_anse.line_cells((5, 6), (12, 6)), {(x, 6) for x in range(5, 13)})
        # Un rayon diagonal touche aussi les deux cases aux coins traversés.
        self.assertEqual(check_anse.line_cells((0, 0), (1, 1)), {(0,0), (0,1), (1,0), (1,1)})

    def test_missing_or_moved_landmarks_rejected(self):
        for xy in (check_anse.POINT, check_anse.SUMMIT, (11, 8)):
            p = load()
            replace_tile(p, *xy, 's')
            with self.subTest(xy=xy):
                self.assertTrue(any('repère absent' in e for e in check_anse.check(p)))
        p = load()
        p['maps'][0]['legend']['P']['metatile'] = 329  # Une clôture ne remplace pas un rocher.
        self.assertIn('métatuile de repère incorrecte : P', check_anse.check(p))

    def test_point_uses_land_rock_on_sand(self):
        p = load()
        m = p['maps'][0]
        self.assertEqual(m['legend']['P']['metatile'], 226)
        # Régression v3 : ce rocher marin dessine un carré bleu sur la plage.
        m['legend']['P']['metatile'] = 374
        self.assertIn('métatuile de repère incorrecte : P', check_anse.check(p))
        p = load()
        replace_tile(p, 8, 6, '~')
        self.assertIn('pointe terrestre sans raccord de sable', check_anse.check(p))

    def test_obstacle_and_actor_on_sightline_rejected(self):
        for actor in (False, True):
            p = load()
            if actor:
                p['maps'][0]['npcs'][0].update(x=10, y=6)
            else:
                replace_tile(p, 10, 6, 'l')
            with self.subTest(actor=actor):
                self.assertTrue(any('ligne de visée obstruée' in e for e in check_anse.check(p)))

    def test_moved_observation_rejected(self):
        p = load()
        p['maps'][0]['coord_events'][0]['y'] += 1
        self.assertIn('points de vue déplacés ou manquants', check_anse.check(p))

    def test_control_cannot_place_beacon_under_player(self):
        p = load()
        for pos in range(3):
            for ident in ('balise_0', 'balise_1', 'balise_2'):
                end, = control(p, state(pos), ident)
                self.assertEqual(end.var(check_anse.POSITION), pos)
        next(o for o in p['maps'][0]['npcs'] if o['id']=='maelle').update(x=8, y=7)
        self.assertIn('commande trop proche : balise déplaçable sur le joueur', check_anse.check(p))

    def test_native_dynamic_tiles_keep_the_same_elevation(self):
        p = load()
        m = p['maps'][0]
        native = ee_quest.ee_pack.blocks({'map': m})
        for x, y in check_anse.BEACON:
            self.assertEqual(native[y * m['width'] + x] >> 12, 3)
        p['maps'][0]['legend']['S']['elevation'] = 0
        self.assertIn('élévation incompatible avec le déplacement de la balise', check_anse.check(p))

    def test_border_does_not_repeat_trees_in_the_sea(self):
        p = load()
        self.assertEqual(p['maps'][0]['border'], [368] * 4)
        p['maps'][0]['border'] = [468, 469, 476, 477]
        self.assertIn('bordure marine attendue : aucun arbre dans la mer', check_anse.check(p))

    def test_beacon_exists_once_on_reload_for_each_position(self):
        p = load()
        for pos, expected in enumerate(check_anse.BEACON):
            with self.subTest(pos=pos):
                # Une sauvegarde de la logique suffit ; aucune coordonnée Python cachée.
                saved = json.loads(json.dumps({'flags': {}, 'vars': {check_anse.POSITION: pos}}))
                m = check_anse.scene(p, ee_quest.State(saved['flags'], saved['vars']))
                self.assertEqual({(x,y) for y,row in enumerate(m['rows']) for x,ch in enumerate(row) if ch == 'S'},
                                 {expected})
                self.assertTrue(all(check_anse.sight_clear(m, v) for v in check_anse.VIEWS))
        p['maps'][0]['tile_rules'][2]['set'].append([7, 8, 'S'])
        self.assertTrue(any('balise absente, déplacée ou dupliquée' in e for e in check_anse.check(p)))

    def test_experiment_refusal_cycle_and_confirmation(self):
        p = load()
        current = state()
        event = p['maps'][0]['coord_events'][0]
        # D'abord regarder ; le texte n'accorde pas la réussite.
        current, = check_anse.observe(p, current, event)
        self.assertTrue(current.flag('cap_alignment'))
        self.assertFalse(current.flag('cap_base'))
        for initial in (0, 1, 2, 0):
            self.assertEqual(current.var(check_anse.POSITION), initial)
            ends = control(p, current)
            refused = next(s for s in ends if s.var(check_anse.POSITION) == initial)
            self.assertEqual(refused.key(check_anse.FLAGS, (check_anse.POSITION,)),
                             current.key(check_anse.FLAGS, (check_anse.POSITION,)))
            current = next(s for s in ends if s.var(check_anse.POSITION) != initial)
            self.assertIn(('refresh',), current.events)
        self.assertEqual(current.var(check_anse.POSITION), 1)
        current = next(s for s in control(p, current) if s.var(check_anse.POSITION) == 2)
        self.assertFalse(current.flag('cap_base'))  # Déplacer seul ne suffit pas.
        current, = check_anse.observe(p, current, event)
        self.assertTrue(current.flag('cap_base'))
        for _ in range(3):
            repeated, = control(p, current)
            repeated, = check_anse.observe(p, repeated, event)
            self.assertEqual(repeated.key(check_anse.FLAGS, (check_anse.POSITION,)),
                             current.key(check_anse.FLAGS, (check_anse.POSITION,)))

    def test_only_aligned_position_can_be_confirmed(self):
        p = load()
        for e in p['maps'][0]['coord_events']:
            for pos in range(3):
                end, = check_anse.observe(p, state(pos), e)
                self.assertEqual(end.flag('cap_base'), pos == 2)
                self.assertTrue(end.flag('cap_alignment'))

    def test_early_success_and_broken_cycle_rejected(self):
        p = load()
        for e in p['maps'][0]['coord_events']:
            e['script'][0]['if']['cond']['var']['value'] = 1
        self.assertIn('validation possible sans alignement', check_anse.check(p))
        p = load()
        yes = p['scripts']['decaler_balise'][0]['if']['else'][0]['ask']['yes']
        yes[0]['if']['then'] = [{'setvar': [check_anse.POSITION, 2]}]
        self.assertTrue(any('cycle ou refus incorrect' in e for e in check_anse.check(p)))

    def test_npc_cannot_bypass_the_visual_solution(self):
        p = load()
        iris = next(o for o in p['maps'][0]['npcs'] if o['id']=='iris')
        iris['script'] = [{'set':'cap_base'}]
        self.assertIn('validation possible sans alignement', check_anse.check(p))

    def test_solved_beacon_cannot_be_moved(self):
        p = load()
        p['scripts']['decaler_balise'] = p['scripts']['decaler_balise'][0]['if']['else']
        self.assertIn('balise validée encore mobile', check_anse.check(p))

    def test_paths_with_actors_and_slope_required(self):
        p = load()
        for pos in range(3):
            m = check_anse.scene(p, state(pos))
            reached, can_leave = check_anse.routes(m)
            self.assertEqual(reached, can_leave)
            self.assertTrue(set(check_anse.VIEWS) <= reached)
            self.assertTrue(set(check_anse.PALIER) <= reached)
            self.assertTrue(set(check_anse.SLOPE) <= reached)
            # Les deux avancées se visitent sans traverser l'estran marin.
            self.assertTrue({(7, 16), (16, 17)} <= reached)
            self.assertTrue(all((o['x'], o['y']) not in reached for o in m['npcs']))
        # Supprimer les deux moitiés de la pente doit vraiment isoler le palier.
        for ch in ('t', 'T'):
            p['maps'][0]['legend'][ch]['collision'] = 1
        self.assertTrue(any('palier ou pente inaccessible' in e for e in check_anse.check(p)))

    def test_detects_incomplete_tree_and_wrong_bottom(self):
        m = load()['maps'][0]
        edge = next((x, y) for y, row in enumerate(m['rows']) for x, ch in enumerate(row) if ch == 'E')
        root = next((x, y) for y, row in enumerate(m['rows']) for x, ch in enumerate(row) if ch == 'I')
        for x, y, ch in ((edge[0]+1, edge[1], 'h'), (*root, 'C'), (*edge, 'A')):
            p = load()
            replace_tile(p, x, y, ch)
            with self.subTest(x=x, y=y):
                self.assertTrue(any('arbre incomplet' in e for e in check_anse.check(p)))

    def test_tree_roots_require_grass_background(self):
        p = load()
        m = p['maps'][0]
        x, y = next((x, y) for y, row in enumerate(m['rows']) for x, ch in enumerate(row) if ch == 'I')
        replace_tile(p, x, y+1, 's')
        self.assertTrue(any('fond de racine sans herbe' in e for e in check_anse.check(p)))

    def test_uniform_tree_grid_rejected(self):
        p = load()
        m = p['maps'][0]
        m['rows'] = [''.join('h' if ch in check_anse.TREE_IDS else ch for ch in row) for row in m['rows']]
        # Un massif rectangulaire complet, avec les bons raccords, reste une grille.
        for y in range(0, 8, 2):
            for dy, text in enumerate(('EBABAF', 'IHGHGJ' if y == 6 else 'CDCDCD')):
                for dx, ch in enumerate(text):
                    replace_tile(p, 18+dx, y+dy, ch)
        self.assertEqual(check_anse.check_trees(m), ['lisière uniforme : bosquets séparés manquants'])

    def test_coastal_corners_and_sea_rock_are_complete(self):
        m = load()['maps'][0]
        # Casser une occurrence de chaque raccord effectivement présent.
        shore = {ch: (x, y) for y, row in enumerate(m['rows']) for x, ch in enumerate(row)
                 if ch in check_anse.SHORE}
        self.assertTrue({'q', 'Q', '%', 'w', 'j', '<', '>'} <= shore.keys())
        for ch, (x, y) in shore.items():
            p = load()
            replace_tile(p, x, y, '~')
            with self.subTest(ch=ch, x=x, y=y):
                self.assertTrue(any('raccord sable/mer incohérent' in e for e in check_anse.check(p)))
        x, y = next((x, y) for y, row in enumerate(m['rows']) for x, ch in enumerate(row) if ch == '(')
        p = load()
        replace_tile(p, x+1, y+1, '~')
        self.assertTrue(any('rocher marin incomplet' in e for e in check_anse.check(p)))

    def test_flattened_coast_rejected(self):
        p = load()
        m = p['maps'][0]
        m['rows'][14:] = ['e' * m['width']] + ['~' * m['width']] * (m['height'] - 15)
        self.assertIn('côte uniforme : avancées et criques manquantes', check_anse.check_terrain(m))

    def test_cliff_step_and_slope_join_rejected_when_broken(self):
        for x, y in check_anse.WALL_STEPS:
            p = load()
            replace_tile(p, x, y, 'v')
            self.assertTrue(any('décrochement de falaise incomplet' in e for e in check_anse.check(p)))
        p = load()
        x, y = check_anse.SLOPE[0]
        replace_tile(p, x, y-1, 's')
        self.assertIn('pente sans raccord sable/palier', check_anse.check(p))

    def test_dialogues_are_two_lines(self):
        for name, pages in ee_quest.flat_dialogues(load()).items():
            for page in pages:
                self.assertEqual(len(page), 2, name)
                self.assertTrue(all('\n' not in line for line in page), name)

    def test_native_map_scripts_rebuild_beacon_and_refresh(self):
        p = load()
        text = ee_quest.map_scripts(p, p['maps'][0], ee_quest.Names(p), ee_quest.map_ctx(p), {})
        self.assertIn('map_script MAP_SCRIPT_ON_LOAD, EeAnse_OnLoad', text)
        for x, y in check_anse.BEACON:
            self.assertIn('setmetatile %d, %d, 3, TRUE' % (x, y), text)
            self.assertIn('setmetatile %d, %d, 292, FALSE' % (x, y), text)
        self.assertEqual(text.count('special DrawWholeMapView'), 1)
        self.assertIn('FLAG_EE_ANSE_CAP_BASE', text)
        self.assertIn('VAR_EE_ANSE_BALISE_POSITION', text)


if __name__ == '__main__':
    unittest.main()
