using System.Buffers.Binary;
using System.Security.Cryptography;
using System.Text.Json;
using PKHeX.Core;

// Nouveaux profils uniquement. Le chemin historique « qualif » reste séparé.
internal static class SyntheticProfiles
{
    const int Sector = 4096, Slot = 14 * Sector;
    static readonly int[] Lengths = [0xF2C, 0xF80, 0xF80, 0xF80, 0xF08, 0xF80, 0xF80, 0xF80, 0xF80, 0xF80, 0xF80, 0xF80, 0xF80, 0x7D0];
    const uint DefaultSeed = 0x50415353;
    record Pokemon(string Area, int Box, int Index, string Species, int Level, int HpCurrent, bool Valid);
    record Output(string File, string Expected, string Sha256, List<Pokemon> Pokemon);

    public static int Run(string[] args)
    {
        try
        {
            uint seed = DefaultSeed;
            string? manifest = null;
            for (int i = 3; i < args.Length; i++)
            {
                if (args[i] == "--seed" && ++i < args.Length && uint.TryParse(args[i], out var n)) seed = n;
                else if (args[i] == "--manifest" && ++i < args.Length && manifest == null) manifest = args[i];
                else throw new ArgumentException("options : --seed entier non signé décimal, --manifest fichier.json");
            }
            var basePath = Path.GetFullPath(args[1]);
            var target = Path.GetFullPath(args[2]);
            OutsideProject(target);
            if (manifest != null) OutsideProject(Path.GetFullPath(manifest));
            // Refuser tout écrasement, y compris d'une sauvegarde de base.
            if (File.Exists(target) || Directory.Exists(target)) throw new IOException("la sortie existe déjà");
            if (manifest != null && (File.Exists(manifest) || Directory.Exists(manifest) || Path.GetFullPath(manifest) == target))
                throw new IOException("le manifeste existe déjà ou coïncide avec la sortie");
            var original = File.ReadAllBytes(basePath);
            if (original.Length != 131072 || !SaveUtil.TryGetSaveFile(original, out var file) || file is not SAV3E sav)
                throw new InvalidDataException("base : sauvegarde Émeraude de 131072 octets requise");

            var team = MakeTeam(sav, seed);
            // Écarter les Pokémon hérités de la base : leur légalité n'est pas connue.
            for (int b = 0; b < sav.BoxCount; b++)
                for (int i = 0; i < sav.BoxSlotCount; i++) sav.SetBoxSlotAtIndex(new PK3(), b, i);
            for (int i = 0; i < 6; i++) sav.SetPartySlotAtIndex(team[i], i);
            if (sav.PartyCount != 6) throw new InvalidDataException("équipe incomplète");
            ResetBag(sav);
            sav.Money = 5000;
            var bytes = Normalize(sav);
            var outputs = new List<Output>();
            if (args[0] == "normal")
                Save(target, "PASS", bytes, outputs);
            else
            {
                Directory.CreateDirectory(target);
                void Add(string name, string expected, byte[] d) => Save(Path.Combine(target, name + ".sav"), expected, d, outputs, expected == "ERROR" ? bytes : null);
                SAV3E New() => new((byte[])bytes.Clone());
                var ko = New();
                for (int i = 5; i >= 1; i--) ko.SetPartySlotAtIndex(new PK3(), i);
                var fainted = (PK3)ko.GetPartySlotAtIndex(0);
                fainted.Stat_HPCurrent = 0;
                ko.SetPartySlotAtIndex(fainted, 0);
                if (ko.PartyCount != 1 || ko.GetPartySlotAtIndex(0).Stat_HPCurrent != 0)
                    throw new InvalidDataException("impossible de conserver le Pokémon K.O.");
                Add("01_un_pokemon_ko", "PASS", Normalize(ko));
                var full = New();
                for (int b = 0; b < full.BoxCount; b++)
                    for (int i = 0; i < full.BoxSlotCount; i++) full.SetBoxSlotAtIndex(team[(b * full.BoxSlotCount + i) % team.Count], b, i);
                Add("02_equipe_et_boites_pleines", "PASS", Normalize(full));
                var bag = New(); SaturateBag(bag); Add("03_sac_plein", "PASS", Normalize(bag));
                var rich = New(); rich.Money = 999999; Add("04_argent_max", "PASS", Normalize(rich));
                var poor = New(); poor.Money = 0; Add("05_argent_zero", "PASS", Normalize(poor));
                var reversed = (byte[])bytes.Clone(); SetCounters(reversed, 2, 1); Add("06_slot_zero_plus_recent", "PASS", reversed);
                var wrap = (byte[])bytes.Clone(); SetCounters(wrap, uint.MaxValue, 0); Add("07_compteur_modulo", "PASS", wrap);
                var bad = (byte[])bytes.Clone(); bad[Slot + Sector + 0x10] ^= 0x55; Add("08_slot_actif_corrompu", "ERROR", bad);
                var both = (byte[])bad.Clone(); both[Sector + 0x10] ^= 0x55; Add("09_checksums_invalides", "ERROR", both);
                Add("10_tronque", "ERROR", bytes[..^1]);
            }
            var json = JsonSerializer.Serialize(new { schema = "ee-synthetic-profiles-v1", profile = args[0], seed, files = outputs },
                new JsonSerializerOptions { WriteIndented = true, PropertyNamingPolicy = JsonNamingPolicy.SnakeCaseLower });
            if (manifest != null)
            {
                using var output = new StreamWriter(new FileStream(manifest, FileMode.CreateNew, FileAccess.Write));
                output.Write(json + "\n");
            }
            Console.WriteLine(json);
            return 0;
        }
        catch (Exception ex) { Console.Error.WriteLine($"profile_gen: {ex.Message}"); return 2; }
    }

    static void OutsideProject(string path)
    {
        // Refuser les liens symboliques sur le chemin, y compris les parents existants.
        for (string? p = path; p != null; p = Path.GetDirectoryName(p))
        {
            if ((File.Exists(p) || Directory.Exists(p)) && (File.GetAttributes(p) & FileAttributes.ReparsePoint) != 0)
                throw new IOException("chemin contenant un lien symbolique refusé : " + p);
            if (File.Exists(Path.Combine(p, ".git")) || Directory.Exists(Path.Combine(p, ".git")))
                throw new IOException("sortie dans un dépôt Git interdite");
            if (p == Path.GetPathRoot(p)) break;
        }
        foreach (var start in new[] { Directory.GetCurrentDirectory(), AppContext.BaseDirectory })
        {
            for (var dir = new DirectoryInfo(start); dir != null; dir = dir.Parent)
            {
                if (!Directory.Exists(Path.Combine(dir.FullName, "tools", "qualification", "profile_gen"))) continue;
                string root = Path.TrimEndingDirectorySeparator(dir.FullName) + Path.DirectorySeparatorChar;
                if (path.StartsWith(root, OperatingSystem.IsWindows() ? StringComparison.OrdinalIgnoreCase : StringComparison.Ordinal))
                    throw new IOException("sortie dans le dépôt interdite");
                break;
            }
        }
    }

    static List<PK3> MakeTeam(SAV3E sav, uint seed)
    {
        (Species species, int level)[] roster = [(Species.Swellow, 38), (Species.Manectric, 39), (Species.Breloom, 38),
            (Species.Pelipper, 36), (Species.Mightyena, 37), (Species.Linoone, 40)];
        var team = new List<PK3>();
        uint state = seed;
        uint Next() { state = unchecked(state * 0x41C64E6D + 0x6073); return state >> 16; }
        foreach (var (species, level) in roster)
        {
            PK3? result = null;
            foreach (var e in EncounterMovesetGenerator.GenerateEncounters(new PK3 { Species = (ushort)species }, sav, ReadOnlyMemory<ushort>.Empty, [GameVersion.E]))
            {
                // Les rencontres sauvages ont un niveau de capture fixe ici, indépendant de l'aléa de PKHeX.
                if (e is not EncounterSlot3 wild || wild.LevelMin > level) continue;
                var pk = (PK3)e.ConvertToPKM(sav);
                pk.Species = (ushort)species;
                pk.MetLevel = wild.LevelMin;
                pk.CurrentLevel = (byte)level;
                // Méthode 1 Gen III : PID puis deux mots d'IV consécutifs du LCRNG.
                uint lo = Next(), hi = Next(), a = Next(), b = Next();
                pk.PID = lo | (hi << 16);
                pk.IV_HP = (int)(a & 31); pk.IV_ATK = (int)((a >> 5) & 31); pk.IV_DEF = (int)((a >> 10) & 31);
                pk.IV_SPE = (int)(b & 31); pk.IV_SPA = (int)((b >> 5) & 31); pk.IV_SPD = (int)((b >> 10) & 31);
                pk.RefreshAbility((int)(pk.PID & 1));
                pk.ResetPartyStats(); pk.RefreshChecksum();
                // SetMoveset() n'est pas déterministe : les 4 dernières capacités de niveau, en ordre stable.
                var all = LearnSource3E.Instance.GetLearnset(pk.Species, 0).GetMoveRange((byte)level).ToArray();
                var learned = all.Length > 4 ? all[^4..] : all;
                pk.SetMoves(learned);
                pk.HealPP(); pk.ClearNickname(); pk.ResetPartyStats(); pk.RefreshChecksum();
                if (new LegalityAnalysis(pk).Valid) { result = pk; break; }
            }
            if (result == null) throw new InvalidDataException($"aucune rencontre légale pour {species}");
            team.Add(result);
        }
        return team;
    }

    // Les objets clés et CT/CS de progression sont conservés ; PC, objets, Balls et baies sont remis à zéro.
    static void ClearPocket(Span<byte> inventory, int offset, int count, ushort key)
    {
        for (int i = 0; i < count; i++)
        {
            BinaryPrimitives.WriteUInt16LittleEndian(inventory[(offset + i * 4)..], 0);
            BinaryPrimitives.WriteUInt16LittleEndian(inventory[(offset + i * 4 + 2)..], key);
        }
    }
    static void ResetBag(SAV3E sav)
    {
        var data = sav.LargeBlock.Inventory;
        ushort key = (ushort)sav.SmallBlock.SecurityKey;
        ClearPocket(data, 0, 50, 0); ClearPocket(data, 0xC8, 30, key);
        ClearPocket(data, 0x1B8, 16, key); ClearPocket(data, 0x2F8, 46, key);
        var inv = sav.Inventory;
        foreach (var (id, count) in new (ushort, int)[] { (13, 3), (21, 2), (4, 10) })
        {
            var pouch = inv.Pouches.First(p => p.CanContain(id));
            pouch.GiveItem(inv, id, count);
        }
        inv.CopyTo(sav);
        var saved = sav.LargeBlock.Inventory;
        if (CountPocket(saved, 0xC8, 30, 13, key) != 3 || CountPocket(saved, 0xC8, 30, 21, key) != 2 || CountPocket(saved, 0x1B8, 16, 4, key) != 10)
            throw new InvalidDataException("inventaire normal incohérent");
    }
    static int CountPocket(ReadOnlySpan<byte> data, int offset, int slots, ushort id, ushort key)
    {
        int total = 0;
        for (int i = 0; i < slots; i++)
            if (BinaryPrimitives.ReadUInt16LittleEndian(data[(offset + i * 4)..]) == id)
                total += BinaryPrimitives.ReadUInt16LittleEndian(data[(offset + i * 4 + 2)..]) ^ key;
        return total;
    }
    static void SaturateBag(SAV3E sav)
    {
        // 30 objets généraux différents ; Potion absente pour servir de récompense test.
        var data = sav.LargeBlock.Inventory;
        ushort key = (ushort)sav.SmallBlock.SecurityKey;
        for (int i = 0; i < 30; i++)
        {
            BinaryPrimitives.WriteUInt16LittleEndian(data[(0xC8 + i * 4)..], (ushort)(14 + i));
            BinaryPrimitives.WriteUInt16LittleEndian(data[(0xCA + i * 4)..], (ushort)(1 ^ key));
        }
    }

    static byte[] Normalize(SAV3E sav)
    {
        int active = (int)(typeof(SAV3).GetField("ActiveSlot", System.Reflection.BindingFlags.Instance | System.Reflection.BindingFlags.NonPublic)?.GetValue(sav)
            ?? throw new InvalidDataException("slot PKHeX inaccessible"));
        var data = sav.Write().ToArray();
        Array.Copy(data, active * Slot, data, (1 - active) * Slot, Slot);
        SetCounters(data, 1, 2);
        return data;
    }
    static void SetCounters(byte[] data, uint c0, uint c1)
    {
        for (int slot = 0; slot < 2; slot++) for (int i = 0; i < 14; i++)
        {
            var s = data.AsSpan(slot * Slot + i * Sector, Sector);
            BinaryPrimitives.WriteUInt32LittleEndian(s[0xFFC..], slot == 0 ? c0 : c1);
            int id = BinaryPrimitives.ReadUInt16LittleEndian(s[0xFF4..]);
            if ((uint)id >= Lengths.Length) throw new InvalidDataException("identifiant de secteur invalide");
            uint sum = 0;
            for (int j = 0; j < Lengths[id]; j += 4) sum = unchecked(sum + BinaryPrimitives.ReadUInt32LittleEndian(s[j..]));
            BinaryPrimitives.WriteUInt16LittleEndian(s[0xFF6..], unchecked((ushort)((sum & 0xFFFF) + (sum >> 16))));
        }
    }
    static void Save(string path, string expected, byte[] data, List<Output> outputs, byte[]? reference = null)
    {
        var pokemon = new List<Pokemon>();
        // Pour les images volontairement corrompues, la liste décrit le contenu sain de référence.
        if (expected == "PASS" || reference != null)
        {
            if (!SaveUtil.TryGetSaveFile(reference ?? data, out var s) || s is not SAV3E sav) throw new InvalidDataException("sortie non reconnue");
            var name = Path.GetFileName(path);
            if (name == "04_argent_max.sav" && sav.Money != 999999 || name == "05_argent_zero.sav" && sav.Money != 0)
                throw new InvalidDataException("argent incorrect après sérialisation");
            if (name == "03_sac_plein.sav")
            {
                var pocket = sav.LargeBlock.Inventory;
                var key = (ushort)sav.SmallBlock.SecurityKey;
                for (int i = 0; i < 30; i++)
                    if (BinaryPrimitives.ReadUInt16LittleEndian(pocket[(0xC8 + i * 4)..]) != 14 + i ||
                        (BinaryPrimitives.ReadUInt16LittleEndian(pocket[(0xCA + i * 4)..]) ^ key) != 1)
                        throw new InvalidDataException("poche objets non saturée après sérialisation");
            }
            void Add(PKM pk, string area, int box, int index)
            {
                if (pk.Species == 0) return;
                bool valid = new LegalityAnalysis(pk).Valid;
                if (!valid) throw new InvalidDataException($"Pokémon illégal : {area} {box}/{index}");
                pokemon.Add(new Pokemon(area, box, index, ((Species)pk.Species).ToString(), pk.CurrentLevel, pk.Stat_HPCurrent, valid));
            }
            for (int i = 0; i < sav.PartyCount; i++) Add(sav.GetPartySlotAtIndex(i), "party", -1, i);
            for (int b = 0; b < sav.BoxCount; b++) for (int i = 0; i < sav.BoxSlotCount; i++) Add(sav.GetBoxSlotAtIndex(b, i), "box", b, i);
        }
        using (var stream = new FileStream(path, FileMode.CreateNew, FileAccess.Write)) stream.Write(data);
        outputs.Add(new Output(Path.GetFileName(path), expected, Convert.ToHexString(SHA256.HashData(data)).ToLowerInvariant(), pokemon));
    }
}
