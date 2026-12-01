# Sauvegardes, migrations et réserve Pokémon

Date : 29 novembre 2026. Statut : protocole recommandé, aucun prototype qualifié.

## Invariants et preuves locales

**FAIT — contrat prioritaire.** Flash Gen III de 128 Kio, structures et provenance Pokémon conservées. L'export depuis une nouvelle carte exige une position vanilla sûre. Le sidecar versionné est privilégié, sans choix irréversible avant prototype : `docs/EMERALD_EXTENDED_COMPATIBILITY.md:6`, `docs/EMERALD_EXTENDED_COMPATIBILITY.md:8`, `docs/EMERALD_EXTENDED_COMPATIBILITY.md:9`.

**FAIT — code.** `Port_WriteFlash` écrit une plage dans `emerald3ds.sav`, effectue `fflush` et `fclose`, puis met à jour le miroir RAM : `3ds_port/src/3ds_compat.c:557`. Cette fonction ne constitue pas une transaction save + progression Extended. Aucun `fsync` n'apparaît dans ce chemin (`3ds_port/src/3ds_compat.c:591`). Le chargeur tolère un suffixe d'émulateur sans l'interpréter comme progression Extended (`3ds_port/src/3ds_compat.c:372`, `3ds_port/src/3ds_compat.c:499`). Ne pas utiliser ce suffixe pour Extended ; l'export contractuel reste exactement 131 072 octets.

**FAIT — code.** L'horloge dispose déjà d'un fichier séparé avec CRC de sauvegarde, temporaire et secours : `3ds_port/src/3ds_clock_store.c:61`, `3ds_port/src/3ds_clock_store.c:118`, `3ds_port/src/3ds_clock_store.c:131`. Ce mécanisme est un précédent, pas une preuve d'atomicité multi-fichiers. Android traduit les chemins du backend commun : `android_port/src/android_fs.c:24`, `android_port/src/android_fs.c:59` ; `android_port/android.mk:116` partage le stockage d'horloge. Le contrôle de layout attend `SaveBlock1=0x3D88`, `SaveBlock2=0xF2C`, `PokemonStorage=0x83D0` et compare les membres entre ABI : `android_port/tools/check_save_layout.py:26`, `android_port/tools/check_save_layout.py:128`. Il n'a pas été exécuté ici.

## Paquet et identité — proposition

**RECOMMANDATION.** Ne pas agrandir les blocs, réutiliser des octets inutilisés ou ajouter des espèces au format. Conserver la save brute comme save Gen III. Stocker la progression dans un paquet local compagnon, nommé à partir de la lignée, sans nom du joueur dans les journaux.

| Élément proposé | Rôle |
| --- | --- |
| `lineage_uuid` | UUID aléatoire créé au premier enrôlement ; stocké seulement dans le compagnon |
| `branch_uuid` | Identifie une branche après import divergent ou restauration choisie |
| `commit_seq`, `parent_commit`, `tx_uuid` | Ordre monotone propre à la branche ; une transaction rejouée ne crée pas un second gain |
| `save_sha256` | Empreinte exacte des 128 Kio de ce commit ; détecte une autre révision |
| `schema_version`, `min_reader_version` | Format du sidecar et version minimale du lecteur |
| `content_version`, `graph_version`, `id_registry_version` | Résolution des clés de lieux, objets et événements |
| `world_state`, progression, carnet, récompenses, réserve | État Extended cohérent avec ce commit |
| Référence d'horloge | Snapshot/empreinte correspondant à la même save ; conserver RTC et baies |

TID/SID, nom, durée de jeu ou compteur de slot ne sont pas un identifiant unique de fichier. Le hash change à chaque sauvegarde ; l'UUID ne survit pas magiquement à une ROM qui ignore le compagnon. Un export doit donc produire un reçu local contenant UUID de lignée, branche, commit de départ et hash de l'export. Une save revenant seule est un import non lié, pas un rattachement automatique sur TID.

Chaque génération de paquet contient une copie brute 128 Kio, un sidecar sérialisé avec tailles bornées et somme d'intégrité, et un manifeste qui lie leurs empreintes. Les sauvegardes de secours sont des snapshots inactifs, jamais un second stock de Pokémon accessible. Aucun de ces fichiers privés n'entre dans le dépôt.

## Atomicité logique, durabilité et reprise

**RECOMMANDATION.** Les fichiers de génération sont immuables. Un petit manifeste `CURRENT` sélectionne le dernier commit complet. Deux renommages indépendants de `.sav` et `.ee` ne sont pas atomiques ensemble.

1. Atteignez un point stable hors combat, échange et script bloquant. Acquérez un verrou d'écriture par lignée. Vérifiez que la révision de départ n'a pas changé.
2. Figez un snapshot RAM cohérent du jeu, de la progression, des récompenses et de l'horloge. Écrivez l'image Flash candidate dans un espace temporaire séparé du dernier commit.
3. Validez les deux slots Gen III avec l'algorithme du moteur, les checksums, sections, taille et position. Comparez équipe, boîtes et invariants de provenance. Un secteur portant une signature ne suffit pas.
4. Écrivez le sidecar candidat puis le manifeste de génération avec leurs empreintes. Synchronisez les données sur le support par une primitive qualifiée pour la plateforme.
5. Publiez les fichiers immuables de génération. Synchronisez le répertoire si la plateforme le permet. Remplacez `CURRENT` par renommage atomique sur le même système de fichiers, puis synchronisez son répertoire.
6. Annoncez la réussite uniquement après validation de ce commit. Rafraîchissez ensuite la copie de travail `.sav`, distincte de l'original importé. Une panne pendant ce rafraîchissement laisse la génération engagée récupérable.

Le sélecteur est l'autorité en mode Extended. La `.sav` de travail sert au moteur et ne doit jamais être choisie seule parce qu'elle semble plus récente. Les hooks de fin de sauvegarde, capture, transaction et chargement restent à implémenter. Le backend actuel n'applique pas ce protocole.

| Point de panne / incohérence | Reprise déterministe proposée |
| --- | --- |
| Avant publication de `CURRENT` | Ancienne génération ; candidat non engagé mis à l'écart |
| Après publication, avant copie de travail | Nouvelle paire complète ; reconstruire la copie de travail à partir d'elle |
| Sélecteur déchiré ou absent | Vérifier générations et chaîne de commits ; récupérer un commit complet avec preuve de publication, sinon proposer restauration explicite du dernier secours connu |
| Une empreinte ne correspond pas | Refuser la paire ; ne pas mélanger la save N et le sidecar N−1 |
| Slot courant invalide mais autre slot valide | Pas de mélange implicite ; sélectionner un snapshot compagnon correspondant ou restaurer la paire entière |
| Espace insuffisant, refus d'écriture, verrou concurrent | Ne pas engager ; conserver ancien commit ; signaler échec de sauvegarde |
| Copie de travail modifiée hors application | Import divergent ; conserver les deux branches jusqu'à décision de réconciliation |

**HYPOTHÈSE technique.** Un remplacement atomique et une synchronisation durable du répertoire sont disponibles sur le stockage retenu. À démontrer sur Android et 3DS. Si ce contrat ne peut pas être tenu, qualifier un journal alternatif ; bloquer l'intégration Extended plutôt que promettre une résistance aux coupures. Un fallback de renommage avec déplacement de l'ancien fichier crée une fenêtre à couvrir explicitement.

## Versions, migrations de monde et rollback

Une migration est une fonction pure sur une copie `(save, sidecar, manifeste source)`, jamais une édition en place de l'original. Elle produit une nouvelle génération ou un motif de refus.

| Passage | Transformation proposée | Vérifications |
| --- | --- | --- |
| Vanilla → schéma 1, monde I | Créer lignée ; progression Extended vide ; importer les octets sans changer les Pokémon | Identité de la copie, slots, RTC ; aucun événement II déduit |
| I → II | Enregistrer consentement et référence de difficulté ; activer graphe II | Postgame préservé ; ancre laboratoire sûre ; zéro modification des badges vanilla |
| II → III perturbé | Réserve préparée ; traduire lieux et warps ; charger refuge | Plan de relocalisation total ; capacités/PC/soins disponibles |
| III perturbé → consolidé | Traduire chaque ancienne position ; conserver IDs de contenu et réserve | Aucun prix recréé ; chaque objectif encore accessible |
| Schéma N → N+1 | Adapter les champs selon une table versionnée ; conserver source et rapport | Rejouer donne le même résultat ; champs inconnus non détruits |
| Nouveau compagnon → ancien exécutable | Refuser si `min_reader_version` non supportée | Rester en lecture seule ; pas de réécriture dégradée |

Validez position, disposition, `escapeWarp`, `dynamicWarp`, destination de Téléport/défaite et transports différés avant de charger une carte. Si une position disparaît, utilisez l'ancre de remplacement prévue dans le manifeste. Une ancre inconnue est un refus de migration, pas une téléportation arbitraire.

Le rollback restaure **toute** une génération : save, progression, réserve, horloge et registre des gains. Il abandonne les progrès ultérieurs de cette branche, après choix explicite. Il ne fusionne pas leurs Pokémon avec ceux de l'ancienne génération. Un retour de version exige une migration inverse démontrée ou l'usage de la dernière génération compatible, jamais la simple baisse du numéro de schéma.

## Absence, corruption et export vanilla

| Situation | Comportement proposé |
| --- | --- |
| Save vanilla sans compagnon, position reconnue | Prévisualiser l'import I sur une copie ; original intact ; ne pas prétendre retrouver une progression II perdue |
| Compagnon perdu, génération de secours complète | Récupérer la paire complète ; montrer le commit récupéré |
| Save dans une carte Extended, aucun compagnon compatible | STOP chargement normal ; conserver les octets ; récupération depuis sauvegarde/manifestes compatibles, aucun reset |
| Sidecar plus récent que le lecteur | Lecture seule et conservation ; utiliser un lecteur compatible |
| Ancien sidecar présent mais autre save | Refuser rattachement ; aucun écrasement par heuristique d'identité |

Une save vanilla seule ne permet pas toujours de distinguer un import neuf d'un export Extended dont le compagnon a disparu. Cette limite est explicite. Le mode d'import ne reconstitue pas des récompenses à partir de la seule absence du sidecar ; l'accès aux événements Extended passe par une procédure d'enrôlement distincte, sans garantie contre des forks manuels externes.

Pour exporter, créez une **nouvelle copie** depuis un commit stable. Choisissez une ancre vanilla qualifiée, avec position et tous les warps cohérents. Vérifiez inventaire, objet enregistré, objets tenus, références de cartes, événements et IDs connus de la ROM cible. N'effacez ni équipe, ni boîtes, ni Panthéon, ni badges, ni flags vanilla pour obtenir la compatibilité. Les récompenses Extended purement numériques restent dans le compagnon ; aucun objet natif inconnu n'est injecté.

Préservez l'heure logique et les baies ; documentez les ajustements de transport RTC sans altérer arbitrairement leurs compteurs. Produisez 131 072 octets, checksums et slots valides, reçu d'export et rapport local. Testez sur ROM FR originale avant de qualifier l'export.

Au retour, utilisez le reçu et sa base comme relation de parenté. Si la ROM a changé Pokémon, inventaire ou événements, les données vanilla de la branche revenue font autorité pour ces domaines. Conservez la progression Extended de la base, puis réévaluez ses préconditions. Ne ressuscitez aucun Pokémon sorti, échangé ou relâché sur cette branche. Le gel (ci-dessous) empêche normalement qu'Extended progresse depuis l'export ; si une branche divergente existe malgré tout (annulation reconnue, restauration externe), choisissez une branche complète ; ne faites pas l'union des boîtes ou des prix. Un conflit non résolu reste en quarantaine, sans écriture silencieuse.

## Équipe temporaire de l'Acte III

**FAIT — décision V0.3.** Équipe nouvelle temporaire, anciens Pokémon préservés et récupérables, aucun reset : `docs/EMERALD_EXTENDED_ACT2_DESIGN.md:61`.

**RECOMMANDATION privilégiée.** Garder les anciens Pokémon dans le stockage Gen III normal. La réserve est une restriction d'accès Extended sur un ensemble de Pokémon présents, pas une seconde sérialisation faisant autorité dans le sidecar. Aucune sauvegarde des Pokémon en réserve n'est réinjectée comme récompense.

1. Proposez une équipe recomposée à partir de Pokémon déjà détenus légalement, sélectionnés avant départ. Une nouvelle obtention n'est disponible qu'après qualification EE-021/022. Aucun starter III personnalisé n'est engagé ici.
2. Vérifiez la place nécessaire au dépôt de l'ancienne équipe, une équipe active utilisable et un chemin de secours sans CS. Si le PC est plein, différez ; ne relâchez rien et ne réduisez pas le stockage.
3. Dans la même transaction, déposez l'ancienne équipe et marquez la réserve de l'ancien effectif, sauf membres choisis pour la nouvelle équipe. Référencez emplacements et empreintes dans un registre externe. PID/OT seuls ne suffisent pas à distinguer des doublons légitimes ; une ambiguïté interdit le transfert automatique.
4. Pendant la phase temporaire, empêchez retrait, échange, pension et manipulation des Pokémon réservés. Gardez soins et dépôts de la nouvelle équipe accessibles. Le registre suit les déplacements autorisés par transaction ; aucun Pokémon réservé ne change silencieusement de slot.
5. Autorisez une fin anticipée de la restriction depuis un refuge. À l'étape narrative prévue ou sur ce retour, libérez les accès. Restituez par retrait PC normal, sans écraser l'équipe courante ni réinsérer une copie. Un PC plein n'empêche pas de lever le verrou.

L'équipe « nouvelle » signifie ici une composition nouvelle. Une équipe de nouvelles captures nécessiterait une décision et des méthodes légales supplémentaires. Le thème d'expédition n'autorise ni réécriture du niveau ni changement d'OT.

Avant export vanilla, la restriction de réserve est suspendue pour cette branche exportée et tous les Pokémon existants restent présents dans la save exportée. Le reçu porte `reserve_suspended=true` ; ce marqueur ne crée pas un cinquième état de `reserve_phase`. Le commit Extended source reste intact **et gelé** tant que le reçu est ouvert (voir « Gel de lignée pendant un export »). La ROM originale ignore les restrictions Extended. Au réimport, ne réappliquez pas aveuglément le verrou : vérifiez les membres encore présents et les modifications. Si l'identité est ambiguë, passez à `reserve_phase=released` plutôt que créer ou reprendre un Pokémon. Restaurer toute une ancienne paire est une action distincte, pas une restitution d'effectif.

**Invariant de conservation.** Pour toute opération interne sans capture, échange, évolution ou relâchement, le multiensemble des Pokémon équipe + PC avant/après reste identique ; seules positions et restrictions changent. Pour ces opérations de jeu, comparez aux changements attendus. Objets tenus, lettres et données d'origine suivent le même Pokémon. Le registre ne modifie jamais PID, IV/EV, OT/TID/SID, lieu/niveau/version d'origine ou marqueur d'événement. Une analyse PKHeX est un contrôle complémentaire, pas une preuve de distribution authentique (`docs/EMERALD_EXTENDED_COMPATIBILITY.md:7`).

## Gel de lignée pendant un export (revue croisée M1/M2, P1)

**FAIT — démontré sur modèle.** `tools/qualification/save_model/lineage_model.py` explore toutes les séquences d'opérations (sauvegarde, capture, export, échange et capture vanilla, retour, annulation, restauration) jusqu'à la profondeur 5, avec une panne injectée après chaque étape d'écriture suivie de la reprise. Le protocole actuel (lignée jouable après l'export) produit une duplication : un Pokémon échangé hors de la copie exportée existe encore dans la lignée (5 690 cas, 2 229 violations). Avec le gel (4 582 cas), aucune violation n'apparaît hors annulation reconnue. Le modèle manipule des identifiants opaques, jamais une vraie sauvegarde : le comportement sur Thor et sur ROM FR reste **NOT MEASURED**.

**RECOMMANDATION retenue (non appliquée mécaniquement).** Le gel ne détruit, n'efface ni ne réécrit rien :
1. L'export ajoute au journal d'abord une intention, puis écrit la copie, puis publie une génération immuable `EXPORTED` qui référence le reçu. La génération d'avant l'export et la copie de travail restent intactes et récupérables.
2. Tant que le reçu est ouvert, le jeu en mode Extended refuse tout nouveau commit (sauvegarde, capture, récompense). La lignée reste lisible ; seul l'écrit est suspendu.
3. Le retour d'un reçu ouvert crée une génération `ACTIVE` dont les domaines vanilla viennent de la copie revenue. Les Pokémon sortis sont inscrits au journal. Rejouer le même reçu est refusé (import non lié, en quarantaine).
4. L'annulation est explicite et reconnue : elle réactive la lignée, ferme le reçu et inscrit `ACK_OUTSIDE_COPY_MAY_EXIST`. Elle ne supprime rien. Le risque de duplication restant est assumé par le joueur et visible dans le journal.
5. Reprise après panne : l'intention sans publication est annulée (« non publié ») et la copie temporaire de l'application est retirée ; la génération `EXPORTED` sans mention d'export est confirmée ; un retour publié sans mention est confirmé. Aucune génération n'est supprimée.
6. Journal des sorties (M2) : append-only, hors des générations. Une restauration vers une génération antérieure est refusée tant qu'un reçu est ouvert. Sinon elle crée une nouvelle génération et place en quarantaine, sans les effacer, les Pokémon que le journal déclare sortis ; le joueur peut les récupérer par une décision explicite.

**Limites non supprimables.** Un joueur qui copie des fichiers à la main, ou qui continue à jouer une copie vanilla après la fermeture de son reçu, échappe à tout contrôle de l'application. Cela vaut aussi pour la ROM originale.

## Qualification attendue

**VERIFICATION — PARTIAL.** Audit statique des chemins cités. Aucun fichier de sauvegarde, ROM ou Pokémon privé n'a été ouvert ou produit. Atomicité, migration, légalité, réserve et aller-retour sont **NOT MEASURED**.

Injectez une interruption après chaque étape d'écriture et de publication, y compris réserve, remise de prix et export. Vérifiez ancien ou nouveau commit complet, jamais mélange. Testez manque d'espace, permissions refusées, deux écrivains, compteur de slot rebouclé, fichiers tronqués, mauvais UUID, hash incompatible, sidecar absent et lecteur ancien. Testez PC plein, réserve interrompue, identités identiques, échange sur ROM originale, retour divergent et répétition du même reçu.

**STOP / reprise.** Une perte, duplication interne ou altération d'origine est P0. Une paire impossible à récupérer est P1. EE-001/002/021 bloquent l'implémentation qualifiée du pilote (`docs/EMERALD_EXTENDED_BACKLOG.md:35`, `docs/EMERALD_EXTENDED_BACKLOG.md:121`). Reprendre par un prototype local de commit et de récupération, puis seulement l'aller-retour FR et la réserve. Les originaux restent intacts.
