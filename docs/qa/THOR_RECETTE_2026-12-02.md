# Recette Thor — Aube (2026-12-02)

Console `a83d49c2`, paquet `com.cer0.emerald.dev`, APK ee 0.5.0.4 (SHA-256 `e7c08cce…7344`), pak Aube installé. Officiel `com.cer0.emerald` non touché. Sauvegardes et captures : privées (`C:\P21Workspace\thor-backup\`, `/tmp/thor_shots`), non publiées.

## Résultats

| Contrôle | Statut | Preuve |
|---|---|---|
| Accès à Aube | PASS | Connexion au bord **ouest** de la Route 101 (`left`, offset 6, lignes ~15–17), transition sans couture dans les deux sens |
| Guide, panneau, dresseur GAMIN | PASS | Dialogues affichés ; défi à la vue ; combat à 2 Pokémon, victoire, dialogue de fin |
| Combats sauvages, gain de niveau | PASS | Poussifeu N.5 → N.7 |
| Sauvegarde dans Aube + reprise après arrêt forcé | PASS | `.sav` réécrit (index/durée 14:04) ; « Continuer » ramène à la même position |
| Rendu 2D | PASS | Captures |
| Rendu voxel | PASS | Voxel affiché dans Aube sans précompilation : construit à l'exécution (« builds … rays », 0 missing, aucune erreur). L'exclusion des cartes atelier de `vtree` est volontaire |
| Vitesse de combat L/R | PASS | `settings: battle_speed=6` puis `8` au journal |
| Jour/nuit AUTO | PASS (observé) | Teinte de nuit visible à 21:33 ; une transition jour→nuit complète n'a pas été chronométrée |
| PKHeX 26.10.18 | PASS | Équipe : espèce 255, `Legal!` ; statut outil `ANALYZED_UNQUALIFIED` |
| Import d'un `.sav` poussé par adb | **FAIL (P2)** | Voir ci-dessous |

## Défauts

- **P2 — second import refusé.** Une copie `.foreign-owner` existait déjà ; le reclaim est refusé par conception, la sauvegarde reste non inscriptible : « Erreur de sauvegarde » (`write failed errno=13`) et message de journal au `errno` périmé. Correctif : `p21/save-reclaim-numbered-20261202` (fork emerald-android, e31aaad), noms `.foreign-owner`, `.2` … `.9`, jamais d'écrasement ; test `save_reclaim_test` PASS (WSL). Non reconstruit en APK, non requalifié sur la console. Contournement : déplacer l'ancien `.foreign-owner` via adb.
- **P3 — à reproduire.** Après voxel OUI→NON puis jour/nuit AUTO→NON, le rendu est resté voxel jusqu'à la relance.
- **P3 — non reproduit.** Une première tentative de sauvegarde dans Aube a affiché « sauvegardé » (durée 47:17) sans modifier le `.sav`. Les deux confirmations (SAUVER > OUI > OUI remplacer) sont ensuite fonctionnelles.
- **P3 — corrigé en source.** Le panneau d'Aube disait « ouest » (Route 101 est à l'est). Corrigé dans `pack.json` (734b53e) ; le pak installé garde l'ancien texte jusqu'au prochain build.

## Limites

Non mesurés : ZL/ZR séparément de L/R, export Gen III vers un cartouche réel, cycle jour/nuit complet. Rien de la migration (gel de lignée, registre) n'est implémenté côté C.
