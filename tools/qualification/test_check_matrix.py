"""Tests sur mutations de l'inventaire et sur erreurs de lecture."""
import csv
import tempfile
import unittest
from pathlib import Path
import check_matrix as checker


class MatrixChecks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.fields, cls.original = checker.read_csv(checker.DEFAULT_MATRIX)

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.path = Path(self.tmp.name) / 'matrix.csv'
        self.rows = [row.copy() for row in self.original]

    def check(self):
        with self.path.open('w', encoding='utf-8', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=self.fields)
            writer.writeheader()
            writer.writerows(self.rows)
        return checker.check(self.path, checker.DEFAULT_REFERENCE)

    def test_inventory(self):
        self.assertEqual(self.check(), [])

    def test_missing_species(self):
        self.rows.pop()
        self.assertTrue(any('386' in e for e in self.check()))

    def test_duplicate_species(self):
        self.rows[1]['national_dex'] = self.rows[0]['national_dex']
        self.rows[1]['species_id'] = self.rows[0]['species_id']
        self.assertTrue(any('dupliquée' in e for e in self.check()))

    def test_wrong_species_for_number(self):
        self.rows[0]['species_id'], self.rows[1]['species_id'] = self.rows[1]['species_id'], self.rows[0]['species_id']
        self.assertTrue(any('hors référence' in e for e in self.check()))

    def test_missing_method_and_exception(self):
        self.rows[0]['proposition'] = ''
        self.assertTrue(any('champs vides' in e for e in self.check()))

    def test_unknown_method(self):
        self.rows[0]['proposition_type'] = 'rencontre_gen4'
        self.assertTrue(any('méthode non autorisée' in e for e in self.check()))

    def test_forbidden_forgery(self):
        self.rows[0]['proposition'] = 'Forger la provenance.'
        self.assertTrue(any('interdite détectée' in e for e in self.check()))

    def test_forbidden_level_evolution(self):
        self.rows[0]['proposition'] = 'Évolution par niveau 40.'
        self.assertTrue(any('interdite détectée' in e for e in self.check()))

    def test_exception_status_consistency(self):
        self.rows[0]['statut'] = 'démontré'
        self.rows[0]['proposition_type'] = 'exception'
        self.assertTrue(any('incohérents' in e for e in self.check()))

    def test_missing_file(self):
        self.assertTrue(any('lecture impossible' in e for e in checker.check(self.path, checker.DEFAULT_REFERENCE)))


if __name__ == '__main__':
    unittest.main()
