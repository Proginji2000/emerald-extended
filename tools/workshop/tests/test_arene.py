"""Inclut les contrôles du pack d'arène dans la suite standard de l'atelier."""
import importlib.util
from pathlib import Path

CHECK = Path(__file__).resolve().parents[1] / 'examples/act2_playable/arene/check.py'
spec = importlib.util.spec_from_file_location('act2_arene_check', CHECK)
arene_check = importlib.util.module_from_spec(spec)
spec.loader.exec_module(arene_check)


def load_tests(loader, tests, pattern):
    return loader.loadTestsFromTestCase(arene_check.ArenaChecks)
