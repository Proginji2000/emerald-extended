#!/usr/bin/env python3
"""Parse narrowly scoped Android dumps; fail closed on missing or ambiguous IDs."""
import re
import sys


def one(values, label):
    values = set(values)
    if len(values) != 1:
        raise ValueError(f"{label}: identifiant absent ou ambigu: {sorted(values)}")
    return values.pop()


def surface(text):
    matches = re.findall(r"(?im)^\s*Display\s+(\d+)\b[^\n]*\bport\s*[=:]\s*(\d+)\b[^\n]*", text)
    return one((i for i, p in matches if p == '131'), 'haut'), one((i for i, p in matches if p == '132'), 'bas')


def input_id(text):
    # Android dumps each logical display in a block headed by Display N or
    # Logical Display N; retain only a block containing the named device.
    blocks = re.split(r'(?im)(?=^\s*(?:Logical\s+)?Display\s+\d+\s*:)', text)
    found = []
    for block in blocks:
        if 'Screen-2' not in block:
            continue
        ids = re.findall(r'\bmDisplayId\s*[=:]\s*(\d+)\b', block)
        if not ids:
            header = re.match(r'\s*(?:Logical\s+)?Display\s+(\d+)\s*:', block, re.I)
            ids = [header.group(1)] if header else []
        found.extend(ids)
    return one(found, 'écran tactile')


try:
    data = sys.stdin.read()
    if sys.argv[1] == 'surface':
        print(*surface(data))
    elif sys.argv[1] == 'input':
        print(input_id(data))
    else:
        raise ValueError('mode inconnu')
except (ValueError, IndexError) as exc:
    print(f'Découverte impossible : {exc}', file=sys.stderr)
    sys.exit(1)
