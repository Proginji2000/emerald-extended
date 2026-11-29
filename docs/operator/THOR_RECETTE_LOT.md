# Lot unique de recette physique — AYN Thor (à exécuter UNIQUEMENT après autorisation explicite)

**Artefact** : `emerald-android-dev-0.5.0.3-bb0c2a6c.apk` (p21-ubuntu `~/archive/apk-dev/`), SHA-256 `6a6d10d4f92723c1c190585caecbf8aac0083251bf72d2ec0263b6438e136b16`, paquet `com.cer0.emerald.dev`, versionCode 50003 (identique à l'APK installé : `adb install -r` accepté), signature v3 vérifiée, certificat SHA-256 `d16f7657…389b` **identique** à l'APK historique (mise à jour sur place, données conservées). Révision source `bb0c2a6c` (contient f71566c, correctif sauvegarde).
**Hors périmètre** : `com.cer0.emerald` (officiel) et ses données ne sont ni désinstallés, ni lus, ni modifiés.

## Étapes (ADB `-P 5038 -s a83d49c2`)
1. Sauvegarde préalable, lecture seule vers `C:\P21Workspace\thor-backup\` : `adb pull /sdcard/Android/data/com.cer0.emerald.dev/files/fr/sdmc/3ds/emerald3ds` (les deux `.sav`, `settings.txt`). Contrôler les tailles (131072 octets par `.sav`).
2. Créer `debug.txt` vide dans le dossier Dev (journal `port.log`) : `adb shell touch …/emerald3ds/debug.txt`.
3. `adb install -r` de l'APK Dev (jamais `uninstall`, jamais `pm clear`).
4. Lancer, importer/charger la sauvegarde, sauvegarder en jeu, quitter, relancer.
5. Lire `port.log` : lignes `save loaded but not writable`, `save re-owned`, `save write failed`, `errno=` (cause réelle de #8 : confirme ou infirme l'hypothèse du propriétaire).
6. Tests PR #7 : carte progressive/compteur `VILLES n/16`, ZL/ZR en combat et sur le terrain, jour/nuit, deux écrans.
7. Retour : réinstaller l'APK historique (`~/archive/emerald-android-dev-0.5.0.3.apk`, même signature) et restaurer les sauvegardes depuis l'étape 1.
STOP : appareil non `a83d49c2`, signature différente, taille de `.sav` ≠ 131072 ou 131088, tout écran de perte de sauvegarde.
