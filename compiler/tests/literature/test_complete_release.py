"""RFC 3986 section 1.2.2 and the ELI and URN:LEX resolvers: a published reference
must resolve. A lineage event in a closed publication that names an address no
version holds is a dangling reference. core-id checks this only for the versions
a caller declares complete (EXP-30216), so (1) the check must fire when the
release declares them, and (2) every production call of manifest.build or
manifest.check must say what it declares (FLAG-30122).
"""
import ast
import pathlib
import unittest

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[2]


class TestDeclaredRelease(unittest.TestCase):
    def test_absent_endpoint_refused_when_declared(self):
        manifest = pytest.importorskip("compiler.ids.manifest")
        canon = pytest.importorskip("compiler.ids.canon")
        planted = pytest.importorskip("compiler.tests.identity.test_planted")
        for side in ("to", "from"):
            with self.subTest(side=side):
                stores = planted.endpoints(True, side=side)
                with self.assertRaises(canon.IdentityError) as e:
                    manifest.build("g1", stores, complete=manifest.populated(stores))
                self.assertEqual(e.exception.code, "lineage_endpoint_absent")
                good = planted.endpoints(False, side=side)
                manifest.build("g1", good, complete=manifest.populated(good))

    def test_production_callers_declare(self):
        missing = []
        for path in sorted((ROOT / "compiler").rglob("*.py")):
            if "tests" in path.parts:
                continue
            try:
                tree = ast.parse(path.read_text(encoding="utf-8"))
            except (SyntaxError, UnicodeDecodeError):
                continue
            for node in ast.walk(tree):
                f = getattr(node, "func", None)
                if (isinstance(node, ast.Call) and isinstance(f, ast.Attribute)
                        and f.attr in ("build", "check")
                        and isinstance(f.value, ast.Name) and f.value.id == "manifest"
                        and not any(k.arg == "complete" for k in node.keywords)):
                    missing.append(f"{path.relative_to(ROOT)}:{node.lineno}")
        self.assertEqual(missing, [], "release calls without complete=")


if __name__ == "__main__":
    unittest.main()
