"""Synthetic US Part cases must reach layout assertions under C01."""
import ast
from pathlib import Path
import unittest


class FixtureBasis(unittest.TestCase):
    def test_us_part_fixture_has_basis(self):
        path = Path(__file__).resolve().parents[1] / 'gazette' / 'test_adapter.py'
        if not path.is_file():
            self.skipTest('gazette tests not in this checkout')
        # Isolate the pure record factory from the test collector and harness.
        module = ast.parse(path.read_text(encoding='utf-8'))
        module.body = [f for f in module.body if isinstance(f, ast.FunctionDef) and f.name == 'rec']
        ns = {}
        exec(compile(module, str(path), 'exec'), ns)
        record = ns['rec']('us', unit='2:us-fr')
        self.assertTrue(any(record.get(k) for k in ('release', 'commit', 'retrieved_at')), record)
