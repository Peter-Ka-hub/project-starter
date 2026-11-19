"""Przykładowe testy logiki i CLI. Uruchom: python -m unittest discover -s tests -v."""
import subprocess
import sys
import unittest
from pathlib import Path

from src.app import normalize_title

ROOT = Path(__file__).resolve().parents[1]


class TestTaskCLI(unittest.TestCase):
    def test_normalize_valid_title(self):
        self.assertEqual(normalize_title("  Zadanie  "), "Zadanie")

    def test_reject_empty_title(self):
        with self.assertRaises(ValueError):
            normalize_title("   ")

    def test_cli_valid(self):
        result = subprocess.run(
            [sys.executable, "-m", "src.app", "Zadanie"],
            cwd=ROOT, capture_output=True, text=True, timeout=10,
        )
        self.assertEqual(result.returncode, 0)
        self.assertIn("Zadanie", result.stdout)

    def test_cli_invalid(self):
        result = subprocess.run(
            [sys.executable, "-m", "src.app", " "],
            cwd=ROOT, capture_output=True, text=True, timeout=10,
        )
        self.assertEqual(result.returncode, 2)
        self.assertIn("Tytuł nie może być pusty", result.stderr)
