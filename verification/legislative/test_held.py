"""Independent input binding. The table is not the source of truth."""
import unittest
from tempfile import TemporaryDirectory
from pathlib import Path
from draw import sha
from held import fingerprints, bind


class Binding(unittest.TestCase):
    def setUp(self):
        d = TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.root = Path(d.name).resolve()
        h = self.h = self.root / 'corpora' / 'unit'
        h.mkdir(parents=True)
        self.roots = {'unit':h}
        self.raw = b'\x00\x81\r\n'
        self.a = []
        for name in ['a', 'b']:
            (h / name).write_bytes(self.raw)
            self.a.append(dict(acquisition_id=name, path=name, holding='unit',
                               source_sha256=sha(self.raw)))
        self.blobs = {sha(self.raw):self.raw}

    def check(self):
        seen = list(fingerprints(self.root, self.roots, self.a))
        return bind(self.a, seen, self.blobs)

    def test_twins_are_independent(self):
        self.assertEqual(self.check()['matched'], 2)
        (self.h / 'a').write_bytes(b'x')
        v = self.check()
        self.assertEqual((v['matched'],v['drawn'],v['exceptions']), (1,2,['a']))

    def test_forged_source(self):
        forged = b'\x00\x81\n'
        self.a[1]['source_sha256'] = sha(forged)
        self.blobs[sha(forged)] = forged
        self.assertEqual(self.check()['exceptions'], ['b'])

    def test_corrupt_blob(self):
        self.blobs[sha(self.raw)] = self.raw + b'\n'
        self.assertEqual(self.check()['matched'], 0)

    def test_missing_or_duplicate(self):
        a = self.a
        rows = list(fingerprints(self.root, self.roots, a))
        for r in (rows[1:], [], rows+rows):
            with self.assertRaises(ValueError):
                bind(a, r, self.blobs)
        self.a.append(self.a[0])
        with self.assertRaises(ValueError):
            self.check()

    def test_wrong_path(self):
        rows = list(fingerprints(self.root, self.roots, self.a))
        self.a[0]['path'] = 'b'
        self.assertEqual(bind(self.a, rows, self.blobs)['matched'], 1)

    def test_scope(self):
        for bad in ('..', '/a', 'coe-ecthr/a'):
            self.a[0]['path'] = bad
            with self.assertRaises(ValueError):
                self.check()
        self.a[0]['path'] = 'a'
        (self.h / 'SEALED.md').touch()
        with self.assertRaises(ValueError):
            self.check()
