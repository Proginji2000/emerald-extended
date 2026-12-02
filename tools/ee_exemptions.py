"""What `.ee/applied.json` may exempt from the "voxel inputs come from the ROM" rule.

The workshop (`ee apply`) writes original content that no ROM contains. gen_recipe lets exactly that
content be carried as literals, and nothing else. The record is a plain file in the tree, so it is
treated as untrusted input: every declared path is checked here, not trusted.
Standard library only.
"""
import re

# Shared files the workshop edits in place: mostly ROM content with a small change.
SHARED_FILES = (
    re.compile(r"^data/layouts/layouts\.json$"),
    re.compile(r"^data/maps/map_groups\.json$"),
    re.compile(r"^data/maps/[A-Za-z0-9_]+/map\.json$"),
)
SHARED_LITERAL_MAX_PERCENT = 25   # a real edit changes a few lines; wholesale exemption is refused


class ExemptionError(Exception):
    pass


def _clean(path):
    if not isinstance(path, str) or not path or path.startswith("/") or "\\" in path:
        raise ExemptionError("applied.json: invalid path %r" % (path,))
    if any(part in ("", ".", "..") for part in path.rstrip("/").split("/")):
        raise ExemptionError("applied.json: invalid path %r" % (path,))
    return path


def build(applied, maps, layouts):
    """Return (owned_dirs, shared_files) for a decoded applied.json.

    `maps` / `layouts` are the vtree entries (dicts with "id", "rom" and, for maps, "folder"; for
    layouts "id" and "name"). A directory is owned only if it is the folder of a map (or layout) the
    workshop declared AND that has no ROM symbol; a broader or foreign directory is refused.
    """
    declared_maps = {v["map"] for v in applied.values()}
    declared_layouts = {v["layout"] for v in applied.values()}
    ok_dirs = set()
    for m in maps:
        if m["rom"] is None and m["id"] in declared_maps:
            ok_dirs.add("data/maps/%s/" % m["folder"])
    for l in layouts:
        if "name" in l and l["rom"] is None and l["id"] in declared_layouts:
            ok_dirs.add("data/layouts/%s/" % l["name"].replace("_Layout", ""))
    owned, shared = set(), set()
    for entry in applied.values():
        for raw in entry.get("files", []):
            path = _clean(raw)
            if path.endswith("/"):
                if path not in ok_dirs:
                    raise ExemptionError("applied.json: %s is not the folder of a workshop map or layout "
                                         "without ROM symbol" % path)
                owned.add(path)
            elif any(p.match(path) for p in SHARED_FILES):
                shared.add(path)
            # Any other declared file (scripts, headers) is not a voxel input: nothing is exempted.
    return owned, shared


def literal_allowed(rel, size, literal, owned, shared):
    """May this voxel input need `literal` bytes of non-ROM data?"""
    if literal == 0:
        return True
    if any(rel.startswith(d) for d in owned):
        return True
    if rel in shared:
        return literal * 100 <= size * SHARED_LITERAL_MAX_PERCENT
    return False
