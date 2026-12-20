"""Evidence labels must resolve to the exact embedded package trees, not older releases."""
import subprocess
from pathlib import Path

import pytest
from compiler.frontends.scripts import b1


def test_embedded_pins():
    if not (Path(b1.ROOT) / '.git').exists():
        pytest.skip('requires repository object database')
    for pin, directory in ((b1.HARNESS, 'compiler/tests/glcv'),
                           (b1.BUILDER_HARNESS, 'compiler/tests/glcv'),
                           (b1.idkeys.IDS_PIN, 'compiler/ids')):
        if subprocess.run(['git', '-C', b1.ROOT, 'cat-file', '-e', f'{pin}^{{commit}}'],
                          capture_output=True).returncode:
            pytest.skip(f'pinned commit {pin[:9]} not in this clone (history-free copy)')
        ids = subprocess.check_output(['git', '-C', b1.ROOT, 'rev-parse',
                                       f'{pin}:{directory}', f'HEAD:{directory}']).splitlines()
        assert ids[0] == ids[1]
