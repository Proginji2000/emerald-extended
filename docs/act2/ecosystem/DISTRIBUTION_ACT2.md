# Répartition écologique — Acte II

**STATUS : PARTIAL.** Inventaire de travail, pas une table de rencontres ni une autorisation d'implémenter. [Matrice par espèce](species_matrix_act2.csv) : les colonnes `phase` et `zone` sont des pistes d'accès ou de recherche. Elles ne changent pas le lieu de capture. La conception est celle du [graphe indicatif §4 et de la légalité §2 et §6](../../EMERALD_EXTENDED_ACT2_DESIGN.md). Le [contrat](../../EMERALD_EXTENDED_COMPATIBILITY.md) prime.

## Lecture et provenance

- **FAIT rapporté par l'inventaire existant :** les références d'espèces, de lieux et de niveaux proviennent de [species_matrix.csv](../../../tools/qualification/species_matrix.csv) et du scan décrit dans [MATRIX_STATUS.md](../../qualification/MATRIX_STATUS.md). Les lignes de code indiquées sont celles de l'arbre externe décrit par ce document ; elles n'ont pas été relues ici. Les installations de combat et cartes événementielles ne constituent pas une preuve de capture accessible.
- **HYPOTHÈSE :** les pistes FR/LG et les propositions sont à confronter à des sources primaires et à un spécimen réel. Les variantes, versions, langues, niveaux, capacités et RNG ne sont pas inventoriés exhaustivement. La présence d'une évolution ne démontre ni l'accès au parent, ni les conditions d'éclosion ou d'évolution.
- **Statuts :** `démontré` exige une méthode complète, sa source et une qualification adaptée ; aucune ligne n'atteint ce seuil ici. `à démontrer` est une piste sans qualification complète ; `exception à soumettre` exige une décision avant toute implémentation autonome. Une exception ne signifie pas que l'espèce est définitivement impossible dans tous les jeux Gen III.
- `proposition_type` distingue accès vanilla, évolution et exception. `source_emerald_lieux_niveaux` conserve les lieux et niveaux fournis par la source. Pour une évolution, retrouver le parent dans la même matrice ; il peut lui-même avoir une exception. `autres_sources_gen3` contient des pistes et non une liste exhaustive.
- **Période :** uniquement après acceptation de l'Acte II. Les indices restent accessibles sans attente réelle, heure, saison ou météo obligatoires ; ils ne changent pas les niveaux ni les conditions vanilla. Pour les sources à placement non établi, `à positionner` ne constitue pas un engagement d'accès.

## Circuit indicatif par carte ou groupe de cartes

Les exemples sont des espèces à examiner dans les lieux d'origine cités par la matrice. Une espèce peut figurer sur plusieurs cartes vanilla. Les affectations ne sont pas des rencontres supplémentaires ; les nouvelles cartes n'ont actuellement aucune capture nouvelle démontrée.

| Phase | Carte ou groupe du graphe | Piste d'espèces ou action | Rencontres nouvelles proposées |
| --- | --- | --- | --- |
| Prologue | Bourg-en-Vol / Clémenti-Ville | Seko : vérifier le choix unique des starters Johto et le prérequis ; starters Kanto soumis comme exceptions. | Aucune. |
| 1 | Routes 102, 103, 104 et chemins secondaires | Explorer les lignes Zigzagoon, Wurmple, Lotad, Seedot, Tarsal ; distinguer leurs cartes et niveaux effectifs dans le CSV. | Aucune sur les chemins nouveaux. |
| 2 | Chenaux 105, 106, 107, 108, 109 / Myokara | Pêche et surf selon les entrées vanilla ; routes et cannes à confirmer ligne par ligne. | Aucune sur nouvelle carte. |
| 2 | Grotte Granite | Nosferapti, Makuhita, Galekid : accès aux tables vanilla et niveaux cités dans le CSV. | Aucune. |
| 3 | Mérouville / route 115 / chemin côtier | Tylton : piste de route existante ; aucun déplacement de sa table vers le chemin. | Aucune. |
| 3 | Devon / mine proposée | Lilia et Anorith : vérifier la restauration vanilla et l'accès aux deux fossiles. Amonita, Kabuto et Ptéra : proposition de recherche seulement, exception préalable. | Aucune. |
| 4 | Routes 113 et 114 / Vermilava | Spinda et Airmure selon les tables citées ; Wynaut selon cadeau et prérequis à vérifier. | Aucune. |
| 5 | Route 111 / Lavandia / New Lavandia | Kraknoix et Cacnea dans le désert ; Magnéti et Voltorbe selon leurs tables. Vérifier accès et niveaux. | Aucune. |
| 6 | Routes 119 et 120 / Cimetronelle | Tropius, Kecleon et Absol : vérifier respectivement table, script et conditions exactes. | Aucune. |
| 7 | Nénucrique / chenaux vers Algatia | Terhal : vérifier cadeau et état unique ; Stari selon table citée et accès. | Aucune. |
| Interlude | Site Météore / Pilier Céleste | Draby et Solaroc dans leurs lieux vanilla respectifs ; indices de quête sans déplacer les rencontres. | Aucune. |
| Interlude | Île Aurore | Deoxys : accès et authenticité du ticket non démontrés ; voir exceptions. | Aucune nouvelle rencontre ; préserver le combat vanilla si admissible. |
| 8 | Chenaux 124 à 134 / Atalanopolis | Corayon, Hypotrempe, Lovdisc selon cartes, méthodes et niveaux cités ; ne pas supposer leur présence sur chaque chenal. | Aucune. |
| 8 | Ruines vanilla accessibles hors circuit principal | Les trois Regis restent dans leurs ruines et conservent leurs énigmes et états. Les indices de phase ne modifient pas l'ordre d'accès vanilla. | Aucune. |
| Finale | Éternara | Pas d'obtention d'espèce nouvelle retenue. | Aucune. |

Le classement automatique utilise le premier secteur correspondant à un lieu cité pour l'espèce ou sa famille. Ce n'est ni un algorithme de parcours, ni une preuve que toutes les entrées d'une ligne se trouvent dans ce secteur. Les familles et espèces dont la source ne correspond pas au graphe restent à positionner. La table est une proposition partielle, pas une carte de distribution complète.

## Conditions avant production

1. Vérifier pour chaque variante la version, langue, carte, niveau, mode, condition, nature des données et limites PID/IV auprès de sources officielles et du moteur épinglé.
2. Pour une espèce dont la source est externe, qualifier le spécimen réel et son transfert. Un PNJ personnalisé, un fossile ou un cadeau ne devient pas officiel par son seul scénario. Un échange PNJ, s'il est retenu, est définitif ; vérifier également le Pokémon effectivement cédé et le déclenchement de l'évolution.
3. Vérifier les états existants, choix exclusifs, reproduction, encens, sexe, objets et absence de duplication. Ne pas modifier l'Acte I.
4. Exécuter les contrôles PKHeX et échanges / sauvegardes du contrat. Un résultat PKHeX seul ne prouve pas l'authenticité. Tant que ces preuves ou une décision manquent, ne pas qualifier la ligne comme démontrée.
