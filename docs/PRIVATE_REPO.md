# Dépôt privé de développement Emerald Extended

- Dépôt de développement principal d'Emerald Extended ; le fork public `Proginji2000/emerald-android` reste l'espace des contributions communautaires et de la synchronisation upstream (Cer0-D Android, ZallaxDev 3DS). Licences et attributions : voir `LICENSE-PORT.md`, `NOTICE.md`, `docs/PROVENANCE.md`.
- Cet historique est celui du fork **sans `.github/workflows/`** : le broker GitHub P21 n'a pas la portée `workflow`, GitHub refuse donc tout push dont l'historique crée ou modifie un workflow. Les hachages de commit diffèrent de ceux du fork ; le contenu, les auteurs et les messages sont identiques. Le workflow amont est conservé pour référence dans `docs/upstream-ci/ci.yml.txt`.
- Aucune ROM, sauvegarde, clé privée ni APK : contrôle `tools/release_audit.py --strict` et analyse des objets avant publication.
- Les anciens numéros d'issues et de PR (#1 à #31) sont ceux du fork public.
