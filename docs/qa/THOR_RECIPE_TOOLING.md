# Outillage de recette AYN Thor

Ces outils concernent exclusivement `com.cer0.emerald.dev`. Toute autre valeur de `THOR_PACKAGE`, notamment le paquet officiel, est refusée avant appel ADB. Ne les utilisez que sur une console et une sauvegarde dont la recette est autorisée. Les captures, journaux et sauvegardes peuvent contenir des données sensibles : conservez les preuves hors du dépôt et selon les règles de votre environnement.

## Prérequis et transport

Il faut Bash, Python 3, `timeout`, `sha256sum`, `realpath`, `ssh` et les utilitaires GNU courants. Le transport par défaut exécute sur le PC accessible par `ssh pc-principal` :

```text
C:\ProgramData\P21\platform-tools\adb.exe -P 5038 -s a83d49c2 <commande>
```

Le shell distant étant Windows `cmd`, les filtrages sont faits localement. Les captures passent par `adb exec-out`. Pour `pull` et `push`, le fichier transite par un fichier temporaire Windows aléatoire : PowerShell lance ADB, transmet les octets via SSH et supprime le temporaire en fin d'opération. Une interruption brutale peut empêcher ce nettoyage ; vérifiez le dossier temporaire Windows si un transfert est interrompu. Aucune commande `install`, `uninstall`, `pm`, `settings`, `reboot` ou `root` n'est utilisée.

Les identifiants de capture sont découverts à chaque appel via SurfaceFlinger : port 131 en haut et port 132 en bas. Le tap utilise l'identifiant **logique** de `Screen-2` trouvé dans `dumpsys display`, différent de l'identifiant de capture. Une sortie absente, ambiguë ou différente du format reconnu provoque un échec. Il faut alors examiner les sorties réelles avant d'adapter le parseur ; ne remplacez pas la découverte par des identifiants supposés fixes.

## Utilisation

Depuis la racine du worktree, choisir un dossier hors dépôt :

```bash
preuves=/tmp/thor-recette
mkdir -p "$preuves"
tools/thor/thor_shot.sh "$preuves"
tools/thor/thor_input.sh key a
tools/thor/thor_input.sh tap 393 1010
tools/thor/thor_input.sh move up 2 right
tools/thor/thor_collect.sh "$preuves"
tools/thor/thor_save.sh pull "$preuves"
tools/thor/thor_save.sh push /chemin/vers/sauvegarde.sav "$preuves"
```

Chaque capture crée un sous-dossier horodaté unique avec les deux PNG, `SHA256SUMS` et `manifest.json`. Les fichiers produits sont refusés dans le dépôt. Les captures temporaires du contrôle d'entrée sont créées dans `/tmp`, puis supprimées.

Les touches acceptées sont `up`, `down`, `left`, `right`, `a`, `b`, `start`. Le tap utilise les coordonnées natives de l'écran bas, dans les limites 1240 × 1080. Pour `move`, indiquez la direction cible, le nombre de cases (1 à 100), puis la direction actuelle du personnage. Si les directions diffèrent, une pression supplémentaire sert au tour sur place ; sinon aucune pression supplémentaire n'est ajoutée. Les pressions sont espacées d'une seconde. Une touche perdue, un obstacle, un PNJ ou une orientation initiale incorrecte peuvent invalider le résultat.

Après chaque entrée, le script compare une capture avant et des captures après, pendant une fenêtre bornée. Aucun changement avant expiration produit un code non nul. **Un changement ne prouve pas l'action demandée** : une animation peut aussi modifier l'image. Confirmez visuellement la position et le nombre de cases ; sur la capture haute, une case mesurée correspond à 72 pixels. `THOR_WAIT_SECONDS` vaut 8 par défaut (1 à 60) et `THOR_POLL_SECONDS` vaut 1 (1 à 10). Chaque appel ADB a son propre délai, donc la durée totale peut dépasser la fenêtre d'observation. `THOR_COMMAND_TIMEOUT` vaut 20 secondes (1 à 300), y compris pour chaque transfert.

La collecte enregistre les données du paquet, la version, les dates, le SHA-256 de `base.apk`, la liste des tombstones si accessible, les entrées dropbox `data_app_native_crash` et les 2 000 dernières lignes logcat filtrées localement sur le paquet et les termes de crash. Si `sha256sum` est absent sur Android, l'APK est transféré temporairement dans le dossier de preuves pour calculer son empreinte, puis supprimé. La collecte retourne un code non nul si une partie demandée échoue ; les fichiers déjà obtenus sont conservés. Les journaux de crash peuvent concerner d'autres processus : contrôlez-les avant partage.

La commande `pull` conserve la sauvegarde et son empreinte. La commande `push` arrête d'abord l'application dev, copie la sauvegarde actuelle et son empreinte dans un dossier horodaté, puis pousse la sauvegarde fournie vers le seul chemin autorisé :

```text
/sdcard/Android/data/com.cer0.emerald.dev/files/fr/sdmc/3ds/emerald3ds/emerald3ds.sav
```

Elle relit le fichier distant et compare son SHA-256 à celui du fichier transmis. En cas d'échec après le push, la sauvegarde initiale reste dans `avant.sav` ; contrôlez l'état avant toute nouvelle action. La vérification de l'empreinte ne prouve pas que le jeu sait charger la sauvegarde.

## Tests sans console

```bash
bash -n tools/thor/*.sh tools/thor/tests/*.sh
tools/thor/tests/test_thor_tools.sh
```

`THOR_ADB_CMD` permet d'injecter une commande ADB de test, sous forme de mots séparés par des espaces, sans interprétation shell ni guillemets imbriqués. Le faux ADB des tests simule les sorties et les transferts localement ; ces tests ne valident pas SSH, PowerShell, les formats réels Android, ni les temps et entrées sur la console. L'utilisation effective sur l'appareil doit être qualifiée séparément.
