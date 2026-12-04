// Profils de sauvegarde SYNTHÉTIQUES pour le paquet Emerald Dev uniquement (aucune donnée du joueur).
// Usage : profile_gen <profil: qualif|normal|limites> <sauvegarde de base brute 131072 o> <sortie>
// Seul le profil « qualif » (qualification fonctionnelle : équipe forte, ressources) est implémenté.
// Chaque Pokémon est produit par PKHeX à partir d'une rencontre Émeraude puis accepté seulement s'il est Valid.
using PKHeX.Core;

if (args.Length < 3) { Console.Error.WriteLine("usage: profile_gen <profil> <base.sav> <sortie.sav>"); return 2; }
var profile = args[0];
var data = File.ReadAllBytes(args[1]);
if (data.Length != 131072) { Console.Error.WriteLine("base: 131072 octets attendus"); return 2; }
if (!SaveUtil.TryGetSaveFile(data, out var sf) || sf is not SAV3E sav) { Console.Error.WriteLine("base: pas une sauvegarde Émeraude"); return 2; }
if (profile != "qualif") { Console.Error.WriteLine("profil non implémenté : " + profile); return 2; }

const int Level = 45;
// Équipe de qualification fonctionnelle : couverture de types, évolutions déjà atteintes à N.45.
Species[] candidates = [Species.Gardevoir, Species.Manectric, Species.Swellow, Species.Breloom, Species.Flygon,
                        Species.Mightyena, Species.Linoone, Species.Pelipper, Species.Sableye, Species.Slowbro, Species.Golbat];
var team = new List<PK3>();
foreach (var sp in candidates)
{
    if (team.Count == 6) break;
    PK3? ok = null; string why = "aucune rencontre";
    foreach (var e in EncounterMovesetGenerator.GenerateEncounters(new PK3 { Species = (ushort)sp }, sav, ReadOnlyMemory<ushort>.Empty, [GameVersion.E]))
    {
        var pk = (PK3)e.ConvertToPKM(sav);
        pk.Species = (ushort)sp;
        pk.CurrentLevel = Level;
        pk.SetMoveset();
        pk.HealPP();
        pk.RefreshAbility(0);
        pk.ClearNickname();
        pk.ResetPartyStats();
        pk.RefreshChecksum();
        var la = new LegalityAnalysis(pk);
        if (la.Valid) { ok = pk; why = $"{e.GetType().Name} loc={e.Location}"; break; }
        why = la.Report().Split('\n')[0];
    }
    Console.WriteLine($"{(ok != null ? "OK  " : "SKIP")} {sp}: {why}" + (ok != null ? $" moves={string.Join(",", ok.Moves)}" : ""));
    if (ok != null) team.Add(ok);
}
if (team.Count < 6) { Console.Error.WriteLine($"équipe incomplète : {team.Count}/6"); return 3; }

for (int i = 0; i < 6; i++) sav.SetPartySlotAtIndex(team[i], i);
if (sav.PartyCount != 6) { Console.Error.WriteLine($"PartyCount {sav.PartyCount} != 6"); return 4; }
sav.Money = 30000;

// Ressources (identifiants objets Gen III) : soins, rappels, Poké Balls ; suffisant pour finir le chapitre.
(ushort id, int qty)[] items = [(21, 30), (20, 10), (24, 10), (25, 5), (23, 15), (3, 25), (4, 25)];
foreach (var (id, qty) in items)
{
    var pouch = sav.Inventory.Pouches.FirstOrDefault(p => p.CanContain(id));
    if (pouch == null) { Console.Error.WriteLine($"objet {id}: aucune pouche"); return 5; }
    var given = pouch.GiveItem(sav.Inventory, id, qty);
    Console.WriteLine($"objet {id} x{qty} -> pouche {pouch.Type} ({given})");
}
sav.Inventory.CopyTo(sav);
File.WriteAllBytes(args[2], sav.Write().ToArray());
foreach (var pk in team) Console.WriteLine($"{(Species)pk.Species} N.{pk.CurrentLevel} PV={pk.Stat_HPMax} valid={new LegalityAnalysis(pk).Valid}");
return 0;
