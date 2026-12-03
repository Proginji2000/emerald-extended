# Atlas proposé du monde de l’Acte II

**Statut : proposition à valider.** Les noms nouveaux et le plan ne sont pas approuvés. Le [graphe](../../../tools/workshop/examples/act2_world/world_graph.json) décrit des secteurs et des trajets composites, pas des coordonnées ni des connexions physiques certifiées. Il ne contient aucun texte du jeu. Les références de conception sont la bible Acte II, `ACT_STATES_AND_WORLD_GRAPH.md`, `ID_ALLOCATION.md`, `POKENAV_EVOLUTION.md`, la charte de level design et `PASSAGE_LEVEL_DESIGN.md`.

## Contrat et limites

**FAIT.** Le contrat est `G_I = G0(v)` et `G_II = G0(v_postgame) + ajouts`. `G0` désigne toutes les connexions et gardes vanilla, y compris intérieurs et transports. Il n'a pas été extrait ni comparé ici. Les arêtes `vanilla_abstract` illustrent seulement des trajets entre secteurs ; elles ne sont ni exhaustives ni nécessairement directes. Les prédicats `vanilla_acces_*` sont des inconnues à résoudre dans le moteur, pas des règles attestées. Le contrôle automatisé ne prouve donc pas l'intégrité de la campagne originale.

**FAIT.** Le pilote réalisé dans `PASSAGE_LEVEL_DESIGN.md` relie Rosyères à R par warp scripté après acceptation et fin de Ligue. R mène à l'ouvrage D ; l'annexe possède un retour et une sortie vers R. Le plan antérieur depuis Clémenti est dépassé. La vérification présente modélise le consentement, et suppose que l'état II implique la fin de Ligue. Elle ne teste pas le pack ni le moteur.

**HYPOTHÈSE.** Les sites nouveaux ont une sortie gratuite et permanente vers leur entrée. L'ancre de repli Bourg-en-Vol est une intention abstraite, pas un warp résolu. Valider pour chaque point les soins, PC, défaite, Téléport, sauvegarde et retour sans CS ni objet. Les secteurs vanilla restent accessibles suivant leurs propres règles ; seules les missions II sont verrouillées.

| Phase | Zones et accès proposés | Verrou de mission | Arène de référence | Localité ou zone nouvelle proposée |
| --- | --- | --- | --- | --- |
| Prologue | Bourg-en-Vol, Rosyères, Route du Passage, ouvrage et annexe | Acceptation II ; annexe après relevé | — | Route du Passage, ouvrage, annexe |
| 1 | Clémenti, routes 102–104, chemins secondaires | Rapport du pilote | Norman | Secteur de mission de Clémenti |
| 2 | Chenaux 105–109, Myokara, Grotte Granite | Maîtrise 1 ; traversée locale accompagnée sans CS, à qualifier | Bastien | Anse des Balises |
| 3 | Mérouville, route 115, littoral | Maîtrise 2 | Roxanne | Mine du Sillage |
| 4 | Routes 113–114, Vermilava | Maîtrise 3 ; branche indépendante de 5 | Adriane | Col des Cendres |
| 5 | Route 111, Lavandia, New Lavandia | Maîtrise 3 pour l’enquête ; maîtrise 4 pour la remise M5 | Voltère | Relais des Courants |
| 6 | Routes 119–120, Institut Météo, Cimetronelle | Maîtrises 4 et 5 | Alizée | Sentier des Brumes |
| 7 | Nénucrique, chenaux, Algatia, Centre Spatial | Maîtrise 6 | Lévy et Tatia | Observatoire des Chenaux |
| Interlude | Site Météore, Pilier Céleste, Centre Spatial ; Île Aurore facultative | Maîtrise 7 et comparaison des sites ; accès à l'île à qualifier | — | Enquête Aurore, variante de mission |
| 8 | Chenaux 124–134, Atalanopolis | Résolution de l'interlude ; Surf pour le sanctuaire proposé | Juan | Sanctuaire des Marées |
| Finale | Éternara, défi de Ligue, crise et épilogue | Huit maîtrises distinctes des badges vanilla | Maître / antagoniste | Variante de défi de la Ligue |

Le modèle ne prescrit pas l'ordre des visites libres. Les enquêtes des phases 4 et 5 commencent après M3 ; la remise M5 exige M4, puis les deux maîtrises ouvrent la phase 6. L'interlude repose sur les archives du Centre Spatial comparées aux deux sites de Hoenn ; leur provenance reste à documenter. L'île et Deoxys sont facultatifs, même si Deoxys est absent, capturé, fui ou K.O. La capture n'est pas obligatoire. L'accès à l'Île Aurore et la compatibilité du billet restent à qualifier ; le graphe ne crée pas de distribution officielle. La finale possède un retour après défaite à implémenter et tester. Les badges de maîtrise ne donnent aucune CS ni obéissance.

```mermaid
flowchart LR
    B[Bourg-en-Vol] --> R[Rosyères]
    R --> P[Passage et ouvrage]
    P --> J1[1 Clémenti]
    J1 --> J2[2 Myokara]
    J2 --> J3[3 Mérouville]
    J3 --> J4[4 Vermilava]
    J3 --> E5[Enquête 5 Lavandia]
    E5 --> J5[Remise M5]
    J4 --> J5
    J4 --> J6[6 Cimetronelle]
    J5 --> J6
    J6 --> J7[7 Algatia]
    J7 --> A[Interlude Aurore]
    A --> J8[8 Atalanopolis]
    J8 --> F[Finale Éternara]
```

Ce diagramme représente les dépendances de mission. Il ne représente ni les trajets géographiques directs ni tous les retours. Les arêtes orientées, les gardes et les sorties figurent dans le JSON. La sortie annexe → Passage est un raccourci orienté ; les sorties des missions restent ouvertes après entrée.

## Identifiants et PokéNav

Les clés `location:0x0100–0x0102` couvrent le pilote ; `location:0x0200–0x0209` couvrent les propositions ultérieures. Ce sont des identifiants **logiques sidecar**, typés et révisables, pas des IDs natifs de carte réservés dans le moteur. R et D reprennent `0x0100` et `0x0101` du registre ; les variantes partagent la clé de lieu correspondante lorsque leur intégration physique est définie. Les IDs d'arêtes du fichier sont locaux au modèle et ne prétendent pas attribuer les IDs typés `edge` du registre. Les ancres symboliques ne sont pas des identifiants natifs.

Le PokéNav doit distinguer connu, visité, accessible et Vol autorisé. Le Vol cible uniquement un secteur public déjà visité et accessible, avec CS et garde courantes ; jamais l'intérieur d'une mission. Les nouvelles zones de mission ne sont pas des destinations Vol. Une table explicite doit relier clés logiques, marqueurs et destinations ; aucune hypothèse de numéros consécutifs. Conserver le rendu I et les choix du joueur. Auditer le compteur, le masque de visites `u16` observé dans le snapshot, les limites des sections et IDs, le zoom, les noms français, les entrées, la sélection tactile/manette et les rendus 2D et voxel. Aucune capacité supplémentaire n'est certifiée.

## Vérification et suite

Le contrôleur local vérifie le modèle abstrait : unicité, bornes de clés, atteignabilité sous toutes les gardes supposées acquises, sorties gratuites des zones Extended, gardes individuelles des missions et absence de destination Vol interne. Les tests injectent notamment un doublon, une sortie absente, une destination Vol interne et une arête Extended en acte I. La règle Vol est une simulation de conception, pas une preuve du code de jeu. Aucun calcul exhaustif des états réalisables, de transitions de flags ou de collision n'est effectué.

**STOP intégration.** Extraire `G0` depuis l'arbre moteur exact, comparer toutes ses arêtes et leurs gardes, résoudre les ancres et les accès à Aurore, puis tester les combinaisons réalisables et les retours en jeu. Relever les cartes de référence avant de dessiner chaque nouvelle zone et faire relire les cartes indépendamment selon la charte. Les chemins physiques, le PokéNav et la compatibilité des sauvegardes restent non mesurés.

Les identifiants narratifs `a2.m1` à `a2.m8` sont les alias conceptuels des remises `badge_1` à `badge_8` du graphe, distinctes des badges vanilla. Après M3, le relais reste accessible pour l’enquête ; la victoire et la remise M5 exigent aussi M4 (`award_requires`). Ces états restent à implémenter.
