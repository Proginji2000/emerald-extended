# Chapitre pilote « Un passage à rétablir » — contenu atelier

Date : 2 décembre 2026. Statut : **PARTIAL**. Contenu de données validé statiquement ; rien n'est compilé, lancé ni testé sur Thor (**NOT MEASURED**). Référence : [PILOT_CHAPTER_SPEC.md](../architecture/PILOT_CHAPTER_SPEC.md), bible V0.3 prioritaire.

Fichiers (`tools/workshop/examples/passage/`) :

- `pack.json` : pack `ee-pack/1`, carte `EePassage` (route R), modèle suivi : `aube`.
- `chapter.json` : manifeste V2 de tout le chapitre (6 cartes virtuelles, 3 actes, 11 PNJ et panneaux, 3 dresseurs, quête, journal, points de sauvegarde).
- `tools/workshop/tests/test_passage.py` : tests (pack, manifeste, plages d'IDs, longueur des lignes).

## Ce que le pack implémente maintenant

FAIT (révisé le 2 décembre 2026, `ee validate --tree --strict` PASS sur une copie d'arbre FR ; plan complet et preuves : [PASSAGE_LEVEL_DESIGN.md](PASSAGE_LEVEL_DESIGN.md)) :

- Carte 30 x 20 : bassin alimenté par le nord, digue rocheuse avec entrée de l'ouvrage D (fermée en `/1`), berges, boucle sud, alcôve est. Arbres en blocs 2 x 2 réels (468/469/476/477), eau décorative bloquante (ni Surf ni pêche), aucune haute herbe.
- Attache `MAP_OLDALE_TOWN` / `left` / décalage 0 : la route R prolonge le chemin vanilla sans issue du bord est de Clémenti-Ville (x=19, y=8..11). L'arête ouest de la Route 101 reste réservée à `aube`.
- 2 PNJ (technicien, assistante), 2 panneaux (accès, repère A), 2 dresseurs (Campeur T1, Pique-niqueuse T3) ; repères B, C et commandes appartiennent à D. Dialogues mesurés au pixel : 152 px au plus pour 216 px.
- Les repères portent forme et lettre ; leur texte donne la solution `A=0, B=1, C=1` sans exiger la couleur.

Manifeste V2 (validé : PASS, 0 avertissement, 6 points NOT MEASURED) :

- Déclencheur post-Ligue : étape `invitation` (la mère), `briefing` (Seko, référence de difficulté `{STR_VAR_1}`, acceptation volontaire), `acceptation` (transaction : `mission_accepted`, `pilot_discovered`), puis observations A/B/C, `drainage`, `releve` (T2 exigé), `rapport` (récompense `reward:0x0100`).
- Flags `0x0103–0x010B` et IDs dans les plages de [ID_ALLOCATION.md](../architecture/ID_ALLOCATION.md) ; quête `quest:0x0001` ; `pilot_step` 1 à 5 dans `journal` ; six `save_points` avec lieu de reprise.
- Indice Horizon : un sigle (trait et demi-cercle) sur l'appareil ; aucun nom, aucun antagoniste.

Écarts assumés :

- Aucune rencontre sauvage, conformément à la spec (la table copiée d'`aube` est supprimée).
- Niveaux des dresseurs du pack fixes (R = 60 : 63 et 65), car `ee-pack/1` n'a pas de niveau relatif. Le manifeste garde `ref_offset`.
- **Bloquant pour toute diffusion (P1)** : `ee-pack/1` crée une connexion permanente ; la garde « mission acceptée » exigée avant tout accès n'existe pas encore. Le pack ne s'applique qu'à une copie d'arbre de travail tant que la connexion gardée d'`ee-pack/2` n'est pas livrée.
- Les actes sont tous `open: true` (le verrouillage par acte n'est pas implémenté).

## Ce que `ee` ne sait pas exprimer encore

| Besoin | Manque | Travail minimal |
| --- | --- | --- |
| Invitation de la mère après les événements post-Ligue | `ee` ne modifie pas les scripts vanilla ; pas de `coord_events` ni de condition de flag | Patch `data/maps/LittlerootTown_BrendansHouse_1F/scripts.inc` et `LittlerootTown_MaysHouse_1F/scripts.inc` (maison selon le personnage)` posé par le moteur, lisant un flag sidecar ; sinon PNJ conditionné par flag. Ne pas toucher au dialogue d'origine. |
| Intérieur du laboratoire de Seko (seconde carte) | Un pack = une carte ; `warps` vides ; pas de carte liée | Support multi-cartes (`maps[]`) avec warps réciproques et validation des paires ; en attendant, réutiliser un lieu vanilla via adaptateur. |
| Énigme à 3 vannes, verrou, animation d'eau | Aucun script, flag ni état par PNJ, panneau ou tuile ; pas de tuile dynamique | Scripts `ee` (conditions, `setflag`, `setvar`, changement de metatile), accès sidecar typé, validation du graphe des 8 combinaisons. |
| Dresseur T2 sur passerelle, annexe basse | Pas de seconde carte ni de zone à deux niveaux | Support multi-cartes ; tuiles de passerelle vanilla à relever. |
| Visibilité d'un PNJ ou d'un panneau selon l'étape | Pas de condition de visibilité | Champ `visible_if` mappé sur flag/var sidecar. |
| Dialogues variables (étape, niveau repère) | Un dialogue par entité, texte statique | Variantes par condition ; substitution `{STR_VAR_n}` alimentée par script. |
| Niveaux relatifs `min(100, R+k)` | Niveaux fixes dans `ee-pack/1` | Niveau dérivé de `difficulty_ref` à la génération du party ou à l'entrée en combat. |
| Récompense « annotation » du carnet, journal | Aucune donnée sidecar ni interface | Écriture sidecar transactionnelle ; écran de journal 2D/voxel (voir SAVE_MIGRATIONS). |
| Transaction d'acceptation, sauvegarde/reprise par étape | Hors périmètre atelier | Couche sidecar EE-002/021 et tests P-03, P-06, P-09, P-12. |
| Verrouillage par acte | `open: false` refusé | Garde moteur sur la connexion, pilotée par `world_state`. |
| Nom d'affichage propre (« Passage du drainage ») | `region_map_section` vanilla seulement | Entrée `region_map_sections` et textes associés. |
| Nouveau dresseur : classe dédiée, musique féminine | Constantes non vérifiées sans arbre | Relever les constantes dans l'arbre FR et les ajouter au pack. |

## Ressources natives réutilisées

- Tilesets `gTileset_General` et `gTileset_Petalburg` ; metatiles d'`aube`.
- Sprites `OBJ_EVENT_GFX_BOY_1` et `OBJ_EVENT_GFX_YOUNGSTER`, classe et image `YOUNGSTER`, musique de dresseur `MALE`.
- Musique `MUS_ROUTE101`, section `MAPSEC_ROUTE_101`, météo `WEATHER_SUNNY`.
- Lieux vanilla réutilisés sans nouvelle carte : maison du joueur, laboratoire de Seko (H), accès C près de Clémenti-Ville.
- Moteur Gen III : combats, soins, sauvegarde native. Aucun texte, asset ni donnée de ROM ajouté.

## Prochaine étape recommandée

1. `ee validate --tree` sur la copie WSL (constantes, largeurs de texte en pixels, arête de la Route 101).
2. Appliquer, compiler et jouer la route seule sur la Thor (parcours, collisions, dresseurs, FR).
3. Spécifier le support multi-cartes et les scripts conditionnels avant de produire D, l'annexe et le laboratoire.
