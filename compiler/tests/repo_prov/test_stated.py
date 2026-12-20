"""Source counts must be independent of both the index and the generated tree."""
from hashlib import sha256

import pytest

from compiler.frontends.repo_prov import run, summary


def act(*files):
    members, blobs = [], {}
    for i, (name, body) in enumerate(files, 1):
        raw = body.encode()
        digest = sha256(raw).hexdigest()
        members.append(dict(position=i, file=name, source_sha256=digest))
        blobs[digest] = raw
    return dict(_member_map=members, _blobs=blobs)


def test_index_stat_is_not_a_source_statement():
    s = run._stats('n:bo', 'a', 3)
    assert s['stated'] is None and s['stated_basis'] != 'source' and s['stated_legacy'] == 3
    assert run.index_row('n:bo', 'a', 'w', 3, None)['provisions'] == 3


def test_summary_never_grades_legacy_build_counts():
    c = summary.blank()
    summary.add(c, dict(stated=3, provisions=1, route='emit'))
    summary.add(c, dict(stated=None, stated_legacy=3, provisions=1, route='emit'))
    summary.add(c, dict(stated=1, stated_legacy=3, stated_basis='source', provisions=2, route='emit'))
    assert (c['stated_trees'], c['provisions_match_stated']) == (1, 0)
    assert (c['stated_legacy_trees'], c['stated_legacy']) == (3, 9)


@pytest.mark.parametrize('unit,file,heading,opening', [
    ('n:bo', 'art-unico.md', 'Artículo único', 'Artículo Único.- Se aprueba el acuerdo.'),
    ('n:it', 'art-001.md', 'Articolo unico', 'Il presente decreto dispone.'),
    ('n:tn', 'art-001.md', 'Article Unique', 'Le décret est approuvé.'),
])
def test_printed_sole_at_byte_offset(unit, file, heading, opening):
    data = act(('preambule.md', 'Vu le code.'), (file, ' \r\n # ' + heading + '\r\n' + opening))
    s = run._stats(unit, 'a', 3)
    run._stated(s, data)
    assert (s['stated'], s['stated_basis'], s['stated_legacy']) == (1, 'source', 3)
    e = s['stated_evidence']
    assert e['position'] == 2 and e['offset'] == 6
    assert data['_blobs'][e['source_sha256']][e['offset']:].decode().startswith(heading)


@pytest.mark.parametrize('article,other', [
    ('«Article unique. Texte.»', ()), ('> Article unique.', ()), ('Article uniquement.', ()),
    ('Article unique. Texte.\nArticle 2. Suite.', ()), ('Article unique. Texte.', (('art-002.md', 'Suite.'),)),
    ('Article unique. Texte.\nANNEXE 1\nTexte.', ()), ('Article unique. Texte.\nArticle unique. Encore.', ()),
    ('Texte cité :\nArticle unique. Texte.', ()), ('Article unique. Texte.', (('annexe.md', 'Table.'),)),
])
def test_not_an_unambiguous_outer_count(article, other):
    s = run._stats('n:tn', 'a', 3)
    run._stated(s, act(('art-001.md', article), *other))
    assert s['stated'] is None and s['stated_basis'] != 'source'
