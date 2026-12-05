# Patchs Emerald Extended (hors amorçage)

`tools/bootstrap.py` applique `patches/pokeemerald/*.patch` **avant**
`tools/localize_french.py`, qui vérifie le sha256 des sources de l'arbre patché
épinglé. Un patch qui modifie ces sources (`0091`, `src/battle_main.c`) casse
cette vérification (`Source differs from the pinned patched tree`, constaté le
2026-12-05). Les patchs de ce dossier sont donc posés **après** la localisation,
par `ee apply --patches patches/ee`.
