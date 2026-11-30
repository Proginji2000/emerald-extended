# Recette physique AYN Thor — 30 novembre 2026 (partielle)

Autorisation : installation de l'APK Dev et recette via ADB (utilisateur, 30/11/2026). Console `a83d49c2`, paquet `com.cer0.emerald.dev`.

## Faits mesurés
| Contrôle | Résultat | Preuve |
| --- | --- | --- |
| Intégrité APK avant installation | PASS | SHA-256 `b59519b2…dce` identique au build (WSL) et à la copie poussée |
| Certificat de signature | PASS | digest `d16f7657…389b` identique à l'APK installé (sauvegardé : `installed-base.apk` = APK historique `19313682…b3b9d`, rollback possible) |
| `adb install -r` | PASS | `Success`, versionCode 50003, `lastUpdateTime 2026-11-30 08:22:44` ; officiel `com.cer0.emerald` non touché |
| Sauvegarde des données Dev | PARTIEL | `settings.txt`, `plates.bin`, `followers/` copiés ; **les deux `.sav` ne sont lisibles par aucun compte ADB** (voir ci-dessous) |
| Hypothèse « propriétaire du `.sav` » (#8) | **CONFIRMÉE** | `ls -ln` : uid 10026, gid 1023 (media_rw), mode 660, 131072 octets. Avec `run-as com.cer0.emerald.dev` (uid 10142) : lecture refusée, écriture refusée, création dans le dossier parent permise, **renommage permis** (test réversible sur le `.sav` externe, restauré). Un fichier poussé par `adb push` (uid 2000, 644) est lisible mais non inscriptible par l'application. |
| Nouveau comportement | NON MESURÉ | après l'installation l'application demande la ROM (fenêtre « Choisir la ROM ») ; le push de la ROM FR n'a pas abouti : ADB est passé `offline` à 08:26 |

## Conséquence code
Le premier correctif (copie puis remplacement) ne couvrait que les fichiers lisibles. Ajout f0fc148 : un `.sav` illisible pour cause de propriétaire étranger est **renommé** (`.sav.not-emerald`) et une nouvelle sauvegarde est créée. Import fiable : pousser le `.sav` par `adb push` (lisible), ou le placer via un outil qui crée le fichier au nom de l'application.

## Reste à faire (ADB offline)
Pousser la ROM (`dev_rom.sh`), vérifier `port.log` (`save set aside`, `save re-owned`), sauvegarde en jeu, fermeture/reprise, import/restauration, carte progressive, vitesses combat, L/R et ZL/ZR, jour/nuit. L'écran de jeu est le display `4630946441858561667` (`screencap -d`).
