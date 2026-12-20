"""Editorial matter at the edges of single decisions and numbered acts."""
import pytest
from .test_shared_boundaries import _nodes


def pieces(s, tr=True):
    u, lang = ('2:tr-gazette', 'tr') if tr else ('n:fi', 'fi')
    return [(n['kind'], t.strip()) for n, t in _nodes(s, u, lang=lang)[0]]


MAST = '26 Haziran 2013 ÇARŞAMBA\nResmî\nGazete\nSayı : 28689'
CAB = 'BAKANLAR\nKURULU KARARI\nKarar Sayısı\n: 2013/4814'
DEC = 'Konunun incelenmesi üzerine Bakanlar Kurulunca\nkararlaştırılmıştır.'
SIG = 'X.\nY.\nCUMHURBAŞKANI\nY. Z. Başbakan\nZ. A. İçişleri Bakanı'


@pytest.mark.parametrize('item,kind', [
    ('Harita için tıklayınız.', 'note'),
    ('Kararın eki liste', 'note'),
    ('23/11/2006\nTARİHLİ VE 2006/11308 SAYILI\nKARARNAMENİN\nEKİ\nLİSTE\nSıra\nBağlının', 'annex'),
])
def test_tr_cabinet_item(item, kind):
    r = pieces('\n'.join((MAST, CAB, DEC, SIG, item)))
    assert r[-3:] == [('provision', DEC), ('furniture', SIG), (kind, item)]
    assert r[0] == ('furniture', MAST)
    assert r[1] == ('heading', CAB)


@pytest.mark.parametrize('head', [
    'DÜZELTME',
    'TEBLİĞ\nMaliye Bakanlığından:\nMİLLİ EMLAK\nGENEL TEBLİĞİ\n(SIRA NO:\n344)',
    'TEBLİĞ\nÇalışma\nve Sosyal Güvenlik Bakanlığından:\nİŞKOLU TESPİT KARARI',
])
def test_tr_gazette_heading(head):
    body = 'Bilindiği üzere, 9/4/2006 tarihli ve 26134 sayılı\nResmî Gazete’de yayımlanmıştır.'
    r = pieces('\n'.join((MAST, head, body)))
    assert r == [('furniture', MAST), ('heading', head), ('provision', body)]


MADDE = 'MADDE 1 – Konu burada açıklanmıştır.\nMADDE 2 – Bu Yönetmelik hükümlerini İçişleri Bakanı yürütür.'
HIST = "Yönetmeliğin Yayımlandığı Resmî\nGazete'nin\nTarihi\nSayısı\n22/5/2013\n28654"


def test_tr_publication_series():
    history = HIST + '\nYönetmelikte Değişiklik Yapan Yönetmeliğin\n' + HIST.split(' ', 1)[1]
    r = pieces(MADDE + '\n' + history + '\nEkleri için tıklayınız.')
    assert r[-3][0] == 'provision' and r[-3][1].endswith('yürütür.')
    assert r[-2:] == [('note', history), ('note', 'Ekleri için tıklayınız.')]


def test_tr_inline_reference_is_not_a_tail():
    r = pieces(MADDE + '\n' + HIST + '\nAyrıca aşağıdaki değişiklik yapılır.')
    assert not any(k == 'note' for k, _ in r)


FI = '### 1 §\n\nTeksti.\n\n### 2 §\n\nTämä laki tulee voimaan 1 päivänä kesäkuuta 2026.'
REF = 'HE 81/95\n\nSiVM 11/95\n\nEV 86/95'


@pytest.mark.parametrize('date,refs', [
    ('1 päivänä joulukuuta 1995', REF),
    ('1. päivänä joulukuuta 1995', 'HE 94/93\n\nLaVM 22/94\n\nSuVM 10/94'),
    ('29.5.2026', REF + '\n\nEuroopan parlamentin ja neuvoston asetus (EU) 2023/1543 (32023R1543); EUVL L, 191, 28.7.2023'),
])
def test_fi_printed_references(date, refs):
    sig = 'Helsingissä ' + date + '\n\nTasavallan Presidentti X Y'
    r = pieces('\n\n'.join((FI, refs, sig)), False)
    assert r[-2:] == [('note', refs), ('furniture', sig)]
    assert r[-3][0] == 'provision' and r[-3][1].endswith('2026.')


def test_fi_one_clause_signed_before_attachment():
    body = 'Eduskunnan päätöksen mukaisesti muutetaan seuraavasti.\n\nTämä laki tulee voimaan.'
    sig = 'Helsingissä 22.12.2025\n\nUlkoministeri X Y'
    tail = 'Liite: MAKSULLISET SUORITTEET'
    r = pieces('\n\n'.join((body, sig, tail)), False)
    assert r[-3:] == [('provision', body), ('furniture', sig), ('annex', tail)]


def test_fi_citation_not_terminal():
    r = pieces(FI + '\n\n' + REF + '\n\nTämä laki tulee voimaan.', False)
    assert not any(k == 'note' for k, _ in r)


@pytest.mark.parametrize('head', [
    'Ankara\nValiliğinden:\nMahalli\nÇevre Kurulu Kararı\nKarar\nTarihi : 23/10/2003\nKarar\nNo : 2003/8',
    'Tebliğ\nMaliye Bakanlığı’ndan:\n2005 Mali Yılı\nBütçe Uygulama Talimatı\n(Sıra No:\n10)',
    'Türkiye\nBüyük Millet Meclisi Komisyonları Üyeliklerine\nYapılan Seçime Dair Karar\nKarar\nNo. 821\nKarar\nTarihi: 20.10.2004',
])
def test_tr_pre_masthead_edition(head):
    r = pieces(head + '\nMahalli kurul aşağıdaki kararı almıştır.')
    assert r == [('heading', head), ('provision', 'Mahalli kurul aşağıdaki kararı almıştır.')]


def test_instructions_and_additional_decisions_not_signers_or_links():
    body = 'Bakanlık için tıklayınız.'
    r = pieces(MADDE + '\n' + body)
    assert not any(k == 'note' for k, _ in r)
    other = 'Bakanlar Kurulu Kararı\nKarar Sayısı : 2014/4815\nEkteki karar yürürlüğe girmiştir.'
    r = pieces('\n'.join((MAST, CAB, DEC, SIG, other)))
    assert all('2014/4815' not in t for k, t in r if k == 'furniture')


@pytest.mark.parametrize('fi', [False, True])
def test_sentinel_after_last_physical_line(fi):
    from compiler.frontends.repoact.passes import _edition_edges
    lines = ['Madde 2 — Bu karar.', 'Madde 3 — Bakan yürütür.', '']
    chunks = [dict(a=0, b=1, path=['art:2']), dict(a=1, b=4, path=['art:3'])]
    assert _edition_edges(lines, chunks, fi) == chunks


def test_tr_ending_after_third_article():
    rows = pieces(MAST + '\nKarar\nMadde 1 — Konu.\nMadde 2 — Bu Karar yayımı tarihinde yürürlüğe girer.'
                  '\nMadde 3 — Bu Kararı Bakan yürütür.\n')
    assert [s.split(' —')[0] for k, s in rows if k == 'provision'] == ['Madde 1', 'Madde 2', 'Madde 3']
