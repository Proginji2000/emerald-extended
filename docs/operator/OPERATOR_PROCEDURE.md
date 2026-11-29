# Procédure opérateur unique — Emerald Extended (29 novembre 2026)

Deux commandes, deux comptes, aucune élévation Windows. Aucun mécanisme P21 existant ne permet de les remplacer :
`aw-gh-admin` est root-only (sudo de codex-qualif limité à `aw-gh`) ; la distribution `Ubuntu` n'est enregistrée que sous le compte `Quentin`, invisible de `p21-exec` ; le canal SYSTEM `admin-gate` est non installé et limité à Hyper-V/DISM.

## 1. Compte Windows `Quentin` — dans sa distribution WSL Ubuntu
    bash /mnt/c/P21Workspace/export-historic-android-env.sh
Dépose ROM FR (SHA-1 vérifié), `debug.keystore`, ancien APK et bundle git dans `C:\Users\Quentin\P21Export\emerald`, lecture accordée à `p21-exec` seul. Rien n'est modifié ni supprimé à la source. Communiquer ensuite le SHA-256 de `emerald-fr.gba` (dernière ligne utile de `SHA256SUMS.txt`) pour la vérification d'import.

## 2. Compte `codex-admin` sur VM9501
    sudo /usr/local/libexec/aw-gh-admin allow emerald-android
