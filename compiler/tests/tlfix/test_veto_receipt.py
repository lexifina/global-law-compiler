"""Validate the deployment receipt without executing either shell file."""
import hashlib
import os
from pathlib import Path
import re
import subprocess
import tempfile
import unittest


HERE = Path(__file__).resolve().parent


@unittest.skipUnless(os.getenv('GLC_VETO_ORIGINALS'), 'reviewed original files required')
class Receipt(unittest.TestCase):
    def test_documented_hashes(self):
        originals = Path(os.environ['GLC_VETO_ORIGINALS'])
        names = ['merge.sh', 'merge_test.sh']
        rows = re.findall(r'^    ([a-f0-9]{64})  (merge(?:_test)?\.sh)$',
                          (HERE / 'README.md').read_text(), re.MULTILINE)
        self.assertEqual([name for _, name in rows], names * 2)
        with tempfile.TemporaryDirectory() as tmp:
            for digest, name in rows[:2]:
                data = (originals / name).read_bytes()
                self.assertEqual(hashlib.sha256(data).hexdigest(), digest, name)
                (Path(tmp) / name).write_bytes(data)
            result = subprocess.run(
                ['patch', '--batch', '--fuzz=0', '-p1'], cwd=tmp,
                input=(HERE / 'FLAG-40129.patch').read_bytes(),
                capture_output=True, timeout=5, check=True,
            )
            self.assertNotIn(b'offset', result.stdout)
            for digest, name in rows[2:]:
                data = (Path(tmp) / name).read_bytes()
                self.assertEqual(hashlib.sha256(data).hexdigest(), digest, name)
