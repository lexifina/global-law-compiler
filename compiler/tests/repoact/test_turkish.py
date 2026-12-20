"""Gazette instrument titles are distinct from article captions and labels."""
import pytest
from .test_shared_boundaries import _nodes


def arts(s):
    return [(r.get('label_raw'), t) for r, t in _nodes(s, '2:tr-gazette', lang='tr')[0]
            if r['kind'] == 'provision']


@pytest.mark.parametrize('title', [
    'TEST YÖNETMELİĞİNDE DEĞİŞİKLİK\nYAPILMASINA DAİR YÖNETMELİK',
    'BİR HİZMET HAKKINDA YÖNETMELİKTE\nDEĞİŞİKLİK YAPILMASINA DAİR YÖNETMELİK',
    'TEST TEBLİĞİNDE DEĞİŞİKLİK YAPILMASINA DAİR TEBLİĞ',
])
def test_gazette_instrument(title):
    doc = 'Resmî Gazete\nSayı : 00000\nBakanlığından:\n' + title + '\nMADDE 1 – Metin.\nMADDE 2 – Son.'
    assert arts(doc)[0][1] == 'MADDE 1 – Metin.'


@pytest.mark.parametrize('title', ['Yönetmeliği', 'KURULUŞ YÖNETMELİĞİ'])
def test_wrapped_name_then_article_caption(title):
    doc = 'Üniversitesinden:\nBir Eğitim Merkezi\n(TEST)\n' + title + '\nKuruluş\nMadde\n1 – Metin.\nMadde 2 – Son.'
    assert arts(doc)[0][1] == 'Kuruluş\nMadde\n1 – Metin.'


@pytest.mark.parametrize('title', ['Amaç', 'Amaç ve kapsam', 'Kuruluş ve\ngörevler'])
def test_keep_article_caption(title):
    doc = 'Bir müdürlükten:\n' + title + '\nMADDE 1 – Metin.\nMADDE 2 – Son.'
    assert arts(doc)[0][1] == title + '\nMADDE 1 – Metin.'


@pytest.mark.parametrize('label', ['GEÇİCİ\nMADDE 1', 'GEÇİCİ MADDE 1', 'GEÇİCİ MADDE\n1',
                                   'Geçici\nMadde 1', 'Geçici Madde 1', 'GEÇİCİ  MADDE   1'])
def test_provisional_label_preserves_prefix_and_line_breaks(label):
    doc = 'MADDE 1 – A.\nİntibak\n' + label + ' – B.\nMADDE 2 – C.'
    assert arts(doc)[1] == (label, 'İntibak\n' + label + ' – B.')
