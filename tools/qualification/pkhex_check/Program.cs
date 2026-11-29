using System.Buffers.Binary;
using System.Text.Json;
using PKHeX.Core;

// Diagnostic en lecture seule ; les indices et offsets du rapport commencent à zéro.
const int SaveSize = 128 * 1024, SectorSize = 4096, SectorCount = 14;
const uint Signature = 0x08012025;
var report = new Report();
int code = 2;
try
{
    if (args.Length != 1) throw new ArgumentException("Usage: pkhex_check fichier.sav");
    byte[] data = File.ReadAllBytes(args[0]);
    report.SizeBytes = data.Length;
    if (data.Length != SaveSize) throw new InvalidDataException("Taille attendue : 131072 octets.");
    int[] lengths = [0xF2C, 0xF80, 0xF80, 0xF80, 0xF08,
                     0xF80, 0xF80, 0xF80, 0xF80, 0xF80, 0xF80, 0xF80, 0xF80, 0x7D0];
    var slots = new List<Slot>();
    for (int slot = 0; slot < 2; slot++)
    {
        var sectors = new List<Sector>();
        for (int physical = 0; physical < SectorCount; physical++)
        {
            int offset = (slot * SectorCount + physical) * SectorSize;
            var span = data.AsSpan(offset, SectorSize);
            ushort id = BinaryPrimitives.ReadUInt16LittleEndian(span[0xFF4..]);
            ushort stored = BinaryPrimitives.ReadUInt16LittleEndian(span[0xFF6..]);
            uint signature = BinaryPrimitives.ReadUInt32LittleEndian(span[0xFF8..]);
            uint counter = BinaryPrimitives.ReadUInt32LittleEndian(span[0xFFC..]);
            ushort? calculated = null;
            if (id < lengths.Length)
            {
                uint sum = 0;
                for (int i = 0; i < lengths[id]; i += 4)
                    sum = unchecked(sum + BinaryPrimitives.ReadUInt32LittleEndian(span[i..]));
                calculated = unchecked((ushort)((sum & 0xFFFF) + (sum >> 16)));
            }
            sectors.Add(new Sector(physical, offset, id, signature, counter, stored, calculated,
                signature == Signature && calculated.HasValue && stored == calculated.Value));
        }
        bool complete = sectors.All(s => s.Valid) && sectors.Select(s => s.Id).Distinct().Count() == 14
            && sectors.Select(s => s.Counter).Distinct().Count() == 1;
        slots.Add(new Slot(slot, complete, complete ? sectors[0].Counter : null, sectors));
    }
    report.Slots = slots;
    var valid = slots.Where(s => s.Complete).ToArray();
    if (valid.Length == 0) throw new InvalidDataException("Aucun slot complet et cohérent.");
    Slot active = valid[0];
    if (valid.Length == 2)
    {
        uint delta = unchecked(valid[1].Counter!.Value - valid[0].Counter!.Value);
        if (delta == 0 || delta == 0x80000000)
            throw new InvalidDataException("Compteurs de slots ambigus ; sélection impossible.");
        if (delta < 0x80000000) active = valid[1];
    }
    report.ActiveSlot = active.Index;
    // La sélection propre à PKHeX doit être comparée au calcul ci-dessus lors de la qualification.
    if (!SaveUtil.TryGetSaveFile(data, out var sav) || sav is not SAV3E) throw new InvalidDataException("PKHeX ne reconnaît pas une sauvegarde Émeraude.");
    for (int i = 0; i < sav.PartyCount; i++) AddPokemon(sav.GetPartySlotAtIndex(i), "party", null, i);
    for (int box = 0; box < sav.BoxCount; box++)
        for (int i = 0; i < sav.BoxSlotCount; i++) AddPokemon(sav.GetBoxSlotAtIndex(box, i), "box", box, i);
    report.Status = report.Pokemon.Any(p => !p.Valid) ? "FAIL" : "ANALYZED_UNQUALIFIED";
    code = report.Status == "FAIL" ? 1 : 0;
}
catch (Exception ex)
{
    report.Status = "ERROR";
    report.Error = $"{ex.GetType().Name}: {ex.Message}";
}
Console.WriteLine(JsonSerializer.Serialize(report, new JsonSerializerOptions { WriteIndented = true, PropertyNamingPolicy = JsonNamingPolicy.SnakeCaseLower }));
return code;

void AddPokemon(PKM pk, string area, int? box, int index)
{
    if (pk.Species == 0) return;
    var analysis = new LegalityAnalysis(pk);
    report.Pokemon.Add(new Pokemon(area, box, index, pk.Species, pk.IsEgg, analysis.Valid, analysis.Report()));
}

sealed class Report
{
    public string Schema { get; } = "ee-pkhex-check-v1";
    public string PkhexCoreVersion { get; } = "26.10.18";
    public string Status { get; set; } = "ERROR";
    public int? SizeBytes { get; set; }
    public List<Slot> Slots { get; set; } = [];
    public int? ActiveSlot { get; set; }
    public List<Pokemon> Pokemon { get; } = [];
    public string? Error { get; set; }
}
record Sector(int PhysicalIndex, int Offset, ushort Id, uint Signature, uint Counter, ushort StoredChecksum, ushort? CalculatedChecksum, bool Valid);
record Slot(int Index, bool Complete, uint? Counter, List<Sector> Sectors);
record Pokemon(string Area, int? Box, int Index, ushort Species, bool IsEgg, bool Valid, string Details);
