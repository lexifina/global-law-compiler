"""FLAG-10348: preserve identifiers in direct Formex TITLE, not their captions."""
import pytest

labels = pytest.importorskip('compiler.frontends.fmx.labels')


@pytest.mark.parametrize('title,code', [
    ('Test Nos 1 and\u00a02: Free shutting down of the lid', '2'),
    ('Group 4, T9 (soil):', 'T9'),
    ('Group 4, T5 and T6 (surface water)', 'T6'),
    ('EASA Form 15a, 15c and 15d — Airworthiness Review Certificate', '15d'),
    ('Categories O1/O2', 'O2'),
    ('Categories O3/O4', 'O4'),
    *((f'UNION GENERAL EXPORT AUTHORISATION No EU00{i}\n(referred to in point (d)',
       f'EU00{i}') for i in range(1, 9)),
])
@pytest.mark.xfail(reason='FLAG-10348: absent or shortened division address', strict=False)
def test_direct_designation(title, code):
    raw = labels.heading_label(title)
    assert raw and code in raw and raw.endswith(code)
    assert code.lower() in labels.unescape(labels.canon(raw))


@pytest.mark.parametrize('title', ['Test procedure', 'Categories of products',
                                   'Group of experts', 'EASA Form requirements'])
def test_caption_is_not_a_designation(title):
    assert not labels.heading_label(title)
