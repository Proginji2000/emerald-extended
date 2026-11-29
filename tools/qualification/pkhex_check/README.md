# pkhex_check — squelette non qualifié

Lecture seule d'une sauvegarde Émeraude brute de 131072 octets ; JSON sur stdout, diagnostic d'erreur inclus. Aucune sauvegarde, binaire ou donnée de joueur ne doit être ajoutée au dépôt. Version `PKHeX.Core` 26.10.18 fixée exactement ; SDK .NET 10 requis. GPL-3.0-or-later pour PKHeX.Core : vérifier les obligations applicables avant redistribution.

Depuis la racine du dépôt, sur une machine autorisée disposant de .NET 10 et d'un accès NuGet, en gardant les fichiers privés dans un répertoire local protégé hors dépôt :

```sh
dotnet --version
dotnet restore tools/qualification/pkhex_check/pkhex_check.csproj
dotnet build tools/qualification/pkhex_check/pkhex_check.csproj --no-restore -c Release
dotnet run --project tools/qualification/pkhex_check/pkhex_check.csproj --no-build -c Release -- /chemin/prive/copie.sav > /chemin/prive/rapport.json
```

Vérifier que les deux chemins désignent des fichiers distincts : la redirection shell écrase la destination avant le lancement. Ne jamais désigner la sauvegarde comme destination. `0` indique une analyse terminée sans Pokémon signalé invalide, **pas** une qualification ; `1` indique au moins un Pokémon rejeté ; `2` indique une erreur d'entrée ou d'analyse. Une absence de Pokémon n'est pas une preuve positive. Les index des slots, boîtes, positions et offsets sont en base zéro. Les deux slots comprennent chacun 14 secteurs de 4096 octets ; les quatre derniers secteurs du fichier ne sont pas analysés. Un slot est complet si les 14 identifiants 0–13 sont uniques, signatures et checksums valides et compteur identique. Les compteurs sont comparés modulo 2³² ; égalité et écart de 2³¹ sont ambigus et bloquants. Ces choix doivent être confrontés au moteur réel et à PKHeX avant usage décisionnel, notamment après interruption et dépassement de compteur.

Le rapport comprend taille, secteurs physiques et logiques, checksums stockés/calculés, signature, compteur, slot sélectionné, Pokémon d'équipe et de boîtes non vides et résultat détaillé PKHeX. Il peut contenir des informations sensibles dans les diagnostics : stockage local privé, aucune publication. Le slot sélectionné par ce squelette n'est pas encore comparé à celui chargé par PKHeX. `ANALYZED_UNQUALIFIED` n'est pas PASS. Des données corrompues peuvent échapper à la détection d'emplacements vides ; aucune couverture des autres stockages ou de la compatibilité des cartes n'est affirmée.

Compilation, API et exécution : **NOT MEASURED** dans cet environnement sans `dotnet`. Voir les scénarios et critères de qualification dans `docs/qualification/PKHEX_QUALIFICATION_PLAN.md`.
