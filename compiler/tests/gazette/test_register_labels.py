"""Register-specific printed section identifiers and numbered directions."""
import pytest
from compiler.tests.gazette.test_absorption import LEAD, PART, AUTH, FILED, rows
from compiler.tests.gazette.test_printed_addresses import labels
from compiler.frontends.gazette.adapter import layout


def publication(cue=''):
    return (LEAD + PART + AUTH + '**§ 21.124(a)-1T**\n\n**Scope.**\n\n(a) Contents.\n\n' + cue +
            '**§ 21.124(b)(2)-3**\n\n**Application.**\n\n(a) More.\n\n' + FILED + '\n')


def test_parentheses_belong_to_section_identifier():
    text = publication()
    assert ('provision', '§ 21.124(a)-1T') in labels(text)
    assert ('provision', '§ 21.124(b)(2)-3') in labels(text)
    assert [c['path'][-1] for c in layout(text)[3] if c['path'][-1].startswith('par:')] == [
        'par:21.124(a)-1T', 'par:21.124(b)(2)-3']


@pytest.mark.parametrize('prefix', ['Par. ', ''])
def test_section_number_agrees_in_numbered_direction(prefix):
    cue = prefix + '2. Section 21.124(b)(2)-3 is revised to read as follows:'
    text = publication(cue + '\n\n')
    assert ('provision', cue) in rows(text)
    assert ('provision', prefix + '2.') in labels(text)
    assert any(k == 'quote' and t.startswith('**§ 21.124(b)(2)-3**') for k, t in rows(text))


def test_different_number_or_internal_paragraph_is_not_a_match():
    text = publication('Par. 2. Section 21.124(b)(2)-32 is revised to read as follows:\n\n')
    assert not any(k == 'quote' for k, _ in rows(text))
    text = publication().replace('**§ 21.124(a)-1T**', '**§ 21.124**\n\n(a) Paragraph.')
    assert ('provision', '§ 21.124') in labels(text)
