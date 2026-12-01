"""Executable model of the Extended export / return / rollback protocol.

Purpose: demonstrate (not assume) the conservation invariants of
docs/architecture/SAVE_MIGRATIONS.md. It models identities only (opaque ints),
never real saves or Pokemon. Standard library only.

Two protocols are explored exhaustively over bounded operation sequences,
with a crash injected after every write step followed by recovery:
  freeze=False  the behaviour currently written in SAVE_MIGRATIONS.md
                (the Extended lineage stays playable after an export);
  freeze=True   the lineage is frozen while an export receipt is open.

Authorities (places where a Pokemon is playable, as the app can know them):
  lineage   the CURRENT generation, if its status is ACTIVE;
  outside   the vanilla copy of an OPEN receipt;
  elsewhere Pokemon traded to another cartridge (cannot return as the same one).
Limits that no app can remove (stated, not modelled): a user copying files by
hand, and a vanilla file kept in use after its receipt was closed.
"""
from collections import namedtuple

Gen = namedtuple('Gen', 'mons prog status rid ret')  # ret: rid whose return built this generation
Sys = namedtuple('Sys', 'gens cur ledger outside elsewhere quarantine nxt')
OPS = ('save', 'catch', 'export', 'trade', 'vcatch', 'ret', 'cancel', 'rollback')


def initial():
    g0 = Gen(frozenset({1, 2}), 0, 'ACTIVE', None, None)
    return Sys((g0,), 0, (), (), frozenset(), frozenset(), 3)


def cur(s):
    return s.gens[s.cur]


def open_rids(s):
    done = {e[1] for e in s.ledger if e[0] in ('return', 'cancel')}
    return [e[1] for e in s.ledger if e[0] == 'export' and e[1] not in done]


def outside_of(s, rid):
    return dict(s.outside).get(rid)


def put_outside(s, rid, mons):
    d = dict(s.outside)
    d[rid] = mons
    return s._replace(outside=tuple(sorted(d.items(), key=lambda kv: kv[0])))


def drop_outside(s, rid):
    return s._replace(outside=tuple(kv for kv in s.outside if kv[0] != rid))


def publish(s, gen):
    return s._replace(gens=s.gens + (gen,), cur=len(s.gens))


def exited(s):
    """Pokemon the ledger records as having left the lineage for good."""
    out = set(s.elsewhere)
    for e in s.ledger:
        if e[0] == 'return':
            out |= set(e[2])
    return frozenset(out)


def steps(s, op, arg, freeze):
    """Return the list of atomic write steps of an operation, or None if refused."""
    g = cur(s)
    rids = open_rids(s)
    if op == 'save':
        if freeze and g.status == 'EXPORTED':
            return None
        return [lambda x: publish(x, g._replace(prog=g.prog + 1))]
    if op == 'catch':
        if freeze and g.status == 'EXPORTED':
            return None
        return [lambda x: publish(x._replace(nxt=x.nxt + 1), g._replace(mons=g.mons | {x.nxt}, prog=g.prog + 1))]
    if op == 'export':
        if rids or g.status != 'ACTIVE' and freeze:
            return None
        rid = len([e for e in s.ledger if e[0] == 'intent']) + 1
        mons = g.mons
        out = [lambda x: x._replace(ledger=x.ledger + (('intent', rid),)),
               lambda x: put_outside(x, rid, mons)]
        if freeze:
            out.append(lambda x: publish(x, cur(x)._replace(status='EXPORTED', rid=rid)))
        out.append(lambda x: x._replace(ledger=x.ledger + (('export', rid),)))
        return out
    if op == 'trade':
        if not rids or not outside_of(s, rids[0]):
            return None
        rid = rids[0]
        m = min(outside_of(s, rid))
        def f(x):
            d = outside_of(x, rid) - {m}
            return put_outside(x, rid, d)._replace(elsewhere=x.elsewhere | {m})
        return [f]
    if op == 'vcatch':
        if not rids:
            return None
        rid = rids[0]
        return [lambda x: put_outside(x._replace(nxt=x.nxt + 1), rid, outside_of(x, rid) | {x.nxt})]
    if op == 'ret':
        if not rids:
            return None  # closed or unknown receipt (replay): refused, handled as an unlinked import
        rid = rids[0]
        vm = outside_of(s, rid)
        removed = tuple(sorted(m for m in s.elsewhere if m not in vm))
        return [lambda x: publish(x, Gen(vm, cur(x).prog, 'ACTIVE', None, rid)),
                lambda x: x._replace(ledger=x.ledger + (('return', rid, removed),)),
                lambda x: drop_outside(x, rid)]
    if op == 'cancel':
        if not rids:
            return None
        rid = rids[0]
        return [lambda x: x._replace(ledger=x.ledger + (('cancel', rid, 'ACK_OUTSIDE_COPY_MAY_EXIST'),)),
                lambda x: publish(x, cur(x)._replace(status='ACTIVE', rid=None))]
    if op == 'rollback':
        if rids or s.cur == 0:
            return None  # an open receipt must be closed (return or acknowledged cancel) first
        target = s.gens[0]
        def f(x):
            gone = exited(x)
            back = target.mons - gone
            q = x.quarantine | (target.mons & gone)
            return publish(x._replace(quarantine=q), Gen(back, target.prog, 'ACTIVE', None, None))
        return [f]
    return None


def recover(s, freeze):
    """Deterministic recovery run at startup. Never deletes a generation or a Pokemon."""
    led = s.ledger
    intents = [e[1] for e in led if e[0] == 'intent']
    for rid in intents:
        closed = any(e[0] in ('export', 'return', 'cancel') and e[1] == rid for e in led)
        if not closed:
            g = cur(s)
            if freeze and g.status == 'EXPORTED' and g.rid == rid:
                s = s._replace(ledger=s.ledger + (('export', rid),))       # roll forward
            else:
                s = s._replace(ledger=s.ledger + (('cancel', rid, 'RECOVERED_NOT_PUBLISHED'),))
                s = drop_outside(s, rid)                                     # app-owned temp, never handed out
    g = cur(s)
    if g.ret is not None and not any(e[0] == 'return' and e[1] == g.ret for e in s.ledger):
        removed = tuple(sorted(m for m in s.elsewhere if m not in g.mons))
        s = s._replace(ledger=s.ledger + (('return', g.ret, removed),))     # roll forward
    for rid, _ in s.outside:
        if rid not in open_rids(s):
            s = drop_outside(s, rid)
    g = cur(s)
    if freeze and g.status == 'EXPORTED' and g.rid not in open_rids(s):
        s = publish(s, g._replace(status='ACTIVE', rid=None))
    return s


def violations(s, freeze):
    """Invariants. Returns a list of names; empty means all hold."""
    bad = []
    g = cur(s)
    auth = []
    if g.status == 'ACTIVE':
        auth.append(('lineage', g.mons))
    for rid in open_rids(s):
        auth.append(('outside%d' % rid, outside_of(s, rid) or frozenset()))
    auth.append(('elsewhere', s.elsewhere))
    seen = {}
    for name, mons in auth:
        for m in mons:
            if m in seen:
                bad.append('DUPLICATION:%d in %s and %s' % (m, seen[m], name))
            seen[m] = name
    if g.status == 'ACTIVE' and (g.mons & exited(s)):
        bad.append('RESURRECTION')
    if g.status == 'EXPORTED' and g.rid not in open_rids(s):
        bad.append('FROZEN_WITHOUT_OPEN_RECEIPT')
    if freeze and g.status == 'ACTIVE' and open_rids(s):
        bad.append('PLAYABLE_WHILE_EXPORT_OPEN')
    return bad


def explore(freeze, depth=5, crash=True):
    """Exhaustive bounded exploration. Yields (trace, state, violations)."""
    start = initial()
    frontier = [((), start)]
    seen = {start}
    out = []
    for _ in range(depth):
        nxt = []
        for trace, s in frontier:
            for op in OPS:
                st = steps(s, op, None, freeze)
                if st is None:
                    continue
                cuts = range(len(st) + 1) if crash else [len(st)]
                for cut in cuts:
                    x = s
                    for f in st[:cut]:
                        x = f(x)
                    if cut < len(st):
                        x = recover(x, freeze)
                    label = trace + ((op, cut if cut < len(st) else 'ok'),)
                    out.append((label, x, violations(x, freeze)))
                    if x not in seen:
                        seen.add(x)
                        nxt.append((label, x))
        frontier = nxt
    return out
