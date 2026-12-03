#!/usr/bin/env python3
"""Construit l'inventaire de travail à partir de la matrice sourcée locale.

Les pistes FR/LG sont des hypothèses de localisation, pas des données qualifiées.
"""
import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / 'tools/qualification/species_matrix.csv'
OUTPUT = ROOT / 'docs/act2/ecosystem/species_matrix_act2.csv'
FIELDS = ['national_dex', 'species_id', 'source_emerald_methode', 'source_emerald_lieux_niveaux', 'source_emerald_niveaux', 'source_emerald_prerequis', 'origine_langue_rng', 'evolution', 'autres_sources_gen3', 'statut', 'phase', 'zone', 'periode', 'proposition_type', 'proposition', 'blocage', 'preuve']
# Repères FR/LG proposés de mémoire. Ne présument ni version ni taux ni niveau.
KANTO = {
 'CATERPIE':'Forêt de Jade', 'WEEDLE':'Forêt de Jade', 'PIDGEY':'Route 1',
 'RATTATA':'Route 1', 'SPEAROW':'Route 3', 'EKANS':'Route 4',
 'NIDORAN_F':'Route 3', 'NIDORAN_M':'Route 3', 'PARAS':'Mont Sélénite',
 'VENONAT':'Route 12', 'DIGLETT':'Cave Taupiqueur', 'MANKEY':'Route 22',
 'GROWLITHE':'Route 7', 'POLIWAG':'pêche à Kanto, lieu à préciser',
 'BELLSPROUT':'Route 5', 'PONYTA':'Mont Braise', 'SLOWPOKE':'Îles Écume',
 'FARFETCHD':'échange PNJ à Carmin sur Mer', 'SEEL':'Îles Écume',
 'SHELLDER':'pêche à Kanto, lieu à préciser', 'GASTLY':'Tour Pokémon',
 'ONIX':'Grotte Roche', 'DROWZEE':'Route 11', 'KRABBY':'pêche à Kanto, lieu à préciser',
 'EXEGGCUTE':'Parc Safari', 'CUBONE':'Tour Pokémon', 'LICKITUNG':'échange PNJ, lieu à préciser',
 'CHANSEY':'Parc Safari', 'TANGELA':'Route 21', 'KANGASKHAN':'Parc Safari',
 'MR_MIME':'échange PNJ, Route 2', 'SCYTHER':'Parc Safari', 'TAUROS':'Parc Safari',
 'LAPRAS':'cadeau à la Sylphe SARL', 'EEVEE':'cadeau à Céladopole',
 'PORYGON':'prix au casino de Céladopole', 'OMANYTE':'fossile Nautile, Mont Sélénite puis Cramois’Île',
 'KABUTO':'fossile Dôme, Mont Sélénite puis Cramois’Île',
 'AERODACTYL':'Vieil Ambre, Argenta puis Cramois’Île', 'SNORLAX':'rencontre statique Route 12 ou 16',
 'ARTICUNO':'rencontre statique Îles Écume', 'ZAPDOS':'rencontre statique Centrale',
 'MOLTRES':'rencontre statique Mont Braise', 'DRATINI':'pêche au Parc Safari',
 'MEWTWO':'rencontre statique Grotte Azurée', 'UNOWN':'Ruines Tanoby',
 'BULBASAUR':'starter au Bourg Palette', 'CHARMANDER':'starter au Bourg Palette',
 'SQUIRTLE':'starter au Bourg Palette',
}
JOHTO = {'CHIKORITA', 'CYNDAQUIL', 'TOTODILE'}
EVENTS = {'MEW','LUGIA','HO_OH','CELEBI','JIRACHI','DEOXYS'}
REGIS = {'REGIROCK','REGICE','REGISTEEL'}
SECTORS = [
 ('1','Routes 102–104','MAP_ROUTE102 MAP_ROUTE103 MAP_ROUTE104'),
 ('2','Chenaux 105–109 / Grotte Granite','MAP_ROUTE105 MAP_ROUTE106 MAP_ROUTE107 MAP_ROUTE108 MAP_ROUTE109 GRANITE_CAVE'),
 ('3','Route 115 / Mérouville','MAP_ROUTE115 DEVON'),
 ('4','Routes 113–114 / Vermilava','MAP_ROUTE113 MAP_ROUTE114 FALLARBOR LAVARIDGE'),
 ('5','Route 111 / Lavandia / New Lavandia','MAP_ROUTE111 NEW_MAUVILLE'),
 ('6','Routes 119–120 / Cimetronelle','MAP_ROUTE119 MAP_ROUTE120 WEATHER_INSTITUTE'),
 ('7','Nénucrique / Algatia','MOSSDEEP LILYCOVE'),
 ('8','Chenaux 124–134 / Atalanopolis','MAP_ROUTE124 MAP_ROUTE125 MAP_ROUTE126 MAP_ROUTE127 MAP_ROUTE128 MAP_ROUTE129 MAP_ROUTE130 MAP_ROUTE131 MAP_ROUTE132 MAP_ROUTE133 MAP_ROUTE134 SOOTOPOLIS'),
 ('interlude','Site Météore / Pilier Céleste / Île Aurore','METEOR_FALLS SKY_PILLAR BIRTH_ISLAND'),
]

def make_rows():
    with SOURCE.open(encoding='utf-8', newline='') as f:
        source = list(csv.DictReader(f))
    by_id = {r['species_id']: r for r in source}
    def parent(row):
        match = re.search(r'depuis ([A-Z0-9_]+) \((EVO_[A-Z_]+)', row['evolution'])
        return match.groups() if match else (None, None)
    def root(row):
        seen = set()
        while row['species_id'] not in seen:
            seen.add(row['species_id'])
            previous, _ = parent(row)
            if not previous or previous not in by_id:
                break
            row = by_id[previous]
        return row
    out = []
    for r in source:
        sp = r['species_id']
        family = root(r)
        origin = family['species_id']
        p, evo = parent(r)
        label = r['vanilla_status']
        cls = ('D' if label.startswith('not obtainable') else
               'C' if label.startswith('obtenable seulement par evolution par echange') else
               'B' if label.startswith('obtenable seulement via une source evenementielle') else
               'G' if label.startswith('seulement via une source') else 'A')
        external = ''
        if origin in KANTO:
            external = 'HYPOTHÈSE FR/LG : ' + KANTO[origin] + ' pour ' + origin + ' ; version, niveau et accès à vérifier'
            if p: external += ' ; puis évolution de ' + p + ' selon les règles Gen III'
        elif cls == 'D':
            external = 'HYPOTHÈSE : source officielle Gen III pour ' + origin + ' et chaîne vers ' + sp + ' à identifier ; aucune source précise attestée ici'
        elif origin in JOHTO:
            external = 'HYPOTHÈSE : cadeau Johto Émeraude après Pokédex de Hoenn, choix unique ; conditions et descendants à vérifier'
        if sp in EVENTS:
            external = 'Distribution ou accès officiel historique : voir EXCEPTIONS.md ; version, langue, authenticité et contraintes à qualifier'
        if sp in REGIS:
            external = 'Rencontre statique Émeraude : accès aux ruines et prérequis à qualifier'
        phase, zone = 'à positionner', 'lieu vanilla indiqué dans la source'
        loc = (r['location'] + ' ' + family['location']).upper()
        for ph, zn, tokens in SECTORS:
            if any(token in loc for token in tokens.split()):
                phase, zone = ph, zn
                break
        kind = 'acces_vanilla'
        proposal = 'Conserver la méthode vanilla et son lieu ; rendre l’objectif repérable en Acte II après vérification des prérequis.'
        status = 'à démontrer'
        blocker = r['blocker'] or 'Accès réel, conditions et spécimen non qualifiés.'
        if p:
            kind = 'evolution'
            proposal = 'Obtenir ' + p + ' par une source qualifiée puis appliquer « ' + (evo or 'évolution') + ' » et ses conditions vanilla.'
        if cls in {'B','C','D'} or (cls == 'G' and origin not in JOHTO):
            status = 'exception à soumettre'
            kind = 'exception'
            proposal = 'Aucune génération autonome autorisée ; étudier une source officielle attestée et soumettre toute dérogation avant implémentation.'
            blocker = (r['blocker'] or '') + ' ; origine, accès autonome et spécimen légal non démontrés.'
        if cls == 'C' or (evo and 'EVO_TRADE' in evo):
            status = 'exception à soumettre'
            kind = 'exception'
            proposal = 'Étudier échange PNJ définitif : le PNJ cède un ' + (p or 'pré-évolution') + ' acquis légalement ; évolution par échange et provenance à qualifier. Aucune restitution.'
            blocker += ' Échange personnalisé et Pokémon effectivement reçu non qualifiés.'
        if origin in JOHTO and cls == 'G':
            phase, zone = 'prologue', 'Bourg-en-Vol / laboratoire de Seko'
            proposal = 'Étudier l’accès au cadeau Johto vanilla et sa condition de choix ; autres choix non promis.'
            if p: proposal += ' Puis évolution vanilla de ' + p + '.'
        if origin in {'BULBASAUR','CHARMANDER','SQUIRTLE'}:
            phase, zone = 'prologue', 'Bourg-en-Vol / laboratoire de Seko'
            proposal = 'Étudier une quête documentaire de starter Kanto ; aucune distribution personnalisée tant que la provenance officielle n’est pas démontrée.'
        if origin in {'OMANYTE','KABUTO','AERODACTYL'}:
            phase, zone = '3', 'Mérouville / Devon'
            proposal = 'Étudier fossile et restauration Devon ; aucune création ni transfert de provenance tant que la méthode exacte n’est pas qualifiée.'
        if sp == 'DEOXYS':
            phase, zone = 'interlude', 'Île Aurore'
            proposal = 'Étudier l’accès au script et au combat Émeraude existants, niveau 30 ; préserver états uniques, authentification du ticket non présumée.'
        if sp in REGIS:
            phase, zone = '8', 'ruines vanilla des Regis, accès depuis le circuit'
            kind = 'acces_vanilla'
            proposal = 'Préserver énigmes, rencontre statique et états vanilla ; relier par indices sans déplacer le lieu de rencontre.'
        if cls == 'D' and origin not in KANTO:
            phase, zone = 'à positionner', 'source officielle à identifier'
        out.append(dict(national_dex=r['national_dex'], species_id=sp,
            source_emerald_methode=r['method'] or 'aucune source directe identifiée par le scan ; voir blocage',
            source_emerald_lieux_niveaux=r['location'] or 'non établi ; voir évolution et source',
            source_emerald_niveaux=r['level'] or 'non établi ; voir parent ou source',
            source_emerald_prerequis=r['prerequisites'] or 'non établi ou non renseigné dans la matrice source',
            origine_langue_rng='version du scan, pas origine attestée : ' + (r['origin_version'] or 'non établie') + ' ; langue et RNG : non établis',
            evolution=r['evolution'] or 'aucune évolution relevée dans la matrice source',
            autres_sources_gen3=external or 'autres versions et variantes non inventoriées', statut=status,
            phase=phase, zone=zone, periode='après acceptation de l’Acte II ; conditions vanilla à conserver',
            proposition_type=kind, proposition=proposal, blocage=blocker, preuve=r['evidence']))
    return out

def main():
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    rows = make_rows()
    with OUTPUT.open('w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS, lineterminator='\n')
        writer.writeheader(); writer.writerows(rows)
    print(f'{len(rows)} lignes écrites : {OUTPUT.relative_to(ROOT)}')

if __name__ == '__main__':
    main()
