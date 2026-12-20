"""A byte match alone does not prove a fallback title or validate a menu."""
import pytest

from .test_b17_spans import _doc, _imp


def imported(text, title=None, parser='p_generic', kind='section', refs=None):
    raw = text.encode()
    doc = _doc(title, raw, ' '.join(text.split()))
    doc['source']['parser'] = parser
    doc['nodes'][0].update(kind=kind, refs=refs or [])
    out = _imp(doc, raw)  # also asserts byte-for-byte reverse export
    assert out['tree']['counters']['eligible']
    return out['nodes']


@pytest.mark.parametrize('text,title', [
    ('1. The goods go\nto the department\nbefore removal.', 'to the department'),
    ('1. Rate table\nin column C.\n100', 'in column C.'),
    ('1. Commencement\n(1) The Act shall commence.', '(1) The Act shall commence.'),
    ('Section 1\nScope\nText.', 'Scope'),  # genuine-looking, still unproved
])
def test_generic_second_line_is_not_a_title_slot(text, title):
    rows = imported(text, title)
    assert len(rows) == 2
    tax = rows[1]['ext']['tax']
    assert tax['title'] == title and tax['title_gap'] == 'title_unproved'
    assert tax['title_basis'] == 'fallback_line'
    a, b = tax['title_match']
    assert text.encode()[a:b].decode() == title


def test_note_prefix_has_no_structure():
    rows = imported('Item one.\nItem two.', 'Item one.', kind='note')
    assert len(rows) == 2 and rows[1]['ext']['tax']['title_gap'] == 'title_unproved'


@pytest.mark.parametrize('text,title', [('第一条\u3000适用以下条件。', '适用以下条件。'),
                                        ('第一条第二項の改正', '第二項の改正')])
def test_single_line_residue_is_not_a_title_slot(text, title):
    rows = imported(text, title, 'p_single')
    assert len(rows) == 2
    tax = rows[1]['ext']['tax']
    assert tax['title'] == title and tax['title_gap'] == 'title_unproved'
    assert tax['title_basis'] == 'fallback_line'
    a, b = tax['title_match']
    assert text.encode()[a:b].decode() == title


def test_delimited_title_and_structured_provider_unchanged():
    assert imported('제1조 (목적)\n내용.', '목적', 'p_single')[-1]['kind'] == 'heading'
    assert imported('1.\nScope\nText.', 'Scope', 'p_statute')[-1]['kind'] == 'heading'


@pytest.mark.parametrize('tail', ['Open Data Help Click to return on the top page Alert Okay',
                                  'Next §2. Bonds. Bill Status database . Scroll Up',
                                  'Previous §1. Scope.'])
def test_navigation_retained_but_flagged(tail):
    row = imported('Section 1. Text.\n' + tail)[1]
    assert row['quality'] == 'parse_partial'
    assert row['ext']['tax']['native_review'] == ['navigation']


def test_navigation_with_unknown_reference():
    body = 'Section 1. Next §2. Scope. Articles 0.12345678901 Scroll Up'
    ref = dict(raw='Articles 0.12345678901', to=None, resolved=False, external=False,
               guess='ZZ/A/0.12345678901', at=body.index('Articles'))
    row = imported(body, refs=[ref])[1]
    tax = row['ext']['tax']
    assert tax['native_review'] == ['navigation', 'navigation_reference']
    assert tax['review_refs'] == [0] and tax['refs'] == [ref]


@pytest.mark.parametrize('text', ['The next §2 applies.', 'Open data help is required.',
                                 'The display must show Scroll Up.', 'Previous payments are due.'])
def test_navigation_controls(text):
    row = imported('Section 1.\n' + text)[1]
    assert row['quality'] == 'ok' and 'native_review' not in row['ext']['tax']


def test_fallback_title_not_relocated_to_first_prose_repeat():
    text = '1. Scope, then another line.\nScope\nFurther text.'
    tax = imported(text, 'Scope')[1]['ext']['tax']
    assert tax['title_match'] == [text.rindex('Scope'), text.rindex('Scope') + 5]
    missing = imported('1. Scope.\nNothing.\nScope', 'Scope')[1]['ext']['tax']
    assert 'title_match' not in missing and missing['title_gap'] == 'title_unproved'


def test_unspaced_reference_in_column_not_heading():
    title = '第二項の規定に該当する場合'
    text = '第四百八十四条' + title + '\nColumn\n2\nSentence\n1\n同項に規定する'
    rows = imported(text, title, 'p_single')
    assert len(rows) == 2
    a, b = rows[1]['ext']['tax']['title_match']
    assert text.encode()[a:b].decode() == title
