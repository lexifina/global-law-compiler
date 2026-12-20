"""Integration: only own text before keying, never a parent envelope."""
import pytest

from .test_repoact import rec, bundle, all_pass


def _nodes(text, unit='s:be-vlg', **kw):
    b, [(_, stats)] = bundle([(rec('sample', unit=unit, **kw), text.encode())])
    all_pass(b)
    a = text.encode()
    return [(n, a[n['segments'][0][1]:n['segments'][0][2]].decode())
            for n in b.rows('node') if n['kind'] not in ('instrument', 'division')], stats


@pytest.mark.parametrize('tail,kind', [
    ('Annexe à la convention collective 1\nZones', 'annex'),
    ('Bijlage A\nTARIEVEN', 'annex'),
])
def test_country_from_unit_and_byte_offsets(tail, kind):
    body = 'Décision déjà adoptée.\n\n'
    rows, stats = _nodes(body + tail, lang='nl')
    host, cut = rows
    assert host[0]['kind'] == 'provision' and host[1].rstrip() == body.rstrip()
    assert cut[0]['kind'] == kind and cut[1] == tail
    assert cut[0]['label_source'] == 'counted' and cut[0]['ext']['path']
    assert stats['provisions'] == 1 and not stats['whole_text']
    if kind == 'annex':
        assert stats['annexes'] == 1


def test_cut_follows_numbered_body_only():
    tail = 'GIVEN under the Official Seal of the Minister.'
    rows, stats = _nodes('Article 1. Uitvoering.\n' + tail + '\nArticle 2. Slot.\n' + tail,
                         unit='n:ie', lang='en')
    assert [n['kind'] for n, _ in rows] == ['provision', 'provision', 'signature']
    assert rows[0][1].endswith(tail) and rows[-1][1] == tail
    assert stats['provisions'] == 2


@pytest.mark.parametrize('text', [
    'Citée «\nTexte.\nDonné à Bruxelles, le 20 juin 2000.\n»',
    'Entrée en vigueur.\nGegeven toestemming is geldig.',
    'Formulaire\nTexte.\nDonné à Bruxelles, le 20 juin 2000.',
    'Entrée en vigueur.\nBijlage A van toepassing.',
    'Annexe II\nExemple.\nDonné à Bruxelles, le 20 juin 2000.',
])
def test_not_own_provision(text):
    rows, _ = _nodes(text)
    assert all(n['kind'] != 'signature' for n, _ in rows)


def test_publication_after_existing_signature():
    tail = 'Annexe à la convention collective de travail'
    text = 'Ordre publié.\nDonné à Bruxelles, le 20 juin 2000.\nPar le Roi, le Ministre. '
    rows, _ = _nodes(text + tail, lang='fr')
    assert [n['kind'] for n, _ in rows] == ['provision', 'furniture', 'annex']
    assert rows[-1][1] == tail


def test_czech_local_annexes_keep_intervening_folios():
    a = 'Příloha číslo 1 nařízení Jihočeského kraje 11/2011\nSeznam míst'
    b = 'Příloha číslo 2 nařízení Jihočeského kraje 11/2011\nZákres bodů'
    body = 'Článek 1\nÚčinnost.\nPodpis v.r. hejtman\n\n3\n\n' + a + '\n4\n\n' + b
    rows, stats = _nodes(body, 'l:cz', lang='cs')
    assert [(n['kind'], t.strip()) for n, t in rows[-4:]] == [
        ('furniture', '3'), ('annex', a), ('furniture', '4'), ('annex', b)]
    assert stats['annexes'] == 2


@pytest.mark.parametrize('mark,kind,folio', [
    ('Annex I', 'annex', 'Ver.2018-1 Page 13 of 15'),
    ('Section 2. Effect.', 'provision', 'Vcr. 01-01-12 Page 1 of 13'),
])
def test_page_break_does_not_disable_other_hosts(mark, kind, folio):
    text = 'Section 1. Text\nPage 1 of 2\ncontinuation.\n' + mark + '\nCafé.\n' + folio
    if kind == 'annex':
        text += '\n\nCITY OF CHICAGO\n' + folio + '\nMore.'
    rows, stats = _nodes(text, 'l:us-il-local', lang='en')
    first, page, host, *other = rows
    assert len(first[0]['segments']) == 2 and page[1] == 'Page 1 of 2'
    assert host[0]['kind'] == kind and host[1].strip().endswith('Café.')
    assert [n['kind'] for n, t in other] == ['furniture'] * text.count(folio)
    assert all(t.strip() == folio for n, t in other)
    if kind == 'annex':
        assert stats['annexes'] == 1 and len(host[0]['segments']) == 3
        assert [text.encode()[a:b].strip() for _, a, b, _ in host[0]['segments'][1:]] == [
            b'CITY OF CHICAGO', b'More.']
