# C2.4 — reprise d'intégration, 4 décembre 2026

**Statut : BLOCKED.** Aucun accès externe n'est livré. La balise vérifiée de C2.3 est décrite dans le récit mais aucun producteur jouable de cet état n'a été identifié dans les packs présents. Le panneau ne démontre pas une bride. L'arbre moteur local trouvé est incomplet. Ne pas qualifier cette scène en jeu.

## Contrat de liaison à réaliser

La scène possède `balise_verifiee` (`flag:0x0124`, natif `0x4B7`) : Bastien refuse l'invitation tant que ce flag est faux. Cette garde ne protège pas la porte physique du quai vers la galerie : une future entrée extérieure doit aussi exiger ce flag. Le flag n'est posé par aucun script du pack. Ne pas le poser à l'arrivée, ni assimiler la fin de Passage à la vérification de la balise : la pose doit suivre l'inspection du trajet et du retour de C2.3.

Correctif d'intégration proposé, à réaliser dans les sources du chapitre, après disponibilité de C2.3 et d'un arbre complet :

1. Dans la fin réelle de la vérification C2.3, poser le flag natif `0x4B7` une fois le trajet de contrôle et son retour confirmés. Garder `0x0124` déclaré uniquement dans `scene_c24` : l'apply interdit l'appropriation d'une clé pilote par deux packs. L'appel natif inter-pack doit être qualifié à l'intégration ; il n'est pas un mécanisme de partage validé par le DSL.
2. Dans `passage/pack_v2.json`, ajouter sur `EePassage` ou `EeAnnexe` un point d'interaction accessible, dont le script vérifie `0x4B7` avant un warp vers `MAP_EE_C24_QUAI` aux coordonnées `(12, 11)` ; sinon afficher une attente. Ces coordonnées de destination sont libres dans le JSON de C2.4, mais leur placement moteur reste à vérifier. Les coordonnées du point de départ sont à choisir après contrôle des événements et du rendu de Passage.
3. Ajouter un retour depuis le quai vers une case sûre du point de départ. Le garder libre même si l'état change. Vérifier les deux sens, le chargement des cartes et les états de sauvegarde sur Thor.
4. Ne pas appliquer un pack de liaison autonome en l'état : `ee_quest` ne reconnaît une destination de warp scripté externe que si sa constante est présente dans l'arbre ; les adaptateurs ciblent des cartes existantes et l'ownership refuse une deuxième déclaration de `flag:0x0124`. Un fragment non exécutable serait trompeur. Il faut une solution d'intégration ou une extension du contrat inter-pack, puis la valider sur une copie d'arbre complète.

## Identifiants : inventaire, pas une preuve d'absence de collision

| Périmètre | Clés logiques | Natifs selon `native_ids.json` | Constat |
|---|---|---|---|
| C2.4 : pierre, bride, rigole, copie | flags `0x0120–0x0123` | `0x4B3–0x4B6` | Déclarés dans le pack |
| C2.4 : balise vérifiée | flag `0x0124` | `0x4B7` | Réservé ; aucun producteur dans le pack |
| C2.4 : réserve restante | flags `0x0125–0x012F` | `0x4B8–0x4C2` | Non utilisés par C2.4 |
| C2.4 : réserve variables | vars `0x0104–0x0105` | `0x40DC`, `0x40E5` | Non utilisées |
| Anse | flags `0x0110–0x0111`, var `0x0102` | — | Hors périmètre, non utilisés |
| Arène | flags `0x0130–0x013F`, vars `0x0106–0x0107` | — | Hors périmètre, non utilisés |
| Passage | flags `0x0150–0x015A`, vars `0x010A–0x010B` | — | Hors périmètre, non utilisés |
| Cartes | groupe Extended, numéros déclarés 21 et 22 | — | **Collision déclarée :** la maquette `act2_level/ch02_pack.json` utilise aussi 21. Vérifier le registre et l'ordre réel avant intégration. |

Le relevé des exemples ne démontre pas l'absence de collision avec les autres worktrees ou packs appliqués. `ee_ids.py verify` sur l'arbre incomplet avec `--repo .` échoue notamment en signalant les propres entrées de `native_ids.json` comme références ; il ne valide pas les IDs. L'audit historique `docs/workshop/NATIVE_ID_AUDIT.md` décrit un autre état d'arbre et ne remplace pas un contrôle actuel.

## Bride et vérifications à reprendre

Le symbole `P` est la métatuile General 3, un panneau : sa ressemblance avec une bride métallique n'est pas établie. La conserver comme brouillon, sans la qualifier ni inventer d'asset. Le rendu `ee.py render-2d` a échoué faute de PIL ; l'arbre trouvé ne contient pas non plus le port ou le layout de cette galerie. Aucun PNG n'est joint. Sur une copie préparée avec les ressources disponibles, appliquer le pack puis rendre `EeC24Galerie` hors dépôt ; inspecter la bride et, si nécessaire, choisir des métatuiles réellement visibles. Ne pas versionner de rendu issu de la ROM.

Rejouer `ee.py validate --strict --tree <copie complète>`, `ee_ids.py verify ... --tree <copie complète> --repo <dépôt>` après résolution des références auto-signalées, puis `apply` et `build` sur copie. Tester accès, refus, retour, ordre des inspections, copie, persistance, textes et visuel sur Thor. Un code zéro n'est pas une acceptation.
