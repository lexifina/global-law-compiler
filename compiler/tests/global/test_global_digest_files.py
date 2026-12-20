"""Rule fingerprinting must not rely on finalizers to close source files."""
import gc
from pathlib import Path
import unittest
import warnings


class RuleFiles(unittest.TestCase):
    def test_build_spec_closes_sources(self):
        self.check_package('ee_git')

    def test_gazette(self):
        from importlib.util import find_spec
        if find_spec("compiler.frontends.gazette") is None:
            self.skipTest("needs gazette overlay")
        if find_spec("compiler.frontends.gazette.ids_bind") is not None:
            self.check_package('gazette')
            return
        from compiler.frontends.gazette import idkeys
        root = Path(idkeys.__file__).parent
        self.check_digest(lambda: idkeys.build_spec_digests(
            '0' * 64, 'test-global-digest', [root / 'split.py', root / 'desig.py'], 'test'))

    def test_jp(self):
        self.check_package('jp_git')

    def test_scripts(self):
        self.check_package("scripts")

    def check_package(self, package):
        from importlib import import_module
        ids_bind = import_module('compiler.frontends.' + package + '.ids_bind')
        self.check_digest(lambda: ids_bind.build_spec(Path(ids_bind.__file__).parent, 'test'))

    def check_digest(self, build):
        gc.collect()
        with warnings.catch_warnings(record=True) as seen:
            warnings.simplefilter('always', ResourceWarning)
            digest = build()
            gc.collect()
        self.assertEqual(set(digest), {'schema', 'adapter', 'rules', 'labels'})
        self.assertEqual([str(w.message) for w in seen
                          if issubclass(w.category, ResourceWarning)], [])
