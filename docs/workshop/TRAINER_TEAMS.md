# Équipes de dresseurs

`moves` accepte une liste de 1 à 4 constantes figurant dans `data/moves_gen3.json`
(sous `tools/workshop`). Cette table est extraite de `include/constants/moves.h`
d'un arbre local : les 354 attaques numérotées de 1 à 354. `MOVE_NONE` est
réservé aux cases vides et ne constitue pas une attaque déclarable. La présence
dans la table ne prouve pas que l'espèce apprend cette attaque.

Le type de party est commun à toute l'équipe : si un Pokémon a `moves`, chacun
doit avoir sa liste. Les initialisateurs C complètent les cases manquantes par
zéro (`MOVE_NONE`). Sans objet, le générateur utilise `TrainerMonNoItemCustomMoves`
et `NO_ITEM_CUSTOM_MOVES` ; avec objet, `TrainerMonItemCustomMoves` et
`ITEM_CUSTOM_MOVES`. Les macros posent `F_TRAINER_PARTY_CUSTOM_MOVESET`, ainsi
que `F_TRAINER_PARTY_HELD_ITEM` si nécessaire. Un objet absent devient `ITEM_NONE`.
Les IV et niveaux utilisent les mêmes champs que les autres types de party.

Le patch 0091 convertit le champ `lvl` dans les quatre branches de création,
y compris les deux types à attaques personnalisées ; il traite aussi ces types
pour la prime et la transition. Le générateur conserve l'encodage relatif
`200 + ref_offset`. Cette compatibilité est déduite des sources, sans compilation
ni essai en jeu. Avec `PORT_BRIDGE`, si l'espèce est randomisée, le code moteur
conserve ses attaques apprises par niveau au lieu des attaques personnalisées.

`ability` et `nature` restent refusés. Les structures de party natives ne
contiennent aucun champ pour les choisir. `CreateNPCTrainerParty` construit la
personnalité à partir du genre du dresseur et d'un calcul lié aux noms, puis la
passe à `CreateMon`. La nature vaut personnalité modulo `NUM_NATURES`. À la
création, si l'espèce possède un second talent, le bit faible de personnalité
sélectionne son slot ; sinon le premier slot est utilisé. Le talent effectif
est recherché dans les talents de l'espèce. Il ne suffit donc pas d'ajouter un
champ au générateur actuel.

Une solution possible, non implémentée, serait d'étendre les données et le
lecteur moteur pour fournir une personnalité calculée à partir des contraintes
de nature, genre et slot de talent, avec une table de calcul et validation des
combinaisons réalisables pour l'espèce. Il faudrait aussi vérifier les autres
effets de la personnalité et préserver les équipes existantes.
