"""Numbered displays after provisions: distinguish titles, citations and running text."""
import pytest
from .test_ordinals import read


@pytest.mark.parametrize('cc,marker,items', [
    ('cw', 'Artikel', [('BIJLAGE A', '')]),
    ('aw', 'Artikel', [('BIJLAGE A', '        NIET-ESSENTIËLE DIENSTEN'),
                       ('BIJLAGE B', '        RICHTLIJNEN VOOR HYGIËNE')]),
    ('za', 'Regulation', [('ANNEXURE A', '\nANNEXURE A'), ('ANNEXURE B', '\nANNEXURE B')]),
    ('au', 'Section', [('Schedule 1', '—Price list\n[cl. 5]'), ('Schedule 2', '—Forms\n[cl. 6]')]),
    ('au', 'Section', [('Schedule 1', '\nSPECIFICATIONS FOR BARRIERS'),
                       ('Schedule 2', '\nSPECIFICATIONS FOR FENCES')]),
    ('ca', 'Section', [('SCHEDULE A', ' to By-law   80-92'), ('SCHEDULE B', ' TO BY-LAW 80-92')]),
    ('ca', 'Section', [('SCHEDULE A', ' TO OFFICIAL PLAN')]),
    ('ca', 'Section', [('APPENDIX A', '')]),
    ('ie', '', [('Schedule 1', '\n\nORDER 12B\n\nPROCEDURE')]),
])
def test_after_last(cc, marker, items):
    lead = {'au': '————\n', 'za': '## '}.get(cc, '')
    start = ('Arrangement of Rules\n\nS.I. No. 12 of 2010.\n\n## 1.\n\n1. These rules may be cited as the Rules.\n\n## 2.\n\n2. Text.\n\n## 3.\n\n3. Other.' if not marker else
             f'## {marker} 1\nText.\n\n## {marker} 2\nText.\n\n## {marker} 3\nText.')
    body = start + ''.join(f'\n\n{lead}{label}{rest}\n\nForm text.' for label, rest in items)
    # Exercise the layout, not just the sibling fallback in the emitter:
    # that fallback also inspects closing lines and prior quotation state.
    from compiler.frontends.landact.adapter import layout
    chunks = layout(body,cc)[3]
    assert [c['label_raw'] for c in chunks[-len(items):]] == [l for l,t in items]
    rows = read('2:' + cc + '-sample', body)
    assert not any(items[0][0] in s for k,l,s in rows if k == 'provision')
    assert [l for k,l,s in rows if k == 'annex'] == [l for l,t in items]
    assert all(l in s for k,l,s in rows if k == 'annex')


@pytest.mark.parametrize('cc,marker,cite', [
    ('cw','Artikel','BIJLAGE A waarnaar wordt verwezen'),
    ('aw','Artikel','“Voorstel\n\nBIJLAGE A\n\nDeel 2.”'),
    ('ca','Section','Schedule 1 shall not exceed a density of 6.'),
    ('au','Section','Schedule 1 of the Local Government Regulations 1996.'),
    ('au','Section','Schedule 1\nshall apply.'),
])
def test_keep_reference(cc,marker,cite):
    rows = read('2:' + cc + '-sample', f'## {marker} 1\nText.\n\n## {marker} 2\nText.\n\n## {marker} 3\nText.\n\n{cite}\n\nBody.')
    assert any(cite in s for k,l,s in rows if k == 'provision')


@pytest.mark.parametrize('cc,start,first,later,following', [
    ('mx', '###### Artículo', '## TÍTULO PRIMERO. Inicio\n\n### CAPÍTULO I. Sujetos',
     '## TÍTULO SEGUNDO. De las prácticas\n\n### CAPÍTULO I. Generalidades', 'o.'),
    ('in', '## Regulation', 'CHAPTER I – PRELIMINARY', 'CHAPTER II –GENERAL CONDITIONS', ''),
])
def test_superheading(cc,start,first,later,following):
    body = (f'Preamble.\n\n{first}\n\n{start} 1{following}\nText.\n\n{later}\n\n'
            f'{start} 2{following}\nText.\n\n{start} 3{following}\nOther.')
    rows = read('2:' + cc + '-sample', body)
    for title in (first, later):
        for head in title.split('\n\n'):
            assert any(k == 'heading' and s.strip() == head for k,l,s in rows)
            assert not any(k in ('preamble','provision') and head in s for k,l,s in rows)
    assert len([k for k,l,s in rows if k == 'provision']) == 3


def test_mismatched_echo_does_not_supply_an_annex_label():
    from compiler.frontends.landact.adapter import layout
    body = ''.join(f'## Regulation {n}\nText.\n\n' for n in [1, 2, 3])
    chunks = layout(body + '## ANNEXURE B\nANNEXURE A\n\nBody.', 'za')[3]
    assert not any(c['label_raw'] == 'ANNEXURE B' for c in chunks)


def test_reject_discontinuous_chapter_citations():
    rows = read('2:in-sample', 'Preamble.\n\nCHAPTER I – PRELIMINARY\n\n## Regulation 1\nText.\n\n'
                'CHAPTER IV – GENERAL CONDITIONS\n\n## Regulation 2\nText.\n\n## Regulation 3\nOther.')
    assert any(k == 'preamble' and 'CHAPTER I ' in s for k, _, s in rows)
