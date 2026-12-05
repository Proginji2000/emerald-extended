# Scène C2.4 — état de reprise

**BLOCKED : scène non intégrée.** Aucun accès extérieur ni producteur jouable de la balise vérifiée n'est livré. Bastien vérifie désormais `balise_verifiee` (`flag:0x0124`) avant son invitation, mais la porte physique entre le quai et la galerie contourne encore cette invitation. Le prérequis doit être imposé à chaque entrée extérieure et posé seulement après le trajet de contrôle C2.3.

Les flags `0x0120..0x0123` servent aux trois inspections et à la copie. `0x0124` est réservé au résultat de la balise ; `0x0125..0x012F` et les vars `0x0104..0x0105` restent inutilisés. Un même flag pilote ne peut être déclaré par deux packs lors de l'apply.

La métatuile General 3 représente actuellement un panneau, pas une bride métallique démontrée. Le rendu, l'accès extérieur, les déplacements, la progression, l'audio, les mesures FR et la persistance restent à qualifier. Voir [le rapport et le correctif proposé](../../../../../docs/act2/qualification/C2_4_REPRISE.md).

Contrôle structurel local : `python3 -I tools/workshop/examples/act2_playable/scene_c24/check.py`. Il ne remplace pas une validation avec arbre ni un test sur Thor.
