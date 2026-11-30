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


def vanilla_text_lines(tree, charmap, widths, limit_files=None):
    """Measure every `.byte` text of the tree's map scripts: line widths in px.

    Returns (max_width, lines_measured, longest_page_lines). The window the
    text is drawn in is the engine's; the longest vanilla line is a measured
    upper bound that the game demonstrably fits.
    """
    best, count, pages = 0, 0, 0
    files = sorted((Path(tree) / 'data' / 'maps').glob('*/scripts.inc'))
    if limit_files:
        files = files[:limit_files]
    for path in files:
        for m in re.finditer(r'^\t\.byte ((?:0x[0-9A-Fa-f]{2},?)+)\s*$', read_text(path), re.M):
            data = bytes(int(h, 16) for h in re.findall(r'0x([0-9A-Fa-f]{2})', m.group(1)))
            if not data.endswith(TERMINATOR):
                continue
            # a script label's text is a sequence of .byte rows; rows are
            # fragments, so only whole strings that end here are measured
            line, width, nlines = 0, 0, 1
            i = 0
            while i < len(data) - 1:
                b = data[i]
                if b in (0xFE, 0xFA, 0xFB):
                    best = max(best, width)
                    count += 1
                    width = 0
                    nlines = nlines + 1 if b != 0xFB else 1
                    pages = max(pages, nlines)
                elif b in (0xFC, 0xFD):
                    i += 2 if b == 0xFD else 3
                    width += PLACEHOLDER_GLYPHS * 6 if b == 0xFD else 0
                    continue
                else:
                    width += widths[b]
                i += 1
            best = max(best, width)
            count += 1
    return best, count, pages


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
