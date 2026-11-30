# pkhex_check — outil qualifié sur fixtures synthétiques seulement

Lecture seule d'une sauvegarde Émeraude brute de 131072 octets ; JSON sur stdout, diagnostic d'erreur inclus. Aucune sauvegarde, binaire ou donnée de joueur ne doit être ajoutée au dépôt. Version `PKHeX.Core` 26.10.18 fixée exactement ; SDK .NET 10 requis. GPL-3.0-or-later pour PKHeX.Core : vérifier les obligations applicables avant redistribution.

Depuis la racine du dépôt, sur une machine autorisée disposant de .NET 10 et d'un accès NuGet, en gardant les fichiers privés dans un répertoire local protégé hors dépôt :

```sh
dotnet --version
dotnet restore tools/qualification/pkhex_check/pkhex_check.csproj
dotnet build tools/qualification/pkhex_check/pkhex_check.csproj --no-restore -c Release
dotnet run --project tools/qualification/pkhex_check/pkhex_check.csproj --no-build -c Release -- /chemin/prive/copie.sav > /chemin/prive/rapport.json
```

Vérifier que les deux chemins désignent des fichiers distincts : la redirection shell écrase la destination avant le lancement. Ne jamais désigner la sauvegarde comme destination. Statuts : `PASS` (code 0) = structure cohérente et tous les Pokémon analysés légaux selon les règles PKHeX 26.10.18 (ni provenance ni qualification) ; `PASS_STRUCTURE_ONLY` (0) = structure cohérente, aucun Pokémon (pas de preuve de légalité) ; `FAIL` (1) = au moins un Pokémon rejeté ; `ERROR` (2) = entrée ou structure invalide, dont : taille, aucun slot complet, compteurs égaux/ambigus, type détecté par PKHeX différent de SAV3E, slot retenu par PKHeX (champ privé `ActiveSlot`, lu par réflexion) différent du calcul de l'outil.

Identification Émeraude (constat PKHeX `SaveUtil.GetVersionG3SAV`) : l'octet 0xAC du secteur 0 doit être hors {0,1} et le secteur 0 doit contenir un octet non nul dans [0x890,0xF2C), sinon PKHeX répond Rubis/Saphir ; l'outil refuse alors (diagnostic `game_code_0xac`, `emerald_region_non_zero`). Une vraie sauvegarde Émeraude entièrement nulle dans cette zone serait refusée : limite non mesurée sur sauvegardes réelles. Les index des slots, boîtes, positions et offsets sont en base zéro. Les deux slots comprennent chacun 14 secteurs de 4096 octets ; les quatre derniers secteurs du fichier ne sont pas analysés. Un slot est complet si les 14 identifiants 0–13 sont uniques, signatures et checksums valides et compteur identique. Les compteurs sont comparés modulo 2³² ; égalité et écart de 2³¹ sont ambigus et bloquants. Ces choix doivent être confrontés au moteur réel et à PKHeX avant usage décisionnel, notamment après interruption et dépassement de compteur.

Le rapport comprend taille, secteurs physiques et logiques, checksums stockés/calculés, signature, compteur, slot sélectionné, Pokémon d'équipe et de boîtes non vides et résultat détaillé PKHeX. Il peut contenir des informations sensibles dans les diagnostics : stockage local privé, aucune publication. Le slot sélectionné par ce squelette n'est pas encore comparé à celui chargé par PKHeX. Des données corrompues peuvent échapper à la détection d'emplacements vides ; aucune couverture des autres stockages ou de la compatibilité des cartes n'est affirmée.

Compilation et exécution : mesurées dans WSL `p21-ubuntu` (.NET 10.0.404) par `tools/qualification/run_qualification.sh` ; résultats dans `docs/qualification/PKHEX_RESULTS.md`. Voir les scénarios et critères de qualification dans `docs/qualification/PKHEX_QUALIFICATION_PLAN.md`.
