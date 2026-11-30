// Génère des sauvegardes Émeraude SYNTHÉTIQUES (aucune donnée du joueur) pour qualifier pkhex_check.
// Usage : fixture_gen <dossier de sortie>
using PKHeX.Core;

var outDir = args.Length > 0 ? args[0] : ".";
Directory.CreateDirectory(outDir);

// Image Gen III de 128 Kio construite à la main (14 secteurs actifs, 2e emplacement vide), chargée par PKHeX.
SaveFile NewSave()
{
    int[] lengths = [0xF2C, 0xF80, 0xF80, 0xF80, 0xF08, 0xF80, 0xF80, 0xF80, 0xF80, 0xF80, 0xF80, 0xF80, 0xF80, 0x7D0];
    var data = new byte[128 * 1024];
    Array.Fill(data, (byte)0xFF);
    for (int id = 0; id < 14; id++)
    {
        var sector = data.AsSpan(id * 4096, 4096);
        sector.Clear();
        System.Buffers.Binary.BinaryPrimitives.WriteUInt16LittleEndian(sector[0xFF4..], (ushort)id);
        System.Buffers.Binary.BinaryPrimitives.WriteUInt32LittleEndian(sector[0xFF8..], 0x08012025);
        System.Buffers.Binary.BinaryPrimitives.WriteUInt32LittleEndian(sector[0xFFC..], 1);
    }
    // clé de sécurité non nulle (Émeraude), PKHeX la lit au décalage 0xAC du secteur 0
    System.Buffers.Binary.BinaryPrimitives.WriteUInt32LittleEndian(data.AsSpan(0xAC), 0x1234ABCD);
    for (int id = 0; id < 14; id++)
    {
        var sector = data.AsSpan(id * 4096, 4096);
        uint sum = 0;
        for (int i = 0; i < lengths[id]; i += 4)
            sum = unchecked(sum + System.Buffers.Binary.BinaryPrimitives.ReadUInt32LittleEndian(sector[i..]));
        System.Buffers.Binary.BinaryPrimitives.WriteUInt16LittleEndian(sector[0xFF6..], unchecked((ushort)((sum & 0xFFFF) + (sum >> 16))));
    }
    var sav = new SAV3E(data);
    sav.OT = "TEST"; sav.TID16 = 12345; sav.SID16 = 54321; sav.Language = (int)LanguageID.French;
    return sav;
}

void Write(string name, SaveFile sav) => File.WriteAllBytes(Path.Combine(outDir, name), sav.Write().ToArray());

// 1) vierge : structure valide, aucun Pokémon
Write("valid_empty.sav", NewSave());

// 2) valide : starter de la rencontre statique Émeraude produit par PKHeX lui-même
{
    var sav = NewSave();
    var template = new PK3 { Species = (ushort)Species.Treecko, CurrentLevel = 5 };
    var enc = EncounterMovesetGenerator.GenerateEncounters(template, sav, Array.Empty<ushort>(), [GameVersion.E])
        .First(e => e is EncounterStatic3);
    var pk = (PK3)enc.ConvertToPKM(sav);
    sav.SetPartySlotAtIndex(pk, 0);
    Write("valid_treecko.sav", sav);
    Console.WriteLine($"valid_treecko legal={new LegalityAnalysis(pk).Valid}");

    // 3) invalide : même Pokémon, niveau de rencontre modifié (provenance incohérente)
    var bad = (PK3)pk.Clone();
    bad.MetLevel = 50;
    bad.CurrentLevel = 5;
    bad.Species = (ushort)Species.Mew;
    sav.SetPartySlotAtIndex(bad, 0);
    Write("invalid_mew_forged.sav", sav);
    Console.WriteLine($"invalid_mew_forged legal={new LegalityAnalysis(bad).Valid}");
}
