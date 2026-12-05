# Arène — point de reprise

Statut : PARTIAL. Aucun pack jouable n'est livré à ce stade.

## Preuves disponibles

Le contrôle `act2_teams_check.py --reference 60 --tree <arbre Gen III>` exécuté sur l'arbre local a rapporté 196 talents concordants, 229 attaques prouvées par niveau et 9 sans preuve par niveau. Les neuf concernent Flamethrower (champion_4:4, gym4_t3:2, gym4_t4:1), Thunderbolt (champion_5:1 et :6, gym5_t1:1, league_6:1, route_3:2) et Razor Leaf (league_1:3). Elles ne figurent pas dans les équipes candidates champion_2, gym2_t1 et gym2_t2. Le contrôle ne qualifie entièrement aucun emplacement.

Les équipes de référence sont dans `tools/workshop/examples/act2_balance/gyms.json`, phase 2. Les données restent des propositions, sans preuve complète de provenance, évolution, compatibilité des combinaisons ou légalité. Aucun Pokémon sauvage n'est ajouté.

## Obstacles techniques à traiter

- `ee_apply.trainer_struct` émet `TrainerMonNoItemDefaultMoves` avec IV zéro. Il ignore les attaques, objets et talents des données de balance. Il faut qualifier les attaques réellement produites ou adapter explicitement le workshop et le tester ; ajouter des champs ignorés au JSON ne résout rien.
- Le niveau relatif du workshop vaut `min(100, R+k)` et sa référence est différente de celle du guide. Il ne reproduit pas la compression des paliers d'arène. Les niveaux fixes 67–69 correspondent uniquement à R=60 et doivent être documentés si retenus.
- Le schéma de l'exemplaire n'établit pas la représentation effective des cordes ni des deux vues. Le puzzle doit être dérivé de dispositions effectivement visibles et inspectables sur la carte, puis vérifié avec un solveur et des tests de cheminement.
- Réserver des clés natives réellement libres après confrontation aux packs présents et au registre de l'arbre cible. Le seul contrôle de collision interne ne démontre pas leur disponibilité au déploiement.
- Le badge de maîtrise et la transaction de récompense restent à spécifier et vérifier ; le badge vanilla ne doit pas être modifié.

## Reprise

Définir les métatuiles et observations matérielles, puis construire `pack.json`, le contrôle et les tests demandés. Valider le pack avec l'arbre cible en lecture seule et exécuter les tests du workshop. Vérifier également l'absence de doublons et la sortie après échec. Aucun build, ROM, commit ou publication n'est autorisé dans cette mission.

## Reprise du 4 décembre

Le coordinateur réserve les flags logiques `0x0130..0x013F` et les vars `0x0106..0x0107` pour l'arène. L'absence de matérialisation des attaques, talents et objets ne bloque plus la livraison : les documenter dans le pack et la documentation, avec la mention « légalité non démontrée ». Ne pas modifier `ee_*.py`. La validation demandée est sans arbre.

Les données de `gyms.json`, phase 2, prévoient :

| Équipe | Espèce (numéro national) | Attaques prévues | Talent prévu | Objet prévu |
|---|---:|---|---|---|
| champion_2 | 68 | Karate Chop, Revenge, Vital Throw | GUTS | ORAN_BERRY |
| champion_2 | 286 | Mach Punch | EFFECT_SPORE | SITRUS_BERRY |
| champion_2 | 297 | Arm Thrust | THICK_FAT | PECHA_BERRY |
| champion_2 | 107 | Mach Punch | KEEN_EYE | CHERI_BERRY |
| champion_2 | 106 | Rolling Kick | LIMBER | CHESTO_BERRY |
| champion_2 | 214 | Brick Break | SWARM | PERSIM_BERRY |
| gym2_t1 | 68 | Karate Chop | GUTS | ORAN_BERRY |
| gym2_t1 | 286 | Mach Punch | EFFECT_SPORE | SITRUS_BERRY |
| gym2_t2 | 286 | Mach Punch | EFFECT_SPORE | ORAN_BERRY |
| gym2_t2 | 297 | Arm Thrust | THICK_FAT | SITRUS_BERRY |

Ces valeurs sont des intentions de balance, pas le contenu effectivement généré. Aucun pack ni solveur d'arène n'a encore été créé. `python3 -I -m unittest discover -s tools/workshop/tests` a réussi : 172 tests existants. `python3 tools/workshop/ee.py validate tools/workshop/examples/act2_playable/arene/pack.json` a échoué car le fichier n'existe pas. Ces tests ne qualifient pas l'arène.
