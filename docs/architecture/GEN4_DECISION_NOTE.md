# Note de décision séparée — génération IV

Date : 29 novembre 2026. **Décision actuelle : génération IV NON engagée.**

## Faits et portée

**FAIT — autorité V0.3.** L'Acte II reste aux 386 espèces des générations I–III, avec règles de combat Gen III et limite 100. La génération IV est seulement une possibilité future de l'Acte III, hors budget II : `docs/EMERALD_EXTENDED_ACT2_DESIGN.md:9`, `docs/EMERALD_EXTENDED_ACT2_DESIGN.md:61`.

**FAIT — contrat.** Une espèce Gen IV n'est pas représentable comme telle dans Émeraude original. Toute nouvelle génération exige une décision séparée ; aucune compatibilité intégrale n'est promise : `docs/EMERALD_EXTENDED_COMPATIBILITY.md:28`. Le contrat actuel impose structures, identifiants, attributs et provenance Gen III, sans maquillage : `docs/EMERALD_EXTENDED_COMPATIBILITY.md:6`, `docs/EMERALD_EXTENDED_COMPATIBILITY.md:7`.

**FAIT — code local.** Le port maintient une image Flash et un layout sauvegardé contrôlé entre ABI ; cela ne fournit aucun mécanisme de représentation d'espèces Gen IV sur la ROM originale : `3ds_port/src/3ds_compat.c:557`, `android_port/tools/check_save_layout.py:26`. Le moteur complet n'a pas été audité ici ; aucune capacité d'extension d'espèces n'est déclarée disponible.

L'anticipation de quatre états de Hoenn n'autorise donc ni nouvelle génération, ni nouvelles mécaniques de combat, ni nouveau format Pokémon. Réserver des clés de carte III ne constitue pas une décision de contenu III.

## Options à une future porte de décision

**RECOMMANDATION — comparaison, pas engagement.**

| Option | Rapport à Émeraude original | État actuel |
| --- | --- | --- |
| III conservant le périmètre Gen III | Même objectif de compatibilité, toujours à qualifier après changements de monde | Base de travail architecturale recommandée |
| Branche de jeu avec espèces Gen IV | Compatibilité intégrale impossible pour ces espèces ; exiger un contrat distinct et des restrictions d'export explicites | Étude différée, non autorisée par cette note |
| Conversion d'une espèce Gen IV en espèce Gen III | Change son identité et ne conserve pas sa provenance | À exclure du mode conforme |
| Stockage externe de Gen IV pendant un export partiel | La ROM ne les représente toujours pas ; exige conservation transactionnelle et décision sur les contenus non exportables | Hypothèse de recherche, aucune solution qualifiée |

Le sidecar peut porter des métadonnées de progression ; il ne rend pas un Pokémon inconnu interprétable par la ROM originale. Changer son numéro, espèce, lieu de rencontre ou marqueur de distribution pour obtenir une validation apparente contredit le contrat. Une isolation externe éventuelle serait un nouveau domaine de stockage, distinct de la réserve III actuellement proposée dans le PC Gen III.

## Conditions avant toute réouverture

1. Faites valider un périmètre précis : espèces, formes, capacités, talents, objets, évolutions et règles de combat. « Gen IV » ne signifie pas automatiquement importer toutes les mécaniques ultérieures.
2. Auditez le moteur épinglé, les structures, capacités d'IDs, scripts, ressources, sauvegarde, combats, Pokédex, échanges et outils de légalité. Documentez les limites avec preuves locales et références officielles vérifiées lors de cette future étude.
3. Définissez exactement ce qu'export et réimport conservent, refusent ou isolent. Distinguez compatibilité de fichier, représentabilité des Pokémon et authenticité de provenance.
4. Prototypez la conservation sans duplication, le refus d'export non supporté, les migrations et le rollback sur fixtures autorisées. Mesurez avant d'annoncer une solution.
5. Soumettez la décision utilisateur et le budget séparés avant toute production. Un changement silencieux de contrainte ne résout pas un conflit de compatibilité.

## Rapport

**STATUS :** PASS pour la transcription du non-engagement décidé ; capacités futures **NOT MEASURED**.

**RESULT :** aucun ajout Gen IV proposé pour le pilote ou l'Acte II. L'architecture III reste compatible avec une poursuite Gen III ; elle ne préjuge pas de la décision future.

**CHANGES :** note distincte des propositions narratives, sans modification de la bible ni du code.

**VERIFICATION :** décisions V0.3 et contrat local lus ; contrôle statique des points sauvegarde cités. Aucune implémentation, analyse de légalité Gen IV, conversion, export ou échange testé.

**RISKS :** P1 si une future branche promet une compatibilité intégrale avec des espèces non représentables ; P0 si une conversion falsifie les données ou perd des Pokémon. Aucun risque hypothétique ne vaut autorisation de développer cette branche.

**NEXT ACTION :** poursuivre le pilote Gen III et ses preuves de compatibilité. Ne rouvrir Gen IV qu'après décision explicite séparée.
