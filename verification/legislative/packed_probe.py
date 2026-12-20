"""Direct-load witnesses for the plain reader; run explicitly with the team pin.

Use independent layout controls, not the adapter's packer. A reader must not
return a partial bundle for an interrupted pack or a missing sidecar. This is
an integration regression test, not a verifier fork or a branch verdict.
"""
import gzip
import hashlib
import io
import json
from pathlib import Path
import tarfile
from tempfile import TemporaryDirectory
import unittest

from glcv.bundle import Bundle


class PlainReaderProbe(unittest.TestCase):
    def setUp(self):
        self.tmp = TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.table = self.root / 'tables' / 'node.jsonl'
        self.archive = self.root / 'blobs' / 'blobs.tar.gz'
        self.marker = self.root / 'PACKED.json'
        self.table.parent.mkdir()
        self.archive.parent.mkdir()
        (self.root / 'manifest.json').write_bytes(b'{}')
        self.raw = b'held'
        self.blob = self.archive.parent / hashlib.sha256(self.raw).hexdigest()
        self.blob.write_bytes(self.raw)
        self.row = {'label_raw': 'X\u2028Y\u2029Z\u0085.'}
        self.table.write_bytes((json.dumps(self.row, ensure_ascii=False) + '\n').encode())

    def expect_refusal(self):
        with self.assertRaisesRegex(ValueError, '(?i)pack'):
            Bundle.load(str(self.root))

    def compressed_table(self, mixed=False):
        Path(str(self.table) + '.gz').write_bytes(gzip.compress(self.table.read_bytes()))
        if not mixed:
            self.table.unlink()

    def test_plain(self):
        b = Bundle.load(str(self.root))
        self.assertEqual(b.tables, {'node': [self.row]})
        self.assertEqual(b.blobs, {self.blob.name: self.raw})

    def test_marker_only(self):
        self.marker.write_bytes(b'{"format":"repo_prov.pack/1"}')
        self.expect_refusal()

    def test_bad_marker(self):
        self.marker.write_bytes(b'{')
        self.compressed_table()
        self.expect_refusal()

    def test_no_marker_table_only(self):
        self.compressed_table()
        self.expect_refusal()

    def test_no_marker_mixed(self):
        self.compressed_table(mixed=True)
        self.expect_refusal()

    def test_no_marker_blob_only(self):
        with tarfile.open(self.archive, 'w:gz') as tar:
            entry = tarfile.TarInfo(self.blob.name)
            entry.size = len(self.raw)
            tar.addfile(entry, io.BytesIO(self.raw))
        self.blob.unlink()
        self.expect_refusal()


if __name__ == '__main__':
    unittest.main()
