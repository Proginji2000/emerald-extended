#!/usr/bin/env python3
"""Native flag/var audit and the logical -> native table of the Extended registry.

    python3 -I ee_ids.py audit --tree TREE [--repo REPO] [--out native_ids.json] [--report audit.json]

The audit reads a prepared pokeemerald tree (and, optionally, the repo's own
patches and ports) and lists the `FLAG_UNUSED_*` / `VAR_UNUSED_*` ids that are
really unused: no mention anywhere but their own #define, no numeric use in a
script command or a C accessor, outside every derived range (temp, trainer,
rematch registration, daily, special, arithmetic bases found in src/).
It then binds the logical keys of docs/architecture/ID_ALLOCATION.md to those
native ids. Lines inside workshop `ee:begin/ee:end` blocks and the workshop's
own `data/maps/Ee*` folders are ignored, so the audit can be replayed on a
work copy where packs were already applied. Python 3 stdlib only; read only
(except --out/--report).
"""
import argparse
import ast
import hashlib
import json
import operator
import re
import sys
from pathlib import Path

TEXT_SUFFIXES = ('.c', '.h', '.inc', '.s', '.json', '.txt', '.pory', '.patch', '.py', '.mk', '.ld')
TREE_ROOTS = ('src', 'include', 'data', 'asm', 'constants', '3ds_port/src', '3ds_port/include', '3ds_port/compat',
              '3ds_port/scripts', 'tools/port_common', 'builder')
REPO_ROOTS = ('patches', '3ds_port/src', '3ds_port/include', '3ds_port/scripts', 'android_port/src',
              'android_port/tools', 'tools')
# Proven occupied although named UNUSED (docs/architecture/ID_ALLOCATION.md).
KNOWN_OCCUPIED = {'vars': {0x404E: 'VAR_LAST_REPEL (patches/pokeemerald/0016-repel-prompt.patch)',
                           0x40F7: 'VAR_QUICK_BALL_LAST (patches/pokeemerald/0006-quick-ball.patch)'}}
DERIVED_WINDOW = 64     # conservative span after any `FLAG_X + expr` base found in src/
FLAG_CMDS = r'(?:setflag|clearflag|checkflag|goto_if_set|goto_if_unset|call_if_set|call_if_unset)'
VAR_CMDS = (r'(?:setvar|addvar|subvar|copyvar|copyvarifnotzero|compare|compare_var_to_value|goto_if_eq|goto_if_ne|'
            r'goto_if_lt|goto_if_ge|goto_if_le|goto_if_gt|call_if_eq|call_if_ne|call_if_lt|call_if_ge|call_if_le|'
            r'call_if_gt|map_script_2|buffernumberstring|switch)')
# Logical layout (ID_ALLOCATION.md): global keys, then the EE-015 pilot range.
LOGICAL = {
    'flags': [('flag', 0x0001, 0x0010, 'global'), ('flag', 0x0100, 0x01FF, 'pilot')],
    'vars': [('var', 0x0001, 0x0006, 'global'), ('var', 0x0100, 0x01FF, 'pilot')],
}
TABLE_VERSION = 1


class AuditError(RuntimeError):
    pass


_OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.FloorDiv: operator.floordiv,
        ast.Div: operator.floordiv, ast.Mod: operator.mod, ast.LShift: operator.lshift, ast.RShift: operator.rshift,
        ast.BitOr: operator.or_, ast.BitAnd: operator.and_}


def read(path):
    return Path(path).read_text(encoding='utf-8', errors='replace')


def defines(tree):
    """{name: expression} of every #define under include/constants."""
    out = {}
    for path in sorted((Path(tree) / 'include' / 'constants').glob('*.h')):
        for m in re.finditer(r'^\s*#\s*define\s+(\w+)[ \t]+([^\n]*)$', read(path), re.M):
            expr = re.sub(r'//.*|/\*.*?\*/', '', m.group(2)).strip()
            if expr:
                out.setdefault(m.group(1), expr)
    return out


def evaluate(name, table, depth=0):
    if depth > 40:
        raise AuditError('définition récursive : %s' % name)
    expr = table.get(name)
    if expr is None:
        raise AuditError('constante inconnue : %s' % name)
    py = re.sub(r'\b0x([0-9A-Fa-f]+)\b', lambda m: str(int(m.group(1), 16)), expr)
    py = re.sub(r'\b(\d+)[uUlL]+\b', r'\1', py).replace('/', '//').replace('////', '//')
    names = set(re.findall(r'\b[A-Za-z_]\w*\b', py))
    env = {n: evaluate(n, table, depth + 1) for n in names}

    def ev(node):
        if isinstance(node, ast.Expression):
            return ev(node.body)
        if isinstance(node, ast.Constant) and type(node.value) is int:
            return node.value
        if isinstance(node, ast.Name):
            return env[node.id]
        if isinstance(node, ast.BinOp) and type(node.op) in _OPS:
            return _OPS[type(node.op)](ev(node.left), ev(node.right))
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
            return -ev(node.operand)
        raise AuditError('expression non évaluable pour %s : %s' % (name, expr))
    try:
        return ev(ast.parse(py, mode='eval'))
    except SyntaxError:
        raise AuditError('expression non évaluable pour %s : %s' % (name, expr))


def value_or_none(name, table):
    try:
        return evaluate(name, table)
    except (AuditError, KeyError):
        return None


def iter_text(root):
    root = Path(root)
    if not root.exists():
        return
    for path in sorted(root.rglob('*')):
        if not path.is_file() or path.suffix not in TEXT_SUFFIXES:
            continue
        parts = path.relative_to(root).parts
        if {'build', '__pycache__', '.git', '.ee'} & set(parts):
            continue
        if any(p in ('maps', 'layouts') and i + 1 < len(parts) and re.match(r'Ee[A-Z]', parts[i + 1])
               for i, p in enumerate(parts)):
            continue    # workshop map folders (data/maps/EeXxx, data/layouts/EeXxx)
        yield path


def scan_lines(path):
    """Lines of a file outside workshop ee:begin/ee:end blocks, with their numbers."""
    inside = False
    for n, line in enumerate(read(path).splitlines(), 1):
        if re.search(r'\bee:begin\b', line):
            inside = True
            continue
        if re.search(r'\bee:end\b', line):
            inside = False
            continue
        if not inside:
            yield n, line


def derived_ranges(tree, table):
    """(lo, hi, why) id ranges occupied implicitly."""
    flags = []
    get = lambda n: value_or_none(n, table)  # noqa: E731
    pairs = [('TEMP_FLAGS_START', 'TEMP_FLAGS_END', 'flags temporaires'),
             ('TRAINER_FLAGS_START', 'TRAINER_FLAGS_END', 'flags de dresseurs'),
             ('DAILY_FLAGS_START', 'DAILY_FLAGS_END', 'flags quotidiens'),
             ('SPECIAL_FLAGS_START', 'SPECIAL_FLAGS_END', 'flags spéciaux (EWRAM)')]
    for lo, hi, why in pairs:
        a, b = get(lo), get(hi)
        if a is not None and b is not None:
            flags.append((a, b, '%s (%s..%s)' % (why, lo, hi)))
    reg, entries = get('TRAINER_REGISTERED_FLAGS_START'), get('REMATCH_TABLE_ENTRIES')
    if reg is not None and entries is not None:
        flags.append((reg, reg + entries - 1, 'enregistrements Match Call (TRAINER_REGISTERED_FLAGS_START + REMATCH_*)'))
    sysf = get('SYSTEM_FLAGS')
    if sysf is not None:
        flags.append((sysf, get('DAILY_FLAGS_START') or sysf, 'flags système (SYSTEM_FLAGS..)'))
    bases = []
    for path in iter_text(Path(tree) / 'src'):
        if path.suffix not in ('.c', '.h'):
            continue
        for n, line in scan_lines(path):
            for m in re.finditer(r'\b(FLAG_[A-Z0-9_]+)\s*\+\s*[A-Za-z_(]', line):
                v = get(m.group(1))
                if v is not None:
                    bases.append((v, v + DERIVED_WINDOW - 1, 'base arithmétique %s (%s:%d)' % (
                        m.group(1), path.relative_to(tree), n)))
    vars_ = []
    a, b = get('TEMP_VARS_START'), get('TEMP_VARS_END')
    if a is not None and b is not None:
        vars_.append((a, b, 'vars temporaires'))
    for path in iter_text(Path(tree) / 'src'):
        if path.suffix not in ('.c', '.h'):
            continue
        for n, line in scan_lines(path):
            for m in re.finditer(r'\b(VAR_[A-Z0-9_]+)\s*\+\s*[A-Za-z_(]', line):
                v = get(m.group(1))
                if v is not None:
                    vars_.append((v, v + 15, 'base arithmétique %s (%s:%d)' % (m.group(1), path.relative_to(tree), n)))
    return {'flags': flags + bases, 'vars': vars_}


def audit(tree, repo=None):
    tree = Path(tree)
    table = defines(tree)
    for need in ('FLAGS_COUNT', 'VARS_START', 'VARS_END'):
        if need not in table:
            raise AuditError('%s absent de include/constants : arbre inutilisable' % need)
    bounds = {'flags': (0, evaluate('FLAGS_COUNT', table) - 1),
              'vars': (evaluate('VARS_START', table), evaluate('VARS_END', table))}
    cand = {'flags': {}, 'vars': {}}
    occupied = {'flags': {}, 'vars': {}}
    for kind, rel, prefix in (('flags', 'include/constants/flags.h', 'FLAG_'), ('vars', 'include/constants/vars.h', 'VAR_')):
        text = read(tree / rel)
        for n, line in scan_lines(tree / rel):
            m = re.match(r'^\s*#\s*define\s+(%s\w+)\s+(\S.*)$' % prefix, line)
            if not m:
                continue
            name = m.group(1)
            v = value_or_none(name, table)
            if v is None or not bounds[kind][0] <= v <= bounds[kind][1]:
                continue
            if re.match(r'%sUNUSED_0x[0-9A-Fa-f]+$' % prefix, name):
                cand[kind].setdefault(v, {'name': name, 'value': v, 'define': '%s:%d' % (rel, n), 'refs': []})
            elif not re.match(r'(?:FLAG|VAR)_EE_', name):   # Extended aliases are checked by the table
                occupied[kind].setdefault(v, []).append('%s (%s:%d)' % (name, rel, n))
        del text
    # name references anywhere but the defining line
    roots = [tree / r for r in TREE_ROOTS] + ([Path(repo) / r for r in REPO_ROOTS] if repo else [])
    names = {c['name']: (kind, v) for kind in cand for v, c in cand[kind].items()}
    name_re = re.compile(r'\b(?:FLAG|VAR)_UNUSED_0x[0-9A-Fa-f]+\b')
    numeric = []
    flag_num = re.compile(r'^\s*%s\s+(0x[0-9A-Fa-f]+|\d+)\b' % FLAG_CMDS)
    var_num = re.compile(r'^\s*%s\s+(0x4[0-9A-Fa-f]{3})\b' % VAR_CMDS)
    c_num = re.compile(r'\b(Flag(?:Get|Set|Clear)|Var(?:Get|Set|GetIfExist)|GetVarPointer|GetFlagPointer)\(\s*(0x[0-9A-Fa-f]+|\d+)\s*[,)]')
    seen_roots = []
    for root in roots:
        if not root.exists():
            continue
        seen_roots.append(str(root))
        for path in iter_text(root):
            if repo and Path(repo) in path.parents:
                rel = 'repo:' + str(path.relative_to(repo))
            else:
                rel = str(path.relative_to(tree))
            is_patch = path.suffix == '.patch'
            for n, line in scan_lines(path):
                if is_patch and (not line.startswith('+') or line.startswith('+++')):
                    continue    # a patch only adds what its '+' lines say; context is the tree itself
                for hit in name_re.findall(line):
                    if hit in names:
                        kind, v = names[hit]
                        c = cand[kind][v]
                        if '%s:%d' % (rel, n) == c['define']:
                            continue
                        if re.match(r'^[+ ]?\s*#\s*define\s+(?:FLAG|VAR)_EE_\w+\s+%s\b' % hit, line):
                            c.setdefault('extended', []).append('%s:%d' % (rel, n))   # Extended-owned alias
                        else:
                            c['refs'].append('%s:%d' % (rel, n))
                m = flag_num.match(line)
                if m:
                    numeric.append(('flags', int(m.group(1), 0), '%s:%d' % (rel, n)))
                m = var_num.match(line)
                if m:
                    numeric.append(('vars', int(m.group(1), 16), '%s:%d' % (rel, n)))
                for m in c_num.finditer(line):
                    kind = 'flags' if 'Flag' in m.group(1) else 'vars'
                    numeric.append((kind, int(m.group(2), 0), '%s:%d' % (rel, n)))
    ranges = derived_ranges(tree, table)
    digest = hashlib.sha256()
    for rel in ('include/constants/flags.h', 'include/constants/vars.h'):
        digest.update(''.join(l + '\n' for _, l in scan_lines(tree / rel)).encode('utf-8'))
    report = {'constants_sha256': digest.hexdigest(), 'tree_roots': [str(Path(r).name) for r in seen_roots], 'bounds': {k: list(v) for k, v in bounds.items()},
              'derived_ranges': {k: [[lo, hi, why] for lo, hi, why in v] for k, v in ranges.items()},
              'numeric_uses': [[k, v, w] for k, v, w in numeric], 'flags': [], 'vars': []}
    for kind in ('flags', 'vars'):
        for v in sorted(cand[kind]):
            c = cand[kind][v]
            why = []
            if c['refs']:
                why.append('référencé : ' + ', '.join(c['refs'][:6]) + (' …' if len(c['refs']) > 6 else ''))
            if v in occupied[kind]:
                why.append('alias : ' + ', '.join(occupied[kind][v]))
            if v in KNOWN_OCCUPIED.get(kind, {}):
                why.append('occupé (preuve connue) : ' + KNOWN_OCCUPIED[kind][v])
            for lo, hi, r in ranges[kind]:
                if lo <= v <= hi:
                    why.append('plage dérivée : ' + r)
            for k2, nv, where in numeric:
                if k2 == kind and nv == v:
                    why.append('usage numérique : ' + where)
            report[kind].append({'name': c['name'], 'value': v, 'define': c['define'], 'free': not why, 'why': why,
                                 'extended_aliases': c.get('extended', [])})
    return report


def runs(values):
    out, cur = [], []
    for v in sorted(values):
        if cur and v == cur[-1] + 1:
            cur.append(v)
        else:
            if cur:
                out.append(cur)
            cur = [v]
    if cur:
        out.append(cur)
    return out


def bind(report, tree_commit):
    """Logical key -> native id table from the free ids of an audit."""
    free = {k: [e for e in report[k] if e['free']] for k in ('flags', 'vars')}
    by_value = {k: {e['value']: e for e in free[k]} for k in free}
    table = {'version': TABLE_VERSION, 'tree_commit': tree_commit,
             'constants_sha256': report.get('constants_sha256'),
             'source': 'tools/workshop/ee_ids.py audit (voir docs/workshop/NATIVE_ID_AUDIT.md)',
             'ranges': {}, 'flags': {}, 'vars': {}}
    # flags: pilot range on the longest run of free flags, global keys on the next one
    flag_runs = sorted(runs(by_value['flags']), key=lambda r: (-len(r), r[0]))
    var_pool = sorted(by_value['vars'])
    pools = {'flags': {'pilot': flag_runs[0] if flag_runs else [],
                       'global': flag_runs[1] if len(flag_runs) > 1 else []},
             'vars': {'global': var_pool[:6], 'pilot': var_pool[6:]}}
    for kind in ('flags', 'vars'):
        for prefix, lo, hi, group in LOGICAL[kind]:
            pool = pools[kind][group]
            count = min(hi - lo + 1, len(pool))
            table['ranges']['%s:%s' % (prefix, group)] = {
                'logical': ['0x%04X' % lo, '0x%04X' % (lo + count - 1) if count else None],
                'logical_reserved': ['0x%04X' % lo, '0x%04X' % hi], 'bound': count}
            for i in range(count):
                e = by_value[kind][pool[i]]
                table[kind]['%s:0x%04X' % (prefix, lo + i)] = {'native': '0x%X' % e['value'], 'symbol': e['name'],
                                                              'define': e['define']}
    return table


def load_table(path):
    data = json.loads(Path(path).read_text(encoding='utf-8'))
    check_table(data)
    return data


def check_table(data):
    """Internal coherence of native_ids.json; raises AuditError."""
    if data.get('version') != TABLE_VERSION:
        raise AuditError('native_ids.json : version %d attendue' % TABLE_VERSION)
    for kind, prefix in (('flags', 'flag'), ('vars', 'var')):
        natives = {}
        for key, e in data.get(kind, {}).items():
            m = re.fullmatch(r'%s:0x([0-9A-F]{4})' % prefix, key)
            if not m:
                raise AuditError('native_ids.json : clé invalide %s' % key)
            logical = int(m.group(1), 16)
            if not any(lo <= logical <= hi for p, lo, hi, g in LOGICAL[kind]):
                raise AuditError('native_ids.json : %s hors des plages logiques' % key)
            native = int(e['native'], 16)
            if native in natives:
                raise AuditError('native_ids.json : %s et %s partagent l\'ID natif %s' % (natives[native], key, e['native']))
            if native in KNOWN_OCCUPIED.get(kind, {}):
                raise AuditError('native_ids.json : %s lié à un ID occupé %s' % (key, e['native']))
            if not e['symbol'].startswith(('FLAG_UNUSED_0x', 'VAR_UNUSED_0x')):
                raise AuditError('native_ids.json : %s doit viser un symbole *_UNUSED_0x' % key)
            if int(e['symbol'].rsplit('0x', 1)[1], 16) != native:
                raise AuditError('native_ids.json : symbole et valeur divergent pour %s' % key)
            natives[native] = key
    return True


def verify_against_tree(data, tree, repo=None):
    """Re-run the audit: every bound native id must still be free. Returns a list of problems."""
    rep = audit(tree, repo)
    free = {k: {e['value'] for e in rep[k] if e['free']} for k in ('flags', 'vars')}
    why = {k: {e['value']: e['why'] for e in rep[k]} for k in ('flags', 'vars')}
    problems = []
    for kind in ('flags', 'vars'):
        for key, e in data.get(kind, {}).items():
            v = int(e['native'], 16)
            if v not in free[kind]:
                problems.append('%s -> %s n\'est plus libre dans l\'arbre : %s' % (
                    key, e['native'], '; '.join(why[kind].get(v, ['symbole absent']))))
    return problems


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = p.add_subparsers(dest='cmd', required=True)
    a = sub.add_parser('audit')
    a.add_argument('--tree', required=True)
    a.add_argument('--repo')
    a.add_argument('--commit', default='unknown')
    a.add_argument('--out')
    a.add_argument('--report')
    v = sub.add_parser('verify')
    v.add_argument('table')
    v.add_argument('--tree', required=True)
    v.add_argument('--repo')
    args = p.parse_args(argv)
    try:
        if args.cmd == 'audit':
            rep = audit(args.tree, args.repo)
            if args.report:
                Path(args.report).write_text(json.dumps(rep, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
            table = bind(rep, args.commit)
            if args.out:
                Path(args.out).write_text(json.dumps(table, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
            for kind in ('flags', 'vars'):
                free = [e for e in rep[kind] if e['free']]
                print('%s : %d candidats *_UNUSED, %d libres prouvés, %d exclus' % (
                    kind, len(rep[kind]), len(free), len(rep[kind]) - len(free)))
                for r in runs([e['value'] for e in free]):
                    print('  libres 0x%X..0x%X (%d)' % (r[0], r[-1], len(r)))
            for k, r in table['ranges'].items():
                print('liaison %s : %s (%d)' % (k, r['logical'], r['bound']))
            return 0
        data = load_table(args.table)
        problems = verify_against_tree(data, args.tree, args.repo)
        for pr in problems:
            print('ERROR : ' + pr)
        print('FAIL' if problems else 'PASS : %d flags, %d vars toujours libres' % (len(data['flags']), len(data['vars'])))
        return 1 if problems else 0
    except (AuditError, OSError, ValueError) as exc:
        print('FAIL : %s' % exc)
        return 1


if __name__ == '__main__':
    sys.exit(main())
