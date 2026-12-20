"""Formex open markers must not disappear on ID reuse."""
from compiler.frontends.fmx.marks import pis, pairs


def test_repeated_open():
    start = b'<?CLG.MDFO ID="a"?>'
    end = b'<?CLG.MDFC IDREF="a"?>'
    for data in [start + end, start + end + start + end, start * 2 + end]:
        marks = pis(b'<A>' + data + b'</A>')
        spans, unmatched = pairs(marks)
        assert len(marks) == 2 * len(spans) + unmatched
