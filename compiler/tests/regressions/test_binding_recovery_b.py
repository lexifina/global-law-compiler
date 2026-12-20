"""A rejected restart must not retire keys from a previously committed shard."""
from importlib import import_module
from importlib.util import find_spec
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest


class BindingRecovery(unittest.TestCase):
    def check_restart(self, module):
        package = 'compiler.frontends.' + module
        if find_spec(package.rsplit('.', 1)[0]) is None:
            self.skipTest('family not installed')
        minter = import_module(package).Minter
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / 'registry'
            writer = minter(str(path))
            pairs = {key: writer.work_expr(key) for key in ('case:a', 'case:b')}
            pin = writer.head()
            binding = Path(str(path) + '.bind.jsonl')
            saved = binding.read_bytes()
            lines = saved.splitlines(keepends=True)
            self.assertEqual(len(lines), 2)
            before = path.read_bytes()
            binding.write_bytes(lines[0])
            with self.assertRaises(ValueError):
                restarted = minter(str(path))
                if hasattr(restarted, 'verify_against'):
                    restarted.verify_against(pin)
            self.assertEqual(len(path.read_bytes().splitlines()), len(before.splitlines()))
            self.assertEqual(path.read_bytes(), before)
            binding.write_bytes(saved)
            restored = minter(str(path))
            self.assertEqual({key: restored.work_expr(key) for key in pairs}, pairs)
            self.assertEqual(restored.head(), pin)

    def test_primary(self):
        self.check_restart('courts.ident')

    def test_secondary(self):
        self.check_restart('courts2.common')
