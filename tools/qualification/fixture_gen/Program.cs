// Génère des sauvegardes Émeraude SYNTHÉTIQUES (aucune donnée du joueur) pour qualifier pkhex_check.
// Usage : fixture_gen <dossier de sortie>      Code 0 = toutes les attentes de génération tenues.
//
// Constat (PKHeX.Core 26.10.18, SaveUtil.GetVersionG3SAV) : une image Gen III est vue comme Émeraude seulement si
// l'octet 0xAC du secteur 0 (clé de chiffrement) est différent de 0 et de 1 ET si le secteur 0 contient au moins un octet
// non nul dans [0x890, 0xF2C) (zone BattleFrontier propre à Émeraude) ; sinon PKHeX répond « Rubis/Saphir ».
// Le nom du dresseur doit être initialisé à 0xFF (sinon octets 6-7 = 0 => « Japanese »).
using System.Buffers.Binary;
using PKHeX.Core;

var outDir = args.Length > 0 ? args[0] : ".";
Directory.CreateDirectory(outDir);
int failures = 0;
void Expect(bool ok, string what) { Console.WriteLine($"{(ok ? "OK  " : "FAIL")} {what}"); if (!ok) failures++; }

int[] lengths = [0xF2C, 0xF80, 0xF80, 0xF80, 0xF08, 0xF80, 0xF80, 0xF80, 0xF80, 0xF80, 0xF80, 0xF80, 0xF80, 0x7D0];

static void Checksum(Span<byte> sector, int length)
{
    uint sum = 0;
    for (int i = 0; i < length; i += 4) sum = unchecked(sum + BinaryPrimitives.ReadUInt32LittleEndian(sector[i..]));
    BinaryPrimitives.WriteUInt16LittleEndian(sector[0xFF6..], unchecked((ushort)((sum & 0xFFFF) + (sum >> 16))));
}

// Image de 128 Kio : deux slots de 14 secteurs valides (identifiants dans l'ordre), compteurs donnés.
byte[] Image(uint counterSlot0, uint counterSlot1)
{
    var d = new byte[128 * 1024];
    Array.Fill(d, (byte)0xFF);
    for (int slot = 0; slot < 2; slot++)
        for (int id = 0; id < 14; id++)
        {
            var s = d.AsSpan((slot * 14 + id) * 4096, 4096);
            s.Clear();
            BinaryPrimitives.WriteUInt16LittleEndian(s[0xFF4..], (ushort)id);
            BinaryPrimitives.WriteUInt32LittleEndian(s[0xFF8..], 0x08012025);
            BinaryPrimitives.WriteUInt32LittleEndian(s[0xFFC..], slot == 0 ? counterSlot0 : counterSlot1);
            if (id == 0)
            {
                s[..8].Fill(0xFF);                                          // nom du dresseur vide (international)
                BinaryPrimitives.WriteUInt32LittleEndian(s[0xAC..], 0x1234ABCD); // clé de chiffrement Émeraude
                BinaryPrimitives.WriteUInt16LittleEndian(s[0xEB8..], 1);    // BattleFrontier.battlePoints (pokeemerald global.h)
            }
            Checksum(s, lengths[id]);
        }
    return d;
}

// Sauvegarde vide : le slot le plus récent (compteur 2) est le slot 1 ; le slot 0 (compteur 1) est l'ancienne copie.
SAV3E NewSave(bool slot0Newest = false)
{
    var sav = new SAV3E(slot0Newest ? Image(2, 1) : Image(1, 2));
    sav.OT = "TEST"; sav.TID16 = 12345; sav.SID16 = 54321; sav.Language = (int)LanguageID.French;
    return sav;
}

byte[] Bytes(SaveFile sav) => sav.Write().ToArray();
void Save(string name, byte[] data) { File.WriteAllBytes(Path.Combine(outDir, name), data); Console.WriteLine($"wrote {name} ({data.Length} bytes)"); }
bool DetectsEmerald(byte[] data) => SaveUtil.TryGetSaveFile(data, out var s) && s is SAV3E;

// 1) vide valide, dans les deux ordres de slots
{
    var a = Bytes(NewSave()); Expect(DetectsEmerald(a), "valid_empty detecte comme SAV3E"); Save("valid_empty.sav", a);
    var b = Bytes(NewSave(true)); Expect(DetectsEmerald(b), "valid_empty_slot0_newest detecte comme SAV3E"); Save("valid_empty_slot0_newest.sav", b);
}

// 2) un Pokémon légal : starter Émeraude (rencontre statique) produit par PKHeX, accepté seulement s'il est Valid
PK3? legal = null;
{
    var sav = NewSave();
    var tpl = new PK3 { Species = (ushort)Species.Treecko };
    foreach (var e in EncounterMovesetGenerator.GenerateEncounters(tpl, sav, ReadOnlyMemory<ushort>.Empty, [GameVersion.E]))
    {
        if (e is not EncounterStatic3) continue;
        var pk = (PK3)e.ConvertToPKM(sav);
        if (!new LegalityAnalysis(pk).Valid) continue;
        legal = pk; break;
    }
    Expect(legal != null, "starter Treecko EncounterStatic3 Valid trouve");
    if (legal != null)
    {
        sav.SetPartySlotAtIndex(legal, 0);
        Expect(sav.PartyCount == 1, $"PartyCount == 1 (reel {sav.PartyCount})");
        Save("valid_starter.sav", Bytes(sav));
    }
}

// 2b) un Pokémon légal sauvage (rencontre de zone) : premier Valid parmi quelques espèces communes de Hoenn
{
    var sav = NewSave();
    PK3? wild = null; string desc = "";
    foreach (var sp in new[] { Species.Zigzagoon, Species.Poochyena, Species.Wurmple, Species.Taillow })
    {
        foreach (var e in EncounterMovesetGenerator.GenerateEncounters(new PK3 { Species = (ushort)sp }, sav, ReadOnlyMemory<ushort>.Empty, [GameVersion.E]))
        {
            if (e is not EncounterSlot3) continue;
            var pk = (PK3)e.ConvertToPKM(sav);
            if (!new LegalityAnalysis(pk).Valid) continue;
            wild = pk; desc = $"{sp} {e.GetType().Name} loc={e.Location} L{pk.CurrentLevel}"; break;
        }
        if (wild != null) break;
    }
    Console.WriteLine(wild != null ? $"wild legal: {desc}" : "wild legal: aucun trouve");
    if (wild != null) { sav.SetPartySlotAtIndex(wild, 0); Save("valid_wild.sav", Bytes(sav)); }
}

// 3) Pokémon forgé illégal : le starter légal rendu Mew (espèce impossible à ce lieu/niveau/origine)
if (legal != null)
{
    var sav = NewSave();
    var bad = (PK3)legal.Clone();
    bad.Species = (ushort)Species.Mew;
    bad.MetLevel = 50;
    bad.RefreshChecksum();
    var la = new LegalityAnalysis(bad);
    Expect(!la.Valid, "Mew forge est Invalid pour PKHeX");
    sav.SetPartySlotAtIndex(bad, 0);
    Save("invalid_forged.sav", Bytes(sav));
}

// 4) cas négatifs de structure (octets bruts, dérivés de valid_empty)
{
    var good = Bytes(NewSave());                    // slot 1 actif (compteur 2), slot 0 ancien (compteur 1)
    Save("neg_truncated.sav", good[..(good.Length - 1)]);

    var badActive = (byte[])good.Clone();           // checksum du secteur 1 du slot actif corrompu
    badActive[(14 + 1) * 4096 + 0x10] ^= 0x55;
    Save("neg_checksum_active_slot.sav", badActive);

    var badBoth = (byte[])badActive.Clone();        // idem sur le slot ancien : aucun slot complet
    badBoth[(0 + 1) * 4096 + 0x10] ^= 0x55;
    Save("neg_checksum_both_slots.sav", badBoth);

    var equal = (byte[])Image(7, 7);                // deux slots valides, même compteur
    var s = new SAV3E(equal); s.OT = "TEST"; s.Language = (int)LanguageID.French;
    // PKHeX n'écrit que son slot actif : on réaligne l'autre slot sur le même contenu pour que les deux restent complets
    var w = s.Write().ToArray();
    Array.Copy(w, 14 * 4096 * 0, w, 0, 0); // (pas d'effet ; slot 0 actif est écrit par PKHeX)
    var other = (byte[])w.Clone();
    Array.Copy(w, 0, other, 14 * 4096, 14 * 4096);  // slot 1 := copie du slot 0 (compteurs égaux à 7)
    Save("neg_equal_counters.sav", other);
}

Console.WriteLine(failures == 0 ? "GENERATION OK" : $"GENERATION FAILED ({failures})");
return failures == 0 ? 0 : 1;
