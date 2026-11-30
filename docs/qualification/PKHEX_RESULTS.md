# EE-021 — Résultats PKHeX sur fixtures synthétiques

**Statut : PARTIAL.** Outillage et cas synthétiques MESURÉS ; qualification EE-021 NON acquise (voir « NOT MEASURED »). Rejouer : `tools/qualification/run_qualification.sh [journal]` (tout s'exécute dans WSL `p21-ubuntu` via `tools/p21/wsl_run.sh` ; fixtures temporaires supprimées en fin de run, jamais versionnées).

## Environnement mesuré (2026-11-30)
- WSL2 Ubuntu (noyau 6.18.58.1-microsoft-standard-WSL2), SDK .NET 10.0.404, `PKHeX.Core` 26.10.18 (nupkg SHA-256 `ec4344a49d90da826d23b21613bbb91f1aeb6e2e173ca6bf2f51567a5858d5e4`).
- Outils : `tools/qualification/fixture_gen`, `tools/qualification/pkhex_check` (schéma `ee-pkhex-check-v1`), `run_qualification.sh` + `wsl_inner.sh`.

## Cause racine des échecs antérieurs (FAIT, source PKHeX `SaveUtil.GetVersionG3SAV`, lue en ligne et confirmée par exécution)
1. Détection Émeraude : octet 0xAC du secteur 0 hors {0,1} **et** au moins un octet non nul dans `[0x890,0xF2C)` du secteur 0 ; sinon `SAV3RS`. Les images précédentes n'avaient que 0xAC → RS. Correctif : `BattleFrontier.battlePoints` (0xEB8, `global.h` de pokeemerald) = 1.
2. `BlankSaveFile.Get(E)` renvoie `Data.Length == 0` (mesuré) : `Write()` lève `ArgumentOutOfRange`. Le générateur construit donc l'image brute lui-même.
3. « OT Name too short » : le nom du dresseur doit être initialisé à 0xFF (sinon octets 6-7 = 0 → `Japanese=true`). Avec cela le starter statique `EncounterStatic3` (Treecko, Route 101) est `Valid`.
4. PKHeX choisit le slot par compteur non modulaire (`SAV3BlockDetection.CompareFooters`, 0xFFFFFFFF = non initialisé) et ne vérifie pas les checksums à la détection ; `pkhex_check` compare donc son slot au champ privé `SAV3.ActiveSlot` (réflexion) : désaccord = ERROR.

## Résultats réels (extrait du run, `ALL EXPECTATIONS MET`)
```
OK  valid_empty.sav               PASS_STRUCTURE_ONLY/PASS_STRUCTURE_ONLY  rc 0/0  pokemon=0
OK  valid_empty_slot0_newest.sav  PASS_STRUCTURE_ONLY/PASS_STRUCTURE_ONLY  rc 0/0  pokemon=0
OK  valid_starter.sav             PASS/PASS  rc 0/0  pokemon=1      (Treecko, EncounterStatic3 loc 16 L5)
OK  valid_wild.sav                PASS/PASS  rc 0/0  pokemon=1      (Zigzagoon, EncounterSlot3 loc 16 L2)
OK  invalid_forged.sav            FAIL/FAIL  rc 1/1  pokemon=1      (Mew forgé)
OK  neg_truncated.sav             ERROR/ERROR rc 2/2  Taille attendue : 131072 octets.
OK  neg_checksum_active_slot.sav  ERROR/ERROR rc 2/2  Désaccord de slot : outil=0, PKHeX=1.
OK  neg_checksum_both_slots.sav   ERROR/ERROR rc 2/2  Aucun slot complet et cohérent.
OK  neg_equal_counters.sav        ERROR/ERROR rc 2/2  Compteurs de slots ambigus ; sélection impossible.
OK  absent.sav                    ERROR/ERROR rc 2/2  FileNotFoundException
```
Sortie JSON (extraits) : starter `"status": "PASS", "detected_type": "SAV3E", "pkhex_active_slot": 1, "species": 252, "valid": true, "details": "Legal!"` ; forgé `"status": "FAIL", "species": 151, "valid": false, "details": "Invalid Move 2: Invalid Move.\nInvalid: Unable to match an encounter from origin game.\nInvalid: Current level is below met level."`.

## NOT MEASURED / limites
- Aucune sauvegarde Émeraude FR réelle, aucune sauvegarde produite par Extended ni par la ROM : le gate de version n'est validé que sur images synthétiques. Une vraie sauvegarde dont la zone `[0x890,0xF2C)` serait entièrement nulle serait refusée (PKHeX la classe RS) : comportement sur sauvegardes réelles inconnu.
- Fixtures aléatoires (PID/IV générés par PKHeX) : SHA-256 différents à chaque run ; seuls statuts et codes sont stables.
- « PASS » = règles PKHeX uniquement, pas de provenance ; `PASS_STRUCTURE_ONLY` n'est pas une preuve de légalité.
- Non couverts : checksum interrompu/écriture partielle, rotation des secteurs, compteur modulo 2³² (wrap 0xFFFFFFFF→0, où PKHeX et l'outil diffèrent par conception), secteurs permutés, ID répété ou hors plage, signature invalide, tailles 0/131071-seule/131073, boîtes PC, œufs, objets, stockages hors équipe/boîtes, les 4 derniers secteurs (HoF/e-Reader), langues autres que FR, aller-retour vanilla↔Extended, échanges réels.
- Seuls 2 Pokémon légaux (1 statique, 1 sauvage) ont été produits ; la matrice 386 espèces n'a aucun résultat PKHeX (voir `MATRIX_STATUS.md`).
- Le contrôle sur ROM/émulateur reste à faire : l'acceptation de l'image synthétique par le jeu n'est pas démontrée.
