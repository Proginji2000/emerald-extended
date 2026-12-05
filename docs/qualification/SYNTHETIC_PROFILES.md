# Profils synthétiques — Emerald Dev

**Statut (2026-12-05) : `normal` et `limites` qualifiés en WSL (PKHeX.Core 26.10.18) : deux exécutions à graine égale produisent des fichiers et manifestes identiques, légalité `Valid`, toutes les attentes du tableau satisfaites ; profil `qualif` non couvert (reproductibilité non établie). Cela ne qualifie ni l'équilibrage ni le jeu réel.** Cause d'une non-reproductibilité corrigée : `SetMoveset()` de PKHeX n'est pas déterministe ; les capacités viennent désormais des quatre dernières du niveau (table d'apprentissage Gen III), en ordre stable. Ne jamais versionner de sauvegarde, manifeste ou rapport contenant des données privées. Les profils sont destinés exclusivement à `com.cer0.emerald.dev`. Ne pas utiliser le paquet de production.

## Objectif et limites

`normal` prépare une situation représentative pour explorer le chapitre pilote Passage face aux adversaires N.44–45 : Swellow N.38, Manectric N.39, Breloom N.38, Pelipper N.36, Mightyena N.37, Linoone N.40 ; 5 000 unités d'argent ; 3 Potions, 2 Super Potions et 10 Poké Balls. Les poches objets, Balls, baies et le PC sont vidés avant ajout ; les objets clés et CT/CS sont conservés pour ne pas effacer les prérequis de progression. L'équipe et les boîtes de la base sont remplacées. La progression, les drapeaux et la position restent ceux de la base : choisir une base **synthétique** déjà placée au bon endroit. Les copies dans les deux slots sont identiques, sauf compteurs.

Ces données ne prouvent ni difficulté réelle, ni accessibilité, ni équilibrage. Le niveau ne suffit pas : capacités, tactiques, parcours, ressources conservées, état des drapeaux et compétences des joueurs changent le résultat. La fixture vide du script ne place pas le joueur au chapitre Passage. La validation d'équilibrage exige des essais en jeu, plusieurs profils de joueurs et une analyse distincte. Un résultat `Valid` PKHeX ne prouve ni provenance, ni fonctionnement en jeu, ni légalité de l'ensemble de la progression.

`qualif` reste sur son chemin historique N.45 et conserve ses ressources. **Limite : ce chemin utilisait déjà l'aléa interne de PKHeX ; il n'accepte pas effectivement de graine et sa reproductibilité n'est pas établie.** Il ignore les arguments supplémentaires : ne pas croire que `--seed` ou `--manifest` s'y appliquent. Garantir son SHA à graine donnée demanderait une modification spécifique et sa qualification ; aucune valeur SHA antérieure n'a été fournie ici.

## Génération et manifeste

Sur une machine autorisée disposant de .NET 10 et du paquet épinglé, utiliser des chemins privés hors dépôt et des noms de sortie inexistants :

```sh
dotnet build tools/qualification/profile_gen/profile_gen.csproj -c Release
PG=tools/qualification/profile_gen/bin/Release/net10.0/profile_gen.dll
dotnet "$PG" normal /chemin/prive/base.sav /chemin/prive/normal.sav --seed 1346458451 --manifest /chemin/prive/normal.json
dotnet "$PG" limites /chemin/prive/base.sav /chemin/prive/limites --seed 1346458451 --manifest /chemin/prive/limites.json
```

La graine est un entier décimal non signé sur 32 bits ; sa valeur par défaut est `0x50415353`. PID et IV sont dérivés du générateur Gen III ; chaque Pokémon créé est soumis à `LegalityAnalysis.Valid`. La génération échoue si une rencontre légale manque. Pour `normal` et `limites`, le générateur refuse une sortie existante, un lien symbolique dans le chemin ou une sortie détectée dans un dépôt Git. Il ne faut toutefois jamais considérer cette garde comme une garantie contre les montages ou alias de chemins. Ne pas placer le fichier d'entrée dans le dépôt non plus.

Le traitement des poches s'appuie sur le [format de sac Émeraude publié par PKHeX](https://github.com/kwsch/PKHeX/blob/master/PKHeX.Core/Items/Bags/PlayerBag3E.cs). Cette source suit la branche amont et ne prouve pas la compatibilité avec le paquet épinglé : celle-ci reste à vérifier par compilation et lecture des sorties.

Le JSON est émis sur stdout et, si demandé, dans le manifeste : graine, noms, attentes, SHA-256, espèce, niveau, PV et légalité de chaque Pokémon. Pour les fichiers volontairement invalides, la liste décrit l'image saine de référence ; elle ne prétend pas que le fichier corrompu est lisible. Le SHA porte toujours sur les octets réellement écrits. Une erreur pendant la génération peut laisser des fichiers partiels : les conserver pour diagnostic ou les supprimer manuellement avant une nouvelle tentative avec des noms libres.

## Cas limites et attentes de `pkhex_check`

Les attentes ci-dessous sont des hypothèses de test, pas des résultats mesurés. `PASS` signifie structure acceptée et Pokémon vérifiés valides ; `ERROR` signifie que le contrôleur refuse l'image, pas nécessairement que le jeu la refuse.

| Fichier | Situation | Attendu |
| --- | --- | --- |
| `01_un_pokemon_ko.sav` | Un seul Pokémon légal à 0 PV ; aucun emplacement supplémentaire. L'équipe strictement vide n'est pas considérée comme situation jouable valide. | PASS |
| `02_equipe_et_boites_pleines.sav` | 6 Pokémon et 14 boîtes de 30, par duplication synthétique légale. | PASS |
| `03_sac_plein.sav` | 30 objets différents dans la poche objets, Potion absente : tester une récompense Potion unique. | PASS |
| `04_argent_max.sav` | 999 999 unités. | PASS |
| `05_argent_zero.sav` | Zéro unité. | PASS |
| `06_slot_zero_plus_recent.sav` | Slot physique 0 au compteur 2, slot physique 1 au compteur 1. Le slot 0 doit être sélectionné : l'ordre physique est inversé. | PASS |
| `07_compteur_modulo.sav` | Slot 0 à 2³²−1, slot 1 à 0 : sélection attendue du slot 1 après débordement. | PASS |
| `08_slot_actif_corrompu.sav` | Checksum du slot 1 le plus récent invalide ; slot 0 ancien complet. | ERROR |
| `09_checksums_invalides.sav` | Secteur invalide dans chacun des deux slots. | ERROR |
| `10_tronque.sav` | Un octet de moins que 131 072. | ERROR |

Le slot « actif » n'est pas un marqueur indépendant du compteur : déclarer simultanément actif et plus ancien est ambigu. Le cas 06 inverse donc l'ordre physique et teste la sélection par compteur. Pour le cas 08, l'attente `ERROR` reflète le désaccord documenté entre le contrôleur et PKHeX ; il ne valide pas la récupération du jeu. L'attente du cas modulo doit être confrontée à PKHeX 26.10.18 et au moteur réel.

Depuis le poste coordinateur autorisé, `tools/qualification/run_profiles.sh [journal]` utilise `tools/p21/wsl_run.sh`. **Attention : ce lanceur existant supprime et recrée `~/ee-run` dans WSL avant extraction.** Vérifier au préalable que ce répertoire ne contient aucun travail à conserver. Dans WSL, le script construit les trois outils, crée une base synthétique temporaire, exécute deux fois les nouveaux profils avec la même graine, compare tous les fichiers et manifestes, puis confronte chaque résultat et code de sortie à la table ci-dessus. Il vérifie les SHA, la légalité rapportée, les niveaux, le K.O. et le nombre de Pokémon du cas plein. Les fichiers temporaires sont supprimés à la fin. Un échec est bloquant pour la qualification ; le code 0 du script n'est pas une acceptation de l'équilibrage ni du déploiement. Ne pas enregistrer un journal dans le dépôt s'il contient des données privées.

## Installation manuelle sur Dev, après autorisation

1. Vérifier l'appareil, le paquet exact `com.cer0.emerald.dev`, la version Dev et la destination. Ne jamais cibler `com.cer0.emerald`.
2. Arrêter le paquet Dev avec `adb shell am force-stop com.cer0.emerald.dev`. Conserver hors dépôt une sauvegarde lisible et vérifiée de toutes les sauvegardes Dev existantes, ainsi que des fichiers `.clock`, `.clock.bak` et autres sidecars pertinents. Calculer leurs SHA-256. Si une copie est illisible ou une restauration impossible, **STOP** avant remplacement.
3. Vérifier le profil local : taille, SHA-256 du manifeste et résultat attendu de `pkhex_check`. Les cas `ERROR` servent aux essais de récupération contrôlés seulement ; ne pas les présenter comme des sauvegardes jouables.
4. Pousser le profil par `adb push` vers un chemin temporaire distinct, sans écraser un fichier existant. Un fichier créé par `adb push` appartient à `shell` et peut être lisible sans être inscriptible par l'application. Ne pas le copier directement par-dessus le fichier actif.
5. Si `run-as com.cer0.emerald.dev` est disponible et que l'application peut accéder à la destination, faire créer par ce contexte un **nouveau fichier temporaire** dans le répertoire Dev, à partir du fichier poussé. Vérifier son propriétaire et comparer son SHA-256 au SHA local. Si création, accès, propriété ou comparaison échoue, **STOP** ; chercher un mécanisme d'import Dev qualifié. Ne pas changer les permissions ni le propriétaire par `chmod` ou `chown`.
6. Après sauvegarde et vérification, remplacer le fichier Dev ciblé par le fichier temporaire créé par l'application, via le même contexte et uniquement si le renommage dans ce répertoire est autorisé. Vérifier de nouveau le SHA-256 du fichier cible avant de démarrer. Conserver le point de restauration et les sidecars. Si le système ne permet pas cette procédure, **STOP** sans contournement de permissions.
7. Lancer Dev et observer le chargement, l'écriture et la reprise. Une sauvegarde en jeu peut changer le SHA : comparer avant lancement, puis sauvegarder et vérifier séparément l'état après jeu. En cas d'échec, arrêter Dev et restaurer la copie vérifiée par une procédure autorisée.

La recette du 30 novembre signale des sauvegardes Dev illisibles par ADB et un import non encore mesuré. Le mécanisme de récupération de propriétaire étranger dépend de la version installée : ne pas supposer qu'il est disponible ou qu'il garantit la conservation d'une sauvegarde illisible. Aucun changement de permissions global n'est nécessaire ni autorisé par cette procédure.
