# EE-021 — Plan de qualification PKHeX / Gen III

## Statut et référence

**PARTIAL — outil et procédure préparés ; qualification NOT MEASURED.** Le contrat [V0.3](../EMERALD_EXTENDED_COMPATIBILITY.md) prévaut. La release et le paquet [PKHeX.Core 26.10.18](https://www.nuget.org/packages/PKHeX.Core/26.10.18) existent ; NuGet indique `net10.0` et une publication le 19 octobre 2026. Le projet fixe exactement cette version. Sa restauration, son API, sa compilation et son comportement n'ont pas été exécutés ici : `dotnet` est absent. Relever à l'exécution le SDK, le paquet restauré et son empreinte, le hash du code et celui du build Extended ; conserver ces preuves localement. Une version publiée n'est pas une version qualifiée.

Le squelette et les commandes headless sont dans [README](../../tools/qualification/pkhex_check/README.md). Utiliser une machine autorisée avec SDK .NET 10 et accès au paquet épinglé ; ne pas installer de dépendances sans autorisation applicable. Exécuter `dotnet --version`, `dotnet restore`, `dotnet build --no-restore` puis `dotnet run --no-build` selon le README. Conserver stdout dans un fichier JSON privé distinct de la sauvegarde ; recueillir aussi le code de sortie. Vérifier le paquet effectivement résolu et son intégrité avant de qualifier. Ne pas écraser l'entrée avec la redirection. Ne jamais transmettre les entrées ou rapports à un service externe.

## Données et isolation

- Fixtures synthétiques : générer localement des octets sans données de joueur pour tester taille, secteurs, signatures, checksum, IDs et compteurs. Les données arbitraires ne constituent pas une sauvegarde Émeraude jouable ni un cas positif de légalité. Répertorier le générateur, la graine, les attentes et les hashes dans un dossier privé. Aucune fixture n'est fournie ici.
- Jeux de test fonctionnels : copies locales appartenant au joueur, avec consentement, issues de la ROM originale ou d'Extended. Les garder séparées des fixtures synthétiques, hors dépôt et sauvegardées avant chaque opération. Ne publier ni ROM, save, Pokémon privé, identifiants, nom de joueur, rapport sensible ni captures sensibles.
- Ne jamais modifier PID, IV/EV, OT/TID/SID, origine, lieu, niveau ou indicateurs pour obtenir un verdict favorable. PKHeX est une analyse de règles, pas une attestation de provenance ou d'échange réel.

## Campagne reproductible

1. Sur fixtures synthétiques indépendantes, vérifier fichier absent et tailles 0, 131071 et 131073 : erreur et code 2. Vérifier une taille correcte sans slot valide : erreur et code 2. Vérifier chaque longueur de checksum selon l'ID 0–13, une corruption, signature invalide, ID répété ou hors plage, compteur incohérent ; vérifier secteurs permutés, un slot valide et l'autre invalide. Comparer valeurs à une implémentation indépendante.
2. Vérifier deux slots valides avec compteurs successifs dans les deux ordres, retour de 0xFFFFFFFF à 0, égalité et écart 0x80000000. Confirmer que les cas ambigus bloquent. Simuler une écriture interrompue sans modifier les originaux. Comparer le choix au moteur Gen III et au slot effectivement chargé par PKHeX ; tout désaccord est STOP. Le choix actuel est une hypothèse de travail, pas une preuve de compatibilité.
3. Avec copies privées contrôlées, vérifier reconnaissance Émeraude FR, cas connu légal et cas négatif intentionnellement construit dans une copie, puis œuf, équipe et plusieurs boîtes. Comparer chaque emplacement et verdict à PKHeX 26.10.18, y compris sortie détaillée. Vérifier les objets inhabituels et slots corrompus : l'absence d'une entrée ne prouve pas qu'elle est vide. Préciser les stockages non analysés. Conserver les attentes indépendantes et le nombre attendu de Pokémon.
4. Exécuter le [protocole aller-retour](SAVE_ROUNDTRIP_PROTOCOL.md). Analyser chaque copie aux étapes pertinentes, y compris les Pokémon produits par Extended. Tester séparément les échanges réels dans les deux sens sur supports autorisés, si le transport est disponible ; ne pas présumer Android↔GBA.
5. Pour chaque cas, noter localement identifiant, source synthétique ou privée, hypothèse, versions et hashes, commande, code retour, résultats attendus/observés et divergence. Un cas non exécuté est NOT MEASURED ; une dépendance absente bloque la campagne. Ne pas déduire PASS d'un code 0 seul.

## Rapport et décision

Le JSON `ee-pkhex-check-v1` fournit taille, deux ensembles de secteurs, checksums, compteurs, slot retenu et légalité par Pokémon de l'équipe et des boîtes. Les indices sont en base zéro. `ANALYZED_UNQUALIFIED` signifie seulement que l'analyse s'est terminée sans rejet détecté. `FAIL` signale un rejet ; `ERROR` une analyse interrompue. Un rapport partiel ou une absence de Pokémon ne démontre aucune couverture. Compléter le rapport de campagne séparé avec contexte, empreintes et vérifications de l'outil ; ne pas le commiter s'il contient des données privées.

**STOP** en cas d'écart de slot, checksum invalide sur le slot sélectionné, identité non reconnue, fichier privé menacé, API ou résultat incohérent, provenance incertaine ou invariant perdu. Conserver les copies et les diagnostics. Reprendre seulement après identification de la cause et reprise depuis une copie intègre. L'acceptation EE-021 exige les preuves complètes du contrat, y compris aller-retour, invariants et échanges pertinents : elles ne sont pas acquises par ce dossier.
