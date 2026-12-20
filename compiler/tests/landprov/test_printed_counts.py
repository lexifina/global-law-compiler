"""The print, not the index, states a count. A statement limited to a subdocument is not a total."""
from _lp_util import build, kind, text
from test_tr_repeated_printing import TWICE


def _source(unit, docs):
    from compiler.frontends.landprov.run import stated_by_source
    return stated_by_source(unit, [d.encode() for d in docs])


def test_outer_sole():
    assert _source('2:eu', ['# Sole article']) == 1
    assert _source('2:eu', ['# Article 1', '# Sole article']) is None
    assert _source('2:eu', ['# Article 1']) is None
    assert _source('2:cr-gaceta', ['Artículo único.—Refórmase el inciso c)']) == 1
    assert _source('l:cr', ['Único.-']) == 1


def test_tabla():
    intro = 'TABLA DE CONTENIDO\nArtículo 1. Objetivo. ......................\nArtículo 2. ............\n'
    assert _source('l:cr', [intro + 'Artículo 1. Objetivo.']) == 2
    assert _source('l:cr', [intro]) is None


def test_printed_budget_total():
    assert _source('l:tr', [TWICE]) == 3
    assert _source('l:tr', ['2025 Mali Yılı Bütçe Denge Kararnamesi 3 (üç) madde üzerinden']) is None


def test_decree_and_report_headings():
    raw = TWICE.replace('MECLİS KARARI\n\n', 'MECLİS KARARI\n')
    out = build({'text.txt': raw.encode()}, 3, single='text.txt', unit='l:tr')
    heads = [text(out, n) for n in kind(out, 'heading')]
    assert heads[0] == 'MECLİS KARARI'
    assert 'Plan ve Bütçe Komisyonu Raporu' in heads
    assert heads.count('2025 YILI BÜTÇE KARARNAMESİ') == 2
    assert 'SONUÇ:' in heads


def test_printed_chapter_and_outer_quotes():
    assert _source('l:cr', ['TABLA DE CONTENIDO\nArtículo 1. Objetivo. .....\n'
                            'Artículo 2 Zonificación ......\nArtículo 1. Objetivo.']) == 2
    assert _source('l:cr', ['Único.- Se reformen los artículos\n"Artículo 14.-\nArtículo 137.-']) == 1
    assert _source('l:cr', ['Único.-\nArtículo 1.-']) is None


def test_tables_and_report_beside_headings_retain_every_word():
    raw = TWICE.encode()
    out = build({'text.txt': raw}, 3, single='text.txt', unit='l:tr')
    spans = sorted((a, b) for _, a, b in out['_member_map'][0]['leaf_spans'])
    end = 0
    for a, b in spans + [(len(raw), len(raw))]:
        assert end <= a
        assert not raw[end:a].strip(), (end, a)
        end = b
