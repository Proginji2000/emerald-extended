import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lineage_model as m  # noqa: E402


def first(freeze, kind):
    for trace, s, bad in m.explore(freeze, depth=4):
        if any(b.startswith(kind) for b in bad):
            return trace, bad
    return None


class LineageModel(unittest.TestCase):
    def test_current_protocol_duplicates_after_export(self):
        """M1 (P1) demonstrated: lineage stays playable, a Pokemon is traded out, both exist."""
        self.assertIsNotNone(first(False, 'DUPLICATION'))
        s = _run(_run(m.initial(), 'export', False), 'trade', False)
        self.assertIn('DUPLICATION:1 in lineage and elsewhere', m.violations(s, False))

    def test_freeze_protocol_has_no_violation_with_crashes(self):
        n = 0
        for trace, s, bad in m.explore(True, depth=5):
            n += 1
            if bad:  # only an explicitly acknowledged cancel may leave a risk, and it is on the ledger
                self.assertTrue(any(e[0] == 'cancel' and e[2] == 'ACK_OUTSIDE_COPY_MAY_EXIST' for e in s.ledger), (trace, bad))
                self.assertIn('cancel', [o for o, _ in trace], trace)
            self.assertEqual(s.gens[0], m.initial().gens[0], trace)  # original generation never touched
            self.assertLess(s.cur, len(s.gens))
        self.assertGreater(n, 1000)

    def test_freeze_without_acknowledged_cancel_is_clean(self):
        for trace, s, bad in m.explore(True, depth=5):
            if not any(e[0] == 'cancel' and e[2].startswith('ACK') for e in s.ledger):
                self.assertEqual(bad, [], trace)

    def test_generations_are_append_only(self):
        for trace, s, bad in m.explore(True, depth=4):
            self.assertGreaterEqual(len(s.gens), 1, trace)
            for e in s.ledger:  # ledger entries are tuples, never rewritten
                self.assertIsInstance(e, tuple)

    def test_replay_of_a_closed_receipt_is_refused(self):
        s = m.initial()
        for op in ('export', 'trade', 'ret'):
            s = _run(s, op, True)
        self.assertEqual(m.violations(s, True), [])
        self.assertIsNone(m.steps(s, 'ret', None, True))
        self.assertIn(1, m.exited(s))
        self.assertIn(1, s.elsewhere)

    def test_rollback_quarantines_instead_of_resurrecting(self):
        s = m.initial()
        for op in ('export', 'trade', 'ret', 'rollback'):
            s = _run(s, op, True)
        self.assertIn(1, s.quarantine)           # kept, recoverable by explicit decision
        self.assertNotIn(1, m.cur(s).mons)       # not playable twice
        self.assertEqual(m.violations(s, True), [])

    def test_rollback_refused_while_export_open(self):
        s = _run(m.initial(), 'export', True)
        s = _run(s, 'save', True) if m.steps(s, 'save', None, True) else s
        self.assertIsNone(m.steps(s, 'rollback', None, True))

    def test_freeze_refuses_new_commits_but_cancel_recovers_play(self):
        s = _run(m.initial(), 'export', True)
        self.assertIsNone(m.steps(s, 'save', None, True))
        self.assertIsNone(m.steps(s, 'catch', None, True))
        s = _run(s, 'cancel', True)
        self.assertEqual(m.cur(s).status, 'ACTIVE')
        self.assertTrue(any(e[0] == 'cancel' and 'ACK' in e[2] for e in s.ledger))  # risk recorded
        self.assertEqual(m.cur(s).mons, frozenset({1, 2}))  # nothing destroyed

    def test_cancelled_receipt_can_never_be_merged_back(self):
        """A confirmation is not a guarantee: after an acknowledged cancel the exported copy,
        whatever happens to it outside, is refused as a merge source in every later state."""
        for trace, s, bad in m.explore(True, depth=5):
            cancelled = [e[1] for e in s.ledger if e[0] == 'cancel' and e[2].startswith('ACK')]
            for rid in cancelled:
                self.assertNotIn(rid, m.open_rids(s), trace)
            if cancelled and not m.open_rids(s):
                self.assertIsNone(m.steps(s, 'ret', None, True), trace)

    def test_duplicate_only_through_acknowledged_cancel_and_both_ledgered(self):
        n = 0
        for trace, s, bad in m.explore(True, depth=5):
            if any(b.startswith('DUPLICATION') for b in bad):
                n += 1
                self.assertTrue(any(e[0] == 'cancel' and e[2].startswith('ACK') for e in s.ledger), trace)
        # Witness: the acknowledged-cancel path is reachable, so the loop above is not vacuous.
        self.assertGreater(n, 0)


def _run(s, op, freeze):
    for f in m.steps(s, op, None, freeze):
        s = f(s)
    return s


if __name__ == '__main__':
    unittest.main()
