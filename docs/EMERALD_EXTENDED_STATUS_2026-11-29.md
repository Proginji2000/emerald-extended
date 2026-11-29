# Emerald Extended — état de reprise (29 novembre 2026)

Branche de travail : `work/ee-lot1-20261129` (base : `fix/thor-runtime-feedback-20261123`, PR #7). Aucun merge sur `main`.

## FAIT (preuves)
- Dépôt : `main` @ d343277 (docs V0.3). Upstream Cer0-D : 10+ commits d'avance (0.5.0.4, Android 16, 50 PNJ, grotte 2D) — à qualifier par EE-003, rien d'intégré.
- Branches du fork : roadmap docs (21), map-display, visited-city, battle-speed, integration/ayn-thor-preview, tooling/android-fr-preflight (14), thor-runtime-feedback (23, PR #7).
- Thor `a83d49c2` joignable (ADB 5038, lecture seule) ; `com.cer0.emerald` et `com.cer0.emerald.dev` installés ; Dev = 0.5.0.3.
- Sur la Thor, les deux fichiers `emerald3ds.sav` du paquet Dev (131072 octets) appartiennent à `u0_a26 media_rw`, alors que l'application tourne en `u0_a142`.
- Code : `Port_WriteFlash` ouvre `r+b` ; un fichier lisible mais non inscriptible fait échouer chaque sauvegarde (« save write failed »).

## HYPOTHÈSE (EE-001 / #8)
La cause du « erreur de sauvegarde » est le propriétaire étranger du `.sav` importé. Non confirmé par `port.log` (`debug.txt` absent, aucune écriture faite sur la console).

## Correctif source (non testé sur Thor)
`CtrSave_ReclaimForeign` (`3ds_port/include/3ds_save_reclaim.h`) : sur EACCES/EPERM, copie le `.sav` dans un fichier de l'application, renomme l'original en `emerald3ds.sav.foreign-owner` (jamais écrasé ni supprimé), puis installe la copie. Test hôte `save_reclaim_test` : PASS (WSL gcc, 29/11/2026). Cible `make verify-save-reclaim`.

## BLOCKED
- APK Dev : VM9501 et WSL `p21-ubuntu` n'ont ni JDK, ni SDK/NDK Android, ni ROM FR. Aucune installation n'est autorisée sans demande. Entrées nécessaires : toolchain Android (ou machine qui la possède) et ROM BPEF livrée par le propriétaire.
- Issues/PR : lecture GitHub impossible (le broker n'a ni `issue` ni `pr` ; dépôt non enregistré, code 4). Contenu des issues #8/#9/#29 reconstitué depuis le backlog.
- Publication : `aw-gh-admin allow emerald-android` requis par `codex-admin`.

## NEXT ACTION
1. Propriétaire : livrer toolchain + ROM (ou compiler lui-même `preflight_fr.sh --build`), puis recette sur Thor avec `debug.txt`.
2. Lot 2/3 : audit Porymap, Poryscript, PKHeX.Core, pokeemerald-expansion, contrats d'ID et pilote Acte II (documents, sans production).

## Mise à jour (23h, 29/11/2026)
- Ressources historiques importées et vérifiées (SHA-256) dans p21-ubuntu ; copie intermédiaire supprimée.
- Préflight PASS ; APK Dev FR compilé depuis `bb0c2a6c` : 6a6d10d4…6b16, signé v3 avec la clé historique (même certificat que l'APK installé). Dépendances ajoutées dans p21-ubuntu : libpng-dev, liens `/opt/devkitpro/devkitARM/bin` vers les outils ARM Ubuntu, Python 3.13 (uv via pip, `build/venv`).
- Recette physique : `docs/operator/THOR_RECETTE_LOT.md` (non exécutée).
- GitHub : voir `docs/operator/BROKER_PUBLIC_FORK.md`.
