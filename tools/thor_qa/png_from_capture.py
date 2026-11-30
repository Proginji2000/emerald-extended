"""Convertit les deux captures de l'app (haut RGBA, bas RGB565 colonnes) en PNG, stdlib seule.
Usage: png_from_capture.py DOSSIER NOM  (lit NOM.top.rgba et NOM.bottom.raw)."""
import struct
import sys
import zlib


def png(path, w, h, rows):
    raw = b"".join(b"\x00" + r for r in rows)

    def ch(t, d):
        return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xFFFFFFFF)
    with open(path, "wb") as f:
        f.write(b"\x89PNG\r\n\x1a\n" + ch(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0))
                + ch(b"IDAT", zlib.compress(raw)) + ch(b"IEND", b""))


out, name = sys.argv[1:3]
d = open(f"{out}/{name}.top.rgba", "rb").read()
w = len(d) // (240 * 4)
png(f"{out}/{name}_top.png", w, 240,
    [b"".join(d[(y * w + x) * 4:(y * w + x) * 4 + 3] for x in range(w)) for y in range(240)])
r = open(f"{out}/{name}.bottom.raw", "rb").read()
rows = []
for y in range(280):
    row = bytearray()
    for x in range(320):
        i = (x * 280 + 279 - y) * 2
        c = r[i] | (r[i + 1] << 8)
        row += bytes((((c >> 11) & 31) << 3, ((c >> 5) & 63) << 2, (c & 31) << 3))
    rows.append(bytes(row))
png(f"{out}/{name}_bottom.png", 320, 280, rows)
print(f"{out}/{name}_top.png {out}/{name}_bottom.png")
