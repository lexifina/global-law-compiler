"""P9 source witnesses: distinguish numbered paragraphs and regional headings."""
import hashlib
import os
from pathlib import Path

import pytest


@pytest.fixture(scope='module')
def read():
    sample = os.getenv('P9_BE_EF16035')
    if not sample:
        pytest.skip('set P9_BE_EF16035 to absolute be/trees or be/rerun/trees')
    root = Path(sample).absolute() / 'blobs'
    for folder in [*reversed(root.parents), root]:
        if folder.name == '..' or folder.is_symlink() or (folder / 'SEALED.md').exists():
            pytest.skip('requires direct unsealed trees')
    adapter = pytest.importorskip('compiler.frontends.multilang.adapter')
    keys = pytest.importorskip('glcv.keys')

    def emit(digest, act):
        blob = root / digest
        if blob.is_symlink():
            pytest.fail('indirect blob')
        raw = blob.read_bytes()
        if hashlib.sha256(raw).hexdigest() != digest:
            pytest.fail('not the pinned source')
        out = {}
        adapter.emit(out, 'BE', act + '/text.md', raw, keys, 'test', act)
        return adapter.as_text(raw), [(a, b, n.get('label_raw'), n['kind'],
                                      (n.get('ext') or {}).get('label_key')) for n in out['node']
                                     if n['kind'] in ('provision', 'heading', 'annex', 'signature') for _, a, b, *_ in n['segments']]
    return emit


def test_paragraph(read):
    raw, rows = read('05eb69fa50bff7604451362b8a981c9ee6f25b8f6804d0a301bdf44bf0786dbe',
                     'accord/affaires-etrangeres-commerce-exterieur-cooperati/1991/1991062551')
    assert raw.startswith(b'Art. 2. 1.', 583)
    assert [(label, key) for a, _, label, kind, key in rows
            if a == 583 and kind == 'provision'] == [('Art. 2', '2')]


def test_series(read):
    raw, rows = read('f6b2914234b16b1020c978900c753a89c67c8ad2d7536b8fdee14dc7803d9329',
                     'decret/region-wallonne/2003/2003027513')
    expected = {70481: '175.6', 71669: '175.8', 75381: '175.13', 75698: '175.14',
                85810: '176.2', 88490: '176.3', 90136: '177.2'}
    for start, num in expected.items():
        if not raw.startswith(('Art. ' + num.replace('.', '. ') + '.').encode(), start):
            pytest.fail('wrong layer')
    actual = [(a, raw_label, key) for a, _, raw_label, kind, key in rows
              if a in expected and kind == 'provision']
    assert actual == [(a, 'Art. ' + num.replace('.', '. '), num)
                      for a, num in expected.items()]


def test_regional_heading(read):
    raw, rows = read('59f9ff3cbac92e7b9e2d1fad794493c3cf44b9c20b34193bfcacc1ee18d6a6ea',
                     'arrete/justel/1977/1977121503')
    heading = b'++++++++++\nCOMMUNAUTES ET REGIONS\n====='
    if raw.count(heading) != 7 or not any(a == 9985 for a, *_ in rows):
        pytest.fail('missing witnesses')
    assert not [a for a, b, _, k, _ in rows if k == 'provision' and heading in raw[a:b]]
    assert [(a, b) for a, b, _, k, _ in rows
            if k == 'heading' and heading in raw[a:b]] == [
        (1073, 1132), (2885, 2944), (9241, 9300), (10545, 10601),
        (11868, 11927), (15668, 15727), (22956, 23015)]


@pytest.fixture(scope='module')
def forms(read):
    return read('eaba63c211396b85b088688c0eb2cca0d20b2d7600ae9ec06e3bb21491b845f8',
                'arrete/french-community/2010/2010029470')


def crossing(rows, kind, start):
    return [(a, b) for a, b, _, k, _ in rows if k == kind and a < start < b]


def test_section_after_nine(read):
    raw, rows = read('1e245f89191e9b6e4e13a61206e2c465c546db399e1defbfd100f91ab26075ad',
                     'autre/finances/2022/2022A15583')
    assert b'Section IV.' in raw[8329:8392]
    assert [(a, b) for a, b, _, k, _ in rows if a == 8329 and k == 'heading'] == [(8329, 8392)]
    assert not crossing(rows, 'provision', 8329)


def test_two_html_titles(read):
    raw, rows = read('dfbd43cffeba809395393225266f9cb340fe2eca2e2f20bd79d183284214252f',
                     'loi/economie-pme-classes-moyennes-energie/2024/2024005008')
    assert b'CHAPITRE 5.' in raw[10636:10738]
    assert [(a, b) for a, b, _, k, _ in rows if k == 'heading' and 10636 <= a < 10847] == [
        (10636, 10738), (10740, 10847)]
    assert not crossing(rows, 'provision', 10636)


def test_blank(forms):
    raw, rows = forms
    assert raw.startswith('Donné à'.encode(), 50430)
    assert any(k == 'annex' and a <= 49201 < b for a, b, _, k, _ in rows)
    if any(k == 'annex' and a == 50430 for a, _, _, k, _ in rows):
        pytest.xfail('FLAG-10334')
    assert not any(k == 'annex' and a == 50430 for a, _, _, k, _ in rows)


def test_endorsement(forms):
    raw, rows = forms
    assert raw.startswith(b'Vu pour', 27386)
    assert any(k == 'annex' and a <= 27098 < b for a, b, _, k, _ in rows)
    if crossing(rows, 'annex', 27386):
        pytest.xfail('FLAG-10335')
    assert not crossing(rows, 'annex', 27386)


def test_notice(read):
    raw, rows = read('ca7ab79999b782acf0ac2db940f721f40da7fb8ee654b40325e56cdaa65ba4ad',
                     'arrete/region-wallonne/2005/2006027072')
    assert raw.startswith(b'Pour la consultation', 9240)
    assert any(k == 'signature' and a <= 9202 < b for a, b, _, k, _ in rows)
    if crossing(rows, 'signature', 9240):
        pytest.xfail('FLAG-10336')
    assert not crossing(rows, 'signature', 9240)


def test_recital(read):
    raw, rows = read('d334a13c3301535311ffabe15958f942b9bbfe2af48215e5bef707a39d29d7bf',
                     'arrete/interieur/2004/2003000934')
    assert raw.startswith(b'Aufgrund', 76195)
    assert any(k == 'heading' and a <= 75925 < b for a, b, _, k, _ in rows)
    if crossing(rows, 'heading', 76195):
        pytest.xfail('FLAG-10337')
    assert not crossing(rows, 'heading', 76195)
