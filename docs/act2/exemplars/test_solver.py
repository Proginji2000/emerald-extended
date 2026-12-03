import itertools
import unittest
from solver import CAP, HALTE, REQUIRED, candidates, propose, verify


class TestBalise(unittest.TestCase):
    def test_constraints_exhaustive(self):
        expected = {
            (False, False, False): 'ABC', (False, False, True): 'BC',
            (False, True, False): 'BC', (False, True, True): 'BC',
            (True, False, False): 'AB', (True, False, True): 'B',
            (True, True, False): 'B', (True, True, True): 'B',
        }
        for flags in itertools.product((False, True), repeat=3):
            with self.subTest(flags=flags):
                self.assertEqual(candidates(*flags), frozenset(expected[flags]))
        self.assertEqual(CAP & HALTE, {'B'})

    def test_evidence_and_choices(self):
        for missing in REQUIRED:
            self.assertEqual(propose(REQUIRED - {missing}, 'B'), 'preuves_incompletes')
        for choice, result in [('A', 'refus_sans_pose'), ('B', 'plan'),
                               ('C', 'refus_sans_pose'), ('D', 'choix_invalide')]:
            self.assertEqual(propose(REQUIRED, choice), result)

    def test_plan_is_not_verification(self):
        for plan, inspected, expected in [(False, False, False), (False, True, False),
                                          (True, False, False), (True, True, True)]:
            self.assertEqual(verify(plan, inspected), expected)


if __name__ == '__main__':
    unittest.main()
