# EE-021 — Protocole d'aller-retour de sauvegarde

**Statut : NOT MEASURED.** Ce protocole définit les conditions d'une future qualification ; il n'affirme pas que l'export, le sidecar ou le réimport existent. Référence : [contrat V0.3](../EMERALD_EXTENDED_COMPATIBILITY.md). Les dépendances #8/#9 et une implémentation d'export/réconciliation doivent être qualifiées avant toute campagne réelle.

## Préparation et états autorisés

Utiliser une ROM originale Émeraude FR BPEF légalement détenue, des supports autorisés et des copies de sauvegardes du joueur. Garder originaux intacts et hors dépôt ; identifier chaque copie, version, SHA-256, build et rapport dans un journal privé. Séparer cas synthétiques et privés. Noter l'état RTC sans diffuser de données personnelles. Vérifier capacité de restauration sur copies. Ne pas supposer qu'une sauvegarde brute Extended est portable.

| État | Transition autorisée après contrôles |
| --- | --- |
| V0 : copie vanilla de référence, position vanilla sûre | Import dans Extended sur copie. |
| E0 : import Extended cohérent, état complémentaire associé si applicable | Jouer et sauvegarder les scénarios sur copies. |
| E1 : progression Extended cohérente, y compris nouvelle carte | Export explicite par une fonction qualifiée vers position vanilla sûre. Préserver E1 et son état complémentaire. |
| V1 : export vanilla vérifié, sans IDs/objets/cartes inconnus | Ouvrir la copie sur ROM originale ; jouer une action documentée et sauvegarder. |
| V2 : sauvegarde originale issue de V1 | Réimport explicite avec rapprochement qualifié de l'état complémentaire correspondant. |
| E2 : réimport cohérent | Vérifier invariants, changements autorisés et absence de doublon ; conserver preuves privées. |

Une position « sûre » doit être déterminée et testée par l'implémentation ; aucune carte ou coordonnée n'est déclarée sûre ici. Un simple format 128 Kio ou une analyse PKHeX positive ne suffit pas à autoriser V1. Toute autre transition, notamment l'ouverture directe de E1 sur la ROM originale, est non qualifiée.

## Procédure

1. Enregistrer les hashes de V0 et de ses copies ; vérifier 131072 octets, les deux slots, les checksums et le slot chargé, puis réaliser une analyse PKHeX qualifiée. Documenter équipe, boîtes, inventaire, Panthéon, flags, position, RTC et identifiants sans exposer de données privées.
2. Importer une copie V0 vers E0. Vérifier les mêmes données et l'association éventuelle save/sidecar. Conserver un point de restauration distinct. Tester sauvegarde et reprise.
3. Produire E1 sur une copie, notamment en nouvelle carte, après combat et récompense puis, dans des scénarios distincts, échange et retour après défaite. Consigner toutes les modifications attendues. Sauvegarder séparément l'état Extended et son éventuel sidecar versionné.
4. Exporter E1 par la fonction qualifiée. Avant ouverture sur la ROM originale, contrôler V1 : position sûre, IDs et objets reconnus, intégrité, équipe, boîtes, inventaire compatible, Panthéon, flags et identifiants. Documenter les différences autorisées et les refus d'export. Analyser les Pokémon sans les modifier.
5. Ouvrir une copie V1 sur la ROM originale. Vérifier chargement, position et données. Réaliser une action identifiée, sauvegarder en V2 et vérifier de nouveau taille, slots, checksums et invariants. Conserver V1 et V2 distincts.
6. Réimporter V2 vers Extended avec le sidecar correspondant par la fonction qualifiée. Vérifier E2 : action vanilla conservée, progression Extended réconciliée, aucun Pokémon ni objet dupliqué ou perdu, aucune donnée écrasée silencieusement, identifiants et provenance inchangés. Répéter l'import pour vérifier son comportement documenté et éviter toute duplication.
7. Tester séparément sidecar absent, incorrect ou d'une autre version, sauvegarde interrompue, conflit save/sidecar, migration et retour de version. Vérifier refus ou récupération explicite, atomicité et restauration. Tester aussi les échanges réels dans les deux sens si le transport existe. Conserver les codes, les attentes, les résultats et les limites localement.

## STOP et reprise

STOP si l'export ou la réconciliation ne sont pas implémentés et qualifiés, si une copie ou un sidecar ne correspond pas, si l'état sûr n'est pas établi, si checksum/slot/identité est incertain, si un ID est inconnu, si une donnée disparaît ou se duplique, si une provenance devrait être falsifiée ou si l'original est menacé. Ne pas poursuivre la transition. Préserver les fichiers et preuves, documenter l'étape, puis reprendre depuis la dernière copie intègre après correction et nouvelle vérification. Un test absent est NOT MEASURED ; une dépendance manquante est BLOCKED ; un invariant violé est FAIL.
