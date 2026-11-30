#!/usr/bin/env python3
"""Readers for a pokeemerald tree (the FR decomp tree built by tools/bootstrap.py).

Everything here reads facts from the tree instead of hard-coding them:
charmap, glyph widths, constants, free flag/var pools, layouts and tileset
attributes. Python 3 stdlib only; nothing is written.
"""
import json
import re
import struct
from pathlib import Path

ESCAPES = {'\\n': b'\xfe', '\\l': b'\xfa', '\\p': b'\xfb'}
TERMINATOR = b'\xff'
# Placeholders are replaced at run time (player name up to 7 glyphs); measure
# them at the widest glyph of the font so a long name still fits.
PLACEHOLDER_GLYPHS = 7


class TreeError(ValueError):
    pass


def read_text(path):
    return Path(path).read_text(encoding='utf-8', errors='replace')


def load_charmap(tree):
    """{token: bytes}; tokens are single characters or names such as PLAYER."""
    table = {}
    for raw in read_text(Path(tree) / 'charmap.txt').splitlines():
        line = raw.split('@', 1)[0].strip()
        m = re.match(r"^(?:'(.+)'|(\S+))\s*=\s*((?:[0-9A-Fa-f]{2}\s*)+)$", line)
        if not m:
            continue
        token = m.group(1) if m.group(1) is not None else m.group(2)
        if len(token) == 2 and token[0] == '\\' and token[1] in '\'"\\':
            token = token[1]
        table[token] = bytes(int(h, 16) for h in m.group(3).split())
    return table


def glyph_widths(tree, font='gFontNormalLatinGlyphWidths'):
    text = read_text(Path(tree) / 'src' / 'fonts.c')
    for m in re.finditer(r'%s\[(?:0x200)?\]\s*=\s*\{([^}]*)\}' % font, text):
        values = [int(v, 0) for v in re.findall(r'0x[0-9A-Fa-f]+|\d+', m.group(1))]
        if len(values) > 1:
            return values
    raise TreeError('largeurs de glyphes introuvables : ' + font)


def encode_pages(pages, charmap):
    """pages: list of pages, each a list of lines -> bytes (ends with 0xFF)."""
    out = bytearray()
    for pi, page in enumerate(pages):
        for li, line in enumerate(page):
            out += encode_line(line, charmap)
            if li < len(page) - 1:
                out += ESCAPES['\\n']
        out += ESCAPES['\\p'] if pi < len(pages) - 1 else b''
    return bytes(out) + TERMINATOR


def tokenize(line):
    """Split a line into tokens: {NAME} placeholders or single characters."""
    pos = 0
    while pos < len(line):
        if line[pos] == '{':
            end = line.find('}', pos)
            if end < 0:
                raise TreeError('accolade non fermée : %r' % line)
            yield line[pos + 1:end], True
            pos = end + 1
        else:
            yield line[pos], False
            pos += 1


def encode_line(line, charmap):
    out = bytearray()
    for token, is_name in tokenize(line):
        if token not in charmap:
            raise TreeError('caractère absent de la charmap FR : %r' % token)
        out += charmap[token]
    return bytes(out)


def line_width(line, charmap, widths):
    """Pixel width of one line in the normal font, measured from the tree."""
    total = 0
    for token, is_name in tokenize(line):
        if token not in charmap:
            raise TreeError('caractère absent de la charmap FR : %r' % token)
        code = charmap[token]
        if is_name:
            total += PLACEHOLDER_GLYPHS * max(widths[:0x100])
        else:
            total += widths[code[0]]
    return total


def decode_bytes(data, charmap):
    inverse = {}
    for token, code in charmap.items():
        if len(code) == 1 and (len(token) == 1) and code not in inverse:
            inverse[code] = token
    out = []
    for b in data:
        c = bytes([b])
        out.append('$' if c == TERMINATOR else '\n' if c == b'\xfe' else '\\p' if c == b'\xfb'
                   else inverse.get(c, '<%02X>' % b))
    return ''.join(out)


def message_window(tree):
    """(width_px, lines) of the field message box, from src/menu.c's window template."""
    text = read_text(Path(tree) / 'src' / 'menu.c')
    m = re.search(r'sStandardTextBox_WindowTemplates\[\]\s*=\s*\{(.*?)DUMMY_WIN_TEMPLATE', text, re.S)
    if not m:
        raise TreeError('sStandardTextBox_WindowTemplates introuvable dans src/menu.c')
    width = int(re.search(r'\.width\s*=\s*(\d+)', m.group(1)).group(1))
    height = int(re.search(r'\.height\s*=\s*(\d+)', m.group(1)).group(1))
    return width * 8, height * 8 // 16


def vanilla_text_lines(tree, widths):
    """Cross-check: measure every `<Map>_Text_*` string of the tree's map scripts.

    Returns (max_line_px, strings_measured). Control codes 0xFC/0xFD count as
    placeholders; line breaks are 0xFE/0xFA, page breaks 0xFB.
    """
    best, count = 0, 0
    for path in sorted((Path(tree) / 'data' / 'maps').glob('*/scripts.inc')):
        label, rows = None, []
        for line in read_text(path).splitlines() + ['']:
            m = re.match(r'^(\w+_Text_\w+)::?\s*$', line)
            if m:
                label, rows = m.group(1), []
                continue
            b = re.match(r'^\t\.byte\s+((?:0x[0-9A-Fa-f]{2},?)+)\s*$', line)
            if label and b:
                rows += [int(h, 16) for h in re.findall(r'0x([0-9A-Fa-f]{2})', b.group(1))]
            elif label and not line.strip() == '':
                label = None
            if label and not line.strip() and rows:
                data = bytes(rows)
                label, rows = None, []
                if not data.endswith(TERMINATOR):
                    continue
                width, i = 0, 0
                while i < len(data) - 1:
                    c = data[i]
                    if c in (0xFE, 0xFA, 0xFB):
                        best, width = max(best, width), 0
                    elif c == 0xFD:
                        width += PLACEHOLDER_GLYPHS * 6
                        i += 1
                    elif c == 0xFC:
                        i += 2 if len(data) > i + 1 and data[i + 1] in (1, 3, 4, 5, 6, 7, 8, 9, 0xA, 0xB, 0xD, 0xE, 0xF, 0x10) else 1
                    else:
                        width += widths[c]
                    i += 1
                best = max(best, width)
                count += 1
    return best, count


def defined_names(tree, relpath):
    out = {}
    for m in re.finditer(r'^\s*#\s*define\s+(\w+)\s+(.*)$', read_text(Path(tree) / relpath), re.M):
        out[m.group(1)] = m.group(2).split('//')[0].strip()
    return out


def define_int(tree, relpath, name):
    value = defined_names(tree, relpath).get(name)
    if value is None:
        raise TreeError('%s absent de %s' % (name, relpath))
    return int(value.strip('()'), 0)


def all_constants(tree):
    """Names #defined under include/constants (species, items, MAP_*, ...)."""
    names = set()
    for path in (Path(tree) / 'include' / 'constants').glob('*.h'):
        names.update(re.findall(r'^\s*#\s*define\s+(\w+)', read_text(path), re.M))
    return names


def reference_counts(tree, tokens, roots=('src', 'data', 'include', '3ds_port/src', '3ds_port/compat')):
    """Count lines mentioning each token outside build output (word match)."""
    wanted = set(tokens)
    counts = dict.fromkeys(wanted, 0)
    pat = re.compile(r'\b(?:FLAG|VAR)_UNUSED_0x[0-9A-Fa-f]+\b')
    for root in roots:
        base = Path(tree) / root
        if not base.exists():
            continue
        for path in base.rglob('*'):
            if not path.is_file() or path.suffix not in ('.c', '.h', '.inc', '.s', '.json', '.txt', '.pory'):
                continue
            if 'build' in path.parts:
                continue
            for hit in pat.findall(read_text(path)):
                if hit in counts:
                    counts[hit] += 1
    return counts


def unused_pool(tree, kind):
    """Natively free ids: UNUSED symbols whose only mention is their #define.

    kind 'flags' -> [(name, value)], kind 'vars' likewise. Verified by counting
    every mention in src/ data/ include/ and the port's own sources.
    """
    rel, prefix = {'flags': ('include/constants/flags.h', 'FLAG_UNUSED_0x'),
                   'vars': ('include/constants/vars.h', 'VAR_UNUSED_0x')}[kind]
    defs = {k: v for k, v in defined_names(tree, rel).items() if k.startswith(prefix)}
    counts = reference_counts(tree, defs)
    pool = []
    for name, raw in defs.items():
        value = int(raw.split()[0], 0)
        if counts[name] == 1:  # the #define line itself
            pool.append((name, value))
    return sorted(pool, key=lambda p: p[1])


def read_u16_file(path):
    raw = Path(path).read_bytes()
    return list(struct.unpack('<%dH' % (len(raw) // 2), raw[:len(raw) // 2 * 2]))


def layout_entry(tree, layout_id):
    data = json.loads(read_text(Path(tree) / 'data' / 'layouts' / 'layouts.json'))
    for entry in data['layouts']:
        if entry['id'] == layout_id:
            return entry
    raise TreeError('layout inconnu : ' + layout_id)


def layout_blocks(tree, layout_id):
    """(width, height, [u16 blocks]) of a vanilla layout, read from map.bin."""
    entry = layout_entry(tree, layout_id)
    return entry['width'], entry['height'], read_u16_file(Path(tree) / entry['blockdata_filepath'])


def map_json(tree, map_id):
    """map.json of a map by its MAP_ constant (searched by id field)."""
    for path in sorted((Path(tree) / 'data' / 'maps').glob('*/map.json')):
        if '"%s"' % map_id in read_text(path)[:200]:
            d = json.loads(read_text(path))
            if d.get('id') == map_id:
                return path, d
    raise TreeError('carte inconnue : ' + map_id)


def tileset_dir(tree, symbol):
    """data/tilesets/<primary|secondary>/<snake> of gTileset_X."""
    snake = re.sub(r'(?<!^)(?=[A-Z])', '_', symbol[len('gTileset_'):]).lower()
    for kind in ('primary', 'secondary'):
        p = Path(tree) / 'data' / 'tilesets' / kind / snake
        if p.is_dir():
            return p
    raise TreeError('tileset introuvable : ' + symbol)


def metatile_attribute(tree, primary, secondary, metatile):
    which = 0 if metatile < 0x200 else 1
    path = tileset_dir(tree, (primary, secondary)[which]) / 'metatile_attributes.bin'
    table = read_u16_file(path)
    index = metatile - which * 0x200
    if index >= len(table):
        raise TreeError('metatile %#x hors du tileset' % metatile)
    return table[index]
