"""Marked paragraphs vs wrapped citations, contents vs following operative headings."""
import pytest

from .test_adapter import all_pass, bundle, rec
from .test_series import paths


@pytest.mark.parametrize('citation', ['art. 28 Karty Nauczyciela,', 'art. 18 \x19\x19\x18',
                                      'art. 44-46   \x03\x15tej\x12'])
def test_wrapped_reference_does_not_replace_marked_paragraphs(citation):
    text = ('## § 1.\nTekst w art. 20,\n    ' + citation + '\n## § 2.\nTekst w art. 20,\n    '
            + citation + '\n## § 3.\nTekst.')
    assert paths(text, 'pl') == ['par:1', 'par:2', 'par:3']


@pytest.mark.parametrize('art', ['Art.', 'art.'])
def test_articles_still_operative_above_marked_subparagraphs(art):
    text = (f'{art} 1. Cel.\n## § 1.\nTekst.\n## § 2.\nTekst.\n{art} 2. Ustala się.\n## § 1.\nTekst.')
    assert paths(text, 'pl') == ['art:1', 'art:2']


ENTRY = '第1章　総則\n第1節　通則(第1条―第6条)\n第2節　期間(第7条)\n附則'


def _parts(mark, original=ENTRY, restart='第1章　総則'):
    raw = ('# 例示条例\n\n条例第13号\n' + mark + '\n' + original + '\n' + restart + '\n第1節　通則\n(目的)\n'
           '## 第1条\n　この条例は、目的を定める。\n(定義)\n## 第2条\n　この条例においては、次のとおりとする。').encode()
    b, _ = bundle([(rec('ja', unit='l:jp-example', line_shim='ja'), raw)])
    all_pass(b)
    return [(n['kind'], b''.join(raw[a:e] for _, a, e, _ in n['segments']).decode())
            for n in b.rows('node') if n['kind'] in ('heading', 'note', 'preamble')]


@pytest.mark.parametrize('mark', ['目次', '目　次'])
def test_contents_before_already_detached_restart(mark):
    p = _parts(mark)
    assert ('preamble', '条例第13号') in p
    assert ('note', mark + '\n' + ENTRY) in p
    assert p.count(('heading', '第1章　総則')) == 1
    assert p.count(('heading', '第1節　通則')) == 1


def test_ambiguous_run_not_read_as_contents():
    from compiler.frontends.landact.display import contents
    for ls, first in [(ENTRY, '第3章　雑則'), (ENTRY.replace('附則', 'ここに公布する。\n附則'), '第1章　総則'),
                      ('第1章　総則\n第1節　通則\n附則', '第1章　総則'), (ENTRY, '')]:
        pre = ('目次\n' + ls).encode()
        assert not contents(pre + b'\n' + first.encode(), 0, len(pre))
