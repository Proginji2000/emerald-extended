#!/usr/bin/env python3
"""ee - Emerald Extended production workshop CLI (python3 stdlib only).

    ee new-map ID --out DIR [--tree T] [--attach MAP_ROUTE101:right]
    ee validate PACK [--tree T] [--strict]
    ee prepare-tree --src BUILT_TREE --dst WORK_TREE
    ee apply PACK --tree WORK_TREE
    ee build --tree WORK_TREE --repo REPO [--out DIR] [-j N]
    ee render-2d PACK --tree WORK_TREE --out PNG
    ee render-voxel PACK --tree WORK_TREE --out PNG [--at X,Y]

apply/build/render run against a COPY of the decomp tree (see docs/workshop/WORKFLOW.md);
the stages that compile (build, render-voxel) run on Linux, in WSL p21-ubuntu
through tools/p21/wsl_run.sh (tools/workshop/ee_wsl.sh wraps it).
Exit codes: 0 ok, 1 failed, 2 ok but checks NOT MEASURED (validate --strict).
"""
import argparse
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import ee_apply  # noqa: E402
import ee_pack  # noqa: E402
import ee_tree  # noqa: E402


def say(msg):
    print(msg, flush=True)


def cmd_new_map(a):
    pack = ee_pack.template(a.id, a.width, a.height, a.attach)
    if a.tree:
        att = pack['attach'][0]
        best = None
        for off in range(-a.height, 64):
            att['offset'] = off
            try:
                shared = ee_pack.neighbour_open_edge(pack, att, a.tree)
            except ee_tree.TreeError as exc:
                say('FAIL : %s' % exc)
                return 1
            mid = a.height // 2
            if shared and any(abs(y - mid) <= 1 for _, y in shared):
                best = off
                break
        if best is None:
            say('FAIL : aucun décalage ne raccorde l\'arête de %s' % att['map'])
            return 1
        att['offset'] = best
        say('offset de connexion calculé sur l\'arbre : %d' % best)
    out = Path(a.out) / a.id
    out.mkdir(parents=True, exist_ok=True)
    (out / 'pack.json').write_text(ee_pack.dumps(pack), encoding='utf-8')
    say('PASS : pack créé : %s' % (out / 'pack.json'))
    return 0


def cmd_validate(a):
    pack = ee_pack.load(a.pack)
    rep = ee_pack.validate(pack, tree=a.tree)
    for c in rep.checks:
        say('ok    : ' + c)
    for w in rep.warnings:
        say('warn  : ' + w)
    for e in rep.errors:
        say('ERROR : ' + e)
    if rep.errors:
        say('FAIL : %d erreur(s)' % len(rep.errors))
        return 1
    skipped = any('NOT MEASURED' in w or 'pas d\'arbre' in w for w in rep.warnings)
    say('PASS : pack valide%s' % (' (PARTIAL : contrôles de l\'arbre non faits)' if skipped else ''))
    return 2 if (skipped and a.strict) else 0


def cmd_prepare_tree(a):
    dst = ee_apply.prepare_tree(a.src, a.dst)
    say('PASS : copie de travail : %s' % dst)
    return 0


def cmd_apply(a):
    pack = ee_pack.load(a.pack)
    try:
        info = ee_apply.apply(pack, a.tree, patches=a.patches)
    except (ee_apply.ApplyError, ee_tree.TreeError) as exc:
        say('FAIL : %s' % exc)
        return 1
    say('PASS : appliqué : carte %s groupe %s num %d, %d dresseur(s) natif(s)' % (
        info['map'], info['group'], info['num'], len(info['trainers'])))
    for k, v in info['trainers'].items():
        say('       %s = %d' % (v['const'], v['value']))
    if info.get('maps'):
        say('       cartes : %s ; patch 0091 posé : %s ; crochets : %s' % (
            ', '.join(info['maps']), info.get('patched'), ', '.join(info.get('hooks', {})) or 'aucun'))
    return 0


def sh(cmd, cwd, env=None, log=None):
    say('+ ' + ' '.join(str(c) for c in cmd))
    full = dict(os.environ)
    full.update(env or {})
    r = subprocess.run([str(c) for c in cmd], cwd=str(cwd), env=full, capture_output=True, text=True)
    if log:
        Path(log).write_text(r.stdout + r.stderr, encoding='utf-8')
    if r.returncode != 0:
        tail = (r.stdout + r.stderr)[-1500:]
        raise RuntimeError('commande en échec (%d) : %s\n%s' % (r.returncode, ' '.join(str(c) for c in cmd), tail))
    return r.stdout


def venv_python(a):
    return a.python or os.environ.get('EE_PYTHON') or sys.executable


def cmd_build(a):
    tree = Path(a.tree).resolve()
    ee_apply.require_copy(tree)
    repo = Path(a.repo).resolve()
    port = tree / '3ds_port'
    out = Path(a.out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    py = venv_python(a)
    applied = ee_apply.jload(tree / '.ee' / 'applied.json') if (tree / '.ee' / 'applied.json').exists() else {}
    if not applied:
        say('FAIL : rien d\'appliqué dans cet arbre (ee apply d\'abord)')
        return 1
    try:
        sh(['make', '-f', repo / 'android_port' / 'android.mk', '-j%d' % a.jobs, 'PYTHON=' + py, a.target],
           port, log=out / 'make.log')
        pak = out / 'emerald3ds-ee.pak'
        sh([py, tree / 'tools/port_common/staging.py', 'pak', '--romfs', 'romfs', '--out', pak,
            '--game-config', tree / 'include/constants/global.h'], port, log=out / 'pak.log')
    except RuntimeError as exc:
        say('FAIL : %s' % exc)
        return 1
    say(verify_build(tree, applied, pak, out))
    return 0


def verify_build(tree, applied, pak, out):
    """Evidence that the new content reached the engine data inside the pak."""
    sys.path.insert(0, str(Path(tree) / 'builder'))
    from emerald3ds_builder import pak as pakmod
    with pakmod.PakReader(pak) as r:
        r.verify()
        blobs = {p: r.read(p) for p in ('maps/layouts.bin', 'scripts/scripts.bin', 'gamedata/gamedata.bin')}
    lines = ['pak %s : %d octets, sha256 %s' % (pak, Path(pak).stat().st_size,
                                              hashlib.sha256(Path(pak).read_bytes()).hexdigest()[:16])]
    for pid, info in applied.items():
        block = bytes.fromhex(info['blockdata_hex'])
        lines.append('%s : blockdata dans maps/layouts.bin : %s' % (pid, block in blobs['maps/layouts.bin']))
        for key, hx in info['texts'].items():
            raw = bytes.fromhex(hx)
            where = [n for n, b in blobs.items() if raw in b]
            lines.append('%s : texte %s (%d o) trouvé dans : %s' % (pid, key, len(raw), ', '.join(where) or 'AUCUN'))
    return 'PASS : build\n' + '\n'.join(lines)


def _pick_map(pack, a):
    if 'map' in pack:
        return pack['map']
    if getattr(a, 'map', None):
        hit = [x for x in pack['maps'] if x['name'] == a.map]
        if not hit:
            raise ee_pack.PackError('carte %s absente du pack' % a.map)
        return hit[0]
    return pack['maps'][0]


def cmd_render_2d(a):
    pack = ee_pack.load(a.pack)
    tree = Path(a.tree).resolve()
    sys.path.insert(0, str(tree / '3ds_port' / 'scripts'))
    try:
        from PIL import Image, ImageDraw  # noqa: E402
        import voxel_art  # noqa: E402
    except ImportError as exc:
        say('FAIL : PIL ou voxel_art indisponible (%s) ; lancer avec le Python du venv du projet' % exc)
        return 1
    m = _pick_map(pack, a)
    blocks = ee_tree.read_u16_file(tree / 'data/layouts' / m['name'] / 'map.bin')
    w, h = m['width'], m['height']
    pair = voxel_art.Pair(m['primary'], m['secondary'])
    cell = voxel_art.CELL
    img = Image.new('RGB', (w * cell, h * cell), (0, 0, 0))
    for y in range(h):
        for x in range(w):
            mt = blocks[y * w + x] & 0x3FF
            tile = Image.new('RGB', (cell, cell), (88, 168, 88))
            px = tile.load()
            for layer in (0, 1):
                for (tx, ty), rgb in pair.layer_pixels(mt, layer).items():
                    px[tx, ty] = rgb
            img.paste(tile, (x * cell, y * cell))
    d = ImageDraw.Draw(img)
    src = pack if 'map' in pack else m
    for kind, color, items in (('npc', (255, 255, 0), src.get('npcs', [])), ('trainer', (255, 0, 0), src.get('trainers', [])),
                               ('sign', (255, 255, 255), src.get('signs', []))):
        for e in items:
            x0, y0 = e['x'] * cell, e['y'] * cell
            d.rectangle([x0 + 3, y0 + 3, x0 + cell - 4, y0 + cell - 4], outline=color, width=2)
    img = img.resize((w * cell * a.scale, h * cell * a.scale), Image.NEAREST)
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    img.save(a.out)
    say('PASS : %s (%dx%d px, tuiles lues dans data/layouts/%s/map.bin de l\'arbre)' % (a.out, img.width, img.height, m['name']))
    return 0


def cmd_render_voxel(a):
    pack = ee_pack.load(a.pack)
    tree = Path(a.tree).resolve()
    port = tree / '3ds_port'
    py = venv_python(a)
    m = _pick_map(pack, a)
    out = Path(a.out).resolve()
    out.parent.mkdir(parents=True, exist_ok=True)
    exe = port / 'build' / 'voxel_mesh_dump.exe'
    try:
        if not exe.exists() or a.rebuild:
            sh(['gcc', '-std=c99', '-O2', '-Iinclude', '-Isrc/voxel', '-DPORT_LOG(...)=((void)0)', '-DVOXEL_HOST_FILES',
                '-DVOXEL_BUILDINGS_PATH="romfs/voxel/buildings.bin"',
                '-DVOXEL_RELIEF_PATH=(getenv("VOXEL_RELIEF") ? getenv("VOXEL_RELIEF") : "romfs/voxel/relief.bin")',
                '-DSIGN_MASK_PATH="romfs/voxel/signposts.bin"', 'tests/voxel_mesh_dump.c', 'src/voxel/voxel_mesh_builder.c',
                'src/voxel/voxel_tree.c', 'src/voxel/voxel_sign.c', 'src/voxel/voxel_building.c', 'src/voxel/voxel_relief.c',
                'src/voxel/voxel_grade.c', 'src/3ds_video_decode.c', '-lm', '-o', exe], port)
        at = a.at or '%d,%d' % (m['width'] // 2, m['height'] // 2)
        sh([py, 'scripts/voxel_scene.py', 'view', m['layout_id'], at, out, '--only', 'tex', '--scale', str(a.scale)], port)
    except RuntimeError as exc:
        say('FAIL : %s' % exc)
        return 1
    say('PASS : %s' % out)
    return 0


def build_parser():
    p = argparse.ArgumentParser(prog='ee', description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest='cmd', required=True)
    s = sub.add_parser('new-map')
    s.add_argument('id')
    s.add_argument('--out', default='packs')
    s.add_argument('--tree')
    s.add_argument('--width', type=int, default=20)
    s.add_argument('--height', type=int, default=20)
    s.add_argument('--attach', default='MAP_ROUTE101:right')
    s.set_defaults(fn=cmd_new_map)
    s = sub.add_parser('validate')
    s.add_argument('pack')
    s.add_argument('--tree')
    s.add_argument('--strict', action='store_true')
    s.set_defaults(fn=cmd_validate)
    s = sub.add_parser('prepare-tree')
    s.add_argument('--src', required=True)
    s.add_argument('--dst', required=True)
    s.set_defaults(fn=cmd_prepare_tree)
    s = sub.add_parser('apply')
    s.add_argument('pack')
    s.add_argument('--tree', required=True)
    s.add_argument('--patches', help='patches/pokeemerald du dépôt (patch 0091 si niveaux relatifs)')
    s.set_defaults(fn=cmd_apply)
    s = sub.add_parser('build')
    s.add_argument('--tree', required=True)
    s.add_argument('--repo', required=True)
    s.add_argument('--out', default='ee-out')
    s.add_argument('--target', default='romfs-data')
    s.add_argument('--python')
    s.add_argument('-j', '--jobs', type=int, default=8)
    s.set_defaults(fn=cmd_build)
    for name, fn in (('render-2d', cmd_render_2d), ('render-voxel', cmd_render_voxel)):
        s = sub.add_parser(name)
        s.add_argument('pack')
        s.add_argument('--tree', required=True)
        s.add_argument('--out', required=True)
        s.add_argument('--scale', type=int, default=2 if name == 'render-2d' else 3)
        s.add_argument('--python')
        s.add_argument('--map', help='ee-pack/2 : nom de la carte (défaut : la première)')
        if name == 'render-voxel':
            s.add_argument('--at')
            s.add_argument('--rebuild', action='store_true')
        s.set_defaults(fn=fn)
    return p


def main(argv=None):
    a = build_parser().parse_args(argv)
    try:
        return a.fn(a)
    except (ee_pack.PackError, ee_tree.TreeError, ee_apply.ApplyError, OSError) as exc:
        say('FAIL : %s' % exc)
        return 1


if __name__ == '__main__':
    sys.exit(main())
