"""Line end sentinels are offsets, not physical header lines."""
import hashlib

import pytest

from compiler.frontends.repoact.census import physical
from .test_repoact import rec, bundle, all_pass
from compiler.frontends.repoact.passes import _gr_pages


def test_running_head_at_end_sentinel():
    lines = ['Άρθρο 1', 'Κείμενο.', 'ΕΦΗΜΕΡΙΣ ΤΗΣ ΚΥΒΕΡΝΗΣΕΩΣ (ΤΕΥΧΟΣ ΠΡΩΤΟ)', '1223']
    c = dict(a=0, b=len(lines)+1, path=['art:1'], context=[], label_raw='Άρθρο 1')
    rows = _gr_pages(lines, [c])
    assert [(x['path'][0], x['a'], x['b']) for x in rows] == [('art:1', 0, 2), ('furn:page', 2, 4)]


@pytest.mark.parametrize('sep', ['\x1c', '\x1d', '\x1e'])
@pytest.mark.parametrize('unit,text', [
    ('n:gr', 'Άρθρο 1\nΚείμενο.\nΕΦΗΜΕΡΙΔΑ ΤΗΣ ΚΥΒΕΡΝΗΣΕΩΣ\n1234\nΤεύχος Α’ 1/01.01.2018\n{}Συνέχεια.'),
    ('s:pk-ba', '## Section 1\nText.\n{}\n## Section 2\nMore.'),
])
def test_record_controls_are_not_whitespace(sep, unit, text):
    data = text.format(sep).encode()
    b, _ = bundle([(rec('law', unit=unit), data)])
    all_pass(b)
    assert not physical(list(b.rows('node')), hashlib.sha256(data).hexdigest(), data)
