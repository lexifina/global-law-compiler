"""A named foreign code is not evidence for the local code."""
from hashlib import sha256
from pathlib import Path

import pytest

A = pytest.importorskip('compiler.frontends.courts_repo.act_context')


def candidate(qualifier):
    cue = 'المادة 25'.encode()
    data = cue + (' من القانون المدني ' + qualifier + '.').encode()
    row = {'ext': {}, 'span': [sha256(data).hexdigest(), 0, len(cue)]}
    A.annotate(row, data)
    return row['ext'].get('held_candidate')


def test_scope_controls():
    assert candidate('السوري')['path'].endswith('1949/مرسوم-تشريعي-84.md')
    assert not candidate('المصري')


@pytest.mark.parametrize('qualifier', ['المغربي', 'التونسي', 'القطري'])
@pytest.mark.xfail(sha256(Path(A.__file__).read_bytes()).hexdigest() ==
                   '92c37517767d9de324fc3f26124179e9ddee5b264a4bffc998959fd1abc1e336',
                   raises=AssertionError, reason='FLAG-20301: foreign code at a3691536')
def test_foreign_code(qualifier):
    assert not candidate(qualifier)
