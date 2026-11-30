#!/usr/bin/env python3
"""Remplit species_matrix.csv depuis les faits extraits de l'arbre pokeemerald (JSON produit par extract_tree_facts.py).
Usage : fill_species_matrix.py FAITS_VANILLA.json FAITS_ARBRE.json species_matrix.csv
Chaque affirmation vient d'un fait de l'arbre avec fichier:ligne ; rien n'est deduit hors de la fermeture decrite dans
docs/qualification/MATRIX_STATUS.md. Les champs non prouves restent vides."""
import csv, json, sys, collections
V = json.load(open(sys.argv[1])); T = json.load(open(sys.argv[2])); path = sys.argv[3]
def key(X):
    return (sorted((s['cmd'], s['species'], s['file'], s['level'], s['item'], s['label']) for s in X['script']),
            sorted((w['species'], w['map'], w['type'], w['rod'], w['min'], w['max'], w['group']) for w in X['wild']),
            sorted((t['id'], t['species'], t.get('requested')) for t in X['trades']),
            [s['species'] for s in X['starters']],
            sorted((s['file'], s['species']) for s in X['special']),
            sorted((e['frm'], e['method'], e['param'], e['to']) for e in X['evo']))
assert key(V) == key(T), 'arbre build different du vanilla : extended_method a documenter'
rows = list(csv.DictReader(open(path, newline='', encoding='utf-8'))); fields = list(rows[0].keys())
names = {r['species_id'] for r in rows}

def mapname(f):
    p = f.split('/')
    return p[2] if p[:2] == ['data', 'maps'] else p[-1]
src = collections.defaultdict(list)   # species -> list of dict(tier, kind, loc, level, ev, prereq)
def add(sp, **k): src[sp].append(k)

def facts(X, line_key=True):
    return X
# scripts
for s in T['script']:
    sp = s['species']; where = f"{mapname(s['file'])} ({s['label']})"; ev = f"{s['file']}:{s['line']}"
    lvl = f"L{s['level']}" + (f" tenant {s['item']}" if s.get('item') else '') if s['level'] else ''
    if s['cmd'] == 'givemon':
        if s['file'].endswith('LittlerootTown_ProfessorBirchsLab/scripts.inc'):
            add(sp, tier='gated', kind='gift (script-gated)', loc=where, level=lvl, ev=ev,
                prereq='script gated by VAR_DEX_UPGRADE_JOHTO_STARTER_STATE (LittlerootTown_ProfessorBirchsLab/scripts.inc:25-27,102,250) ; acces non analyse')
        elif 'DevonCorp' in s['file']:
            add(sp, tier='normal', kind='gift (fossil revival)', loc=where, level=lvl, ev=ev, prereq='')
        else:
            add(sp, tier='normal', kind='gift', loc=where, level=lvl, ev=ev, prereq='')
    elif s['cmd'] == 'giveegg':
        if s['file'] == 'data/scripts/gift_pichu.inc':
            add(sp, tier='event', kind='gift egg (event script)', loc=f"data/scripts/gift_pichu.inc ({s['label']})", level='egg', ev=ev,
                prereq='script de distribution gift_pichu.inc (evenement) ; condition d\'acces non analysee')
        else:
            add(sp, tier='normal', kind='gift egg', loc=where, level='egg', ev=ev, prereq='')
    elif s['cmd'] == 'setwildbattle':
        add(sp, tier='normal', kind='static encounter', loc=where, level=lvl, ev=ev, prereq='')
    elif s['cmd'] == 'seteventmon':
        add(sp, tier='event', kind='event encounter (seteventmon)', loc=where, level=lvl, ev=ev,
            prereq='rencontre evenementielle (seteventmon) ; condition d\'acces non analysee')
for i, st in enumerate(T['starters']):
    add(st['species'], tier='normal', kind='starter (choix de 3)', loc='special ChooseStarter (data/maps/Route101/scripts.inc:228)', level='L5',
        ev=f"src/starter_choose.c:{st['line']} ; src/battle_setup.c:926 ; data/maps/Route101/scripts.inc:228", prereq='')
for t in T['trades']:
    add(t['species'], tier='normal', kind='in-game trade', loc=t['id'], level='= niveau du Pokemon donne (src/trade.c:4552)',
        ev=f"src/data/trade.h:{t['species_line']} ; src/data/trade.h:{t['req_line']}",
        prereq=f"donner {t['requested']}")
# wild (group/map/type/rod aggregation)
agg = collections.OrderedDict()
for w in T['wild']:
    k = (w['species'], w['group'], w['map'], w['type'], w['rod'])
    a = agg.setdefault(k, dict(min=w['min'], max=w['max'], line=w['line']))
    a['min'] = min(a['min'], w['min']); a['max'] = max(a['max'], w['max'])
tname = {'land_mons': 'herbe/sol', 'water_mons': 'surf', 'rock_smash_mons': 'eclate-roc'}
perspecies = collections.defaultdict(list)
for (sp, grp, mp, ty, rod), a in agg.items(): perspecies[sp].append((grp, mp, ty, rod, a))
for sp, L in perspecies.items():
    parts = (('normal', [x for x in L if x[0] == 'gWildMonHeaders' and x[1] != 'MAP_ALTERING_CAVE'], 'wild', ''),
             ('event', [x for x in L if x[0] == 'gWildMonHeaders' and x[1] == 'MAP_ALTERING_CAVE'], 'wild (event map)',
              'carte MAP_ALTERING_CAVE ; voir data/scripts/gift_altering_cave.inc ; acces non analyse'),
             ('gated', [x for x in L if x[0] != 'gWildMonHeaders'], 'wild (frontier facility)',
              'groupe ' + ','.join(sorted({x[0] for x in L if x[0] != 'gWildMonHeaders'})) + ' ; capture en installation Frontier non prouvee'))
    for tier, part, kind, prereq in parts:
        if not part: continue
        def lv(a): return f"L{a['min']}" if a['min'] == a['max'] else f"L{a['min']}-{a['max']}"
        def lab(x):
            grp, mp, ty, rod, a = x
            return f"{mp} {(rod.replace('_', ' ') if rod else tname[ty])} {lv(a)}"
        lo, hi = min(x[4]['min'] for x in part), max(x[4]['max'] for x in part)
        add(sp, tier=tier, kind=kind, loc=' ; '.join(lab(x) for x in part),
            level=f"L{lo}" if lo == hi else f"L{lo}-{hi}",
            ev='src/data/wild_encounters.json:' + ','.join(str(x[4]['line']) for x in part), prereq=prereq)
for s in T['special']:
    if s['file'] == 'src/roamer.c' and s['species'] in ('LATIAS', 'LATIOS') and s['line'] in (87, 89):
        add(s['species'], tier='normal', kind='roamer', loc='itinerant (src/roamer.c CreateInitialRoamerMon)', level='L40',
            ev=f"src/roamer.c:{s['line']} ; src/roamer.c:91 (CreateMon niveau 40) ; data/scripts/players_house.inc:474 (special InitRoamer)",
            prereq='special InitRoamer ; condition d\'appel non analysee')
    elif s['file'] == 'src/wild_encounter.c' and s['species'] == 'FEEBAS':
        add('FEEBAS', tier='normal', kind='wild (special Feebas)', loc='tuiles Feebas (src/wild_encounter.c sWildFeebas)', level='L20-25',
            ev=f"src/wild_encounter.c:{s['line']}", prereq='')
# evolutions and hatching
TRADE = {'EVO_TRADE', 'EVO_TRADE_ITEM'}
edges = T['evo']; incoming = collections.defaultdict(list); outgoing = collections.defaultdict(list)
for e in edges: incoming[e['to']].append(e); outgoing[e['frm']].append(e)
eggundisc = lambda sp: T['egg'].get(sp, ['?'])[0] == 'EGG_GROUP_NO_EGGS_DISCOVERED'
def base(sp):
    seen = set()
    while incoming[sp] and sp not in seen:
        seen.add(sp); sp = incoming[sp][0]['frm']
    return sp
def reach(tiers, trade_ok):
    how = {}
    for sp, L in src.items():
        if any(x['tier'] in tiers for x in L): how[sp] = ('direct',)
    changed = True
    while changed:
        changed = False
        for sp in list(how):
            for e in outgoing[sp]:
                if (e['method'] not in TRADE or trade_ok) and e['to'] not in how:
                    how[e['to']] = ('evo', sp, e); changed = True
            if not eggundisc(sp):
                b = base(sp)
                if b not in how: how[b] = ('hatch', sp); changed = True
    return how
rA = reach({'normal'}, False); rC = reach({'normal'}, True)
rB = reach({'normal', 'event'}, True); rG = reach({'normal', 'event', 'gated'}, True)
def chain(how, sp):
    h = how[sp]
    if h[0] == 'direct': return None
    if h[0] == 'evo': return f"evolution de {h[1]} ({h[2]['method']} {h[2]['param']}) evolution.h:{h[2]['line']}"
    return f"eclosion depuis parent {h[1]} (src/daycare.c:384 GetEggSpecies ; species_info.h:{T['egg'][h[1]][2]} eggGroups)"
for r in rows:
    sp = r['species_id']; L = src.get(sp, [])
    if sp not in T['egg']: raise SystemExit('espece inconnue de l arbre: ' + sp)
    for x in (r,): pass
    kinds = []
    for x in L:
        if x['kind'] not in kinds: kinds.append(x['kind'])
    if incoming[sp]: kinds.append('evolution')
    if sp in rA and rA[sp][0] == 'hatch' or (sp in rG and sp not in rA and rG[sp][0] == 'hatch'): kinds.append('hatch')
    r['method'] = ' | '.join(kinds)
    r['location'] = ' ; '.join(f"[{x['kind']}] {x['loc']}" for x in L)
    r['level'] = ' ; '.join(f"[{x['kind']}] {x['level']}" for x in L if x['level'])
    r['prerequisites'] = ' ; '.join(f"[{x['kind']}] {x['prereq']}" for x in L if x['prereq'])
    evo = [f"vers {e['to']} ({e['method']} {e['param']}, evolution.h:{e['line']})" for e in outgoing[sp]] + \
          [f"depuis {e['frm']} ({e['method']} {e['param']}, evolution.h:{e['line']})" for e in incoming[sp]]
    r['evolution'] = ' ; '.join(evo)
    ev = [f"[{x['kind']}] {x['ev']}" for x in L]
    if sp in rA: st = 'A'
    elif sp in rC: st = 'C'
    elif sp in rB: st = 'B'
    elif sp in rG: st = 'G'
    else: st = 'D'
    how = {'A': rA, 'C': rC, 'B': rB, 'G': rG}.get(st)
    ch = None
    if how and how[sp][0] != 'direct': ch = chain(how, sp)
    if ch: ev.append(f"[{st}] {ch}")
    label = {'A': 'obtenable en jeu (sources normales)',
             'C': 'obtenable seulement par evolution par echange (necessite un echange link externe)',
             'B': 'obtenable seulement via une source evenementielle (seteventmon / script d\'evenement / carte evenement)',
             'G': 'seulement via une source dont l\'acces ou la capture n\'est pas prouve (script Johto starters sous VAR_DEX_UPGRADE_JOHTO_STARTER_STATE, ou rencontres Battle Pyramid/Pike)',
             'D': 'not obtainable in-game : aucune source pour aucun membre de sa lignee evolutive (scan scripts, wild_encounters.json, trade.h, roamer, Feebas)'}[st]
    r['vanilla_status'] = label + ' ; arbre build identique au vanilla pour ces faits'
    r['evidence'] = ' || '.join(ev) if ev else ('scan sans occurrence pour la lignee : data/**/*.inc (givemon/giveegg/setwildbattle/seteventmon), src/data/wild_encounters.json, src/data/trade.h:985 (sIngameTrades), src/starter_choose.c, src/roamer.c, src/wild_encounter.c, src/data/pokemon/evolution.h' if st == 'D' else '')
    if st != 'D': r['origin_version'] = 'E'
    r['blocker'] = {'A': '', 'C': 'evolution par echange (EVO_TRADE*) : echange externe requis',
                    'B': 'source evenementielle : legalite/authenticite a qualifier (voir EMERALD_EXTENDED_COMPATIBILITY.md)',
                    'G': 'acces/capture non prouves (voir prerequisites)', 'D': 'aucune obtention in-game dans l\'arbre : decision requise (EMERALD_EXTENDED_COMPATIBILITY.md)'}[st]
    r['_st'] = st
cnt = collections.Counter(r['_st'] for r in rows)
for r in rows: del r['_st']
with open(path, 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=fields, lineterminator='\n'); w.writeheader(); w.writerows(rows)
print(dict(cnt))
