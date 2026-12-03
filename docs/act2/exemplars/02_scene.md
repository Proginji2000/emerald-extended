# B — La bride devant l'issue

**Intention et place.** C2.4, après `a2.c2.done.buoy_verified`. Le tournant n'est pas « Horizon est coupable » : la réparation du balisage a réglé un danger visible, puis une fixation récente montre qu'une intervention matérielle a aussi réduit une issue ancienne. Bastien veut préserver l'accès ; Iris veut un relevé exact de son matériel ; l'artisan protège le support sans prétendre traduire la pierre.

## Partition logique proposée

1. `INTERACTION Bastien` au quai ; vérifier la confirmation du trajet, proposer « Voir la pierre / Plus tard ». Refus : aucune mutation ; sortie libre. Accord : déplacement accompagné vers la terrasse de Granite, accès et retour à qualifier. Les entrées vanilla ne changent pas.
2. `AMBIANCE` : au quai, ressac et activité discrète ; dans la galerie, thème existant de grotte à choisir après écoute, pas de nouveau morceau promis. Bastien s'écarte de la pierre et laisse l'issue visible. Iris reste près de la bride ; artisan à côté du carnet, sans bloquer la sortie.
3. `DIALOGUE Bastien` : « La balise est à sa place. Cette pierre, elle, était là avant nous. » `DIALOGUE artisan` : « J'ai glissé une feuille derrière la bride. Elle ressort mouillée. » Il montre la feuille sans la donner comme preuve d'un débit régional.
4. `BOUCLE INTERACTIONS`, ordre libre et reprise après départ :
   - pierre → « Le même signe borde plusieurs ouvertures. » Artisan : « Ici, on gardait une issue. Le reste, je ne sais pas le lire. » Poser `a2.c2.known.outlet_pattern` à la fin de l'inspection ;
   - bride → « Une référence de montage est frappée sur le métal. » Iris : « C'est le modèle du relevé du passage. Je peux confirmer le modèle, pas la raison de cette pose. » Poser `a2.c2.known.mount_model` ;
   - rigole → « Une trace fraîche contourne la bride et rejoint une autre rigole. » Poser `a2.c2.known.outlet_trace`.
5. `CHOIX` : « Copier les signes / Demander une dépose / Revenir ». La copie, après examen de la pierre, pose `a2.c2.done.rubbing` uniquement à son achèvement. Une demande de dépose appelle l'équipe compétente ; aucune dépose ou récompense immédiate. Revenir quitte sans annuler les observations ; Bastien repropose l'accompagnement.
6. Après les trois observations et la copie, `INTERACTION Bastien` : « Nous avons le dessin, la trace et le modèle. Pour le reste, demandons les plans. » La synthèse C2.5 reste une scène séparée : Iris demande une vérification à Horizon et Bastien transmet aussi à Devon. Aucune réponse instantanée.

Les flags sont des noms logiques, sans allocation. Une interruption avant la fin d'une interaction ne la crédite pas ; une preuve acquise persiste après sortie ou défaite. La copie ne déclenche ni M2 ni une conclusion sur l'auteur. La synthèse requiert également `buoy_verified` ; remise de M2 après victoire et rapport, transaction à qualifier.

## Pourquoi ce n'est pas du slop

- La feuille mouillée est un geste de métier modeste, observable, pas une explication magique.
- Iris admet la limite de sa compétence sans se disculper de tout le projet.
- Bastien traduit sa force en retenue : il demande une dépose, il ne déchire rien.
- Chaque élément réunit une preuve distincte et laisse une question réelle pour Devon.

## Ce qui reste à qualifier

Emplacement physique et animation ; disponibilité des personnages selon les états ; conditions et persistance moteur ; traduction et largeur FR ; audio existant et droits ; revue humaine, rythme en jeu et compatibilité des accès.
