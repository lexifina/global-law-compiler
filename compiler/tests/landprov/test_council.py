"""Municipal decisions: standalone captions, reports, annexes and execution blocks."""
from _lp_util import build, kind, text


def parse(raw, f='text.txt'):
    out = build({f: raw.encode()}, 1, single=f if f.startswith('text.') else None, unit='l:tr')
    p, = kind(out, 'provision')
    return out, text(out, p)


def test_izmir_heading_and_annex():
    raw = ('MECLİS KARARI\n\nMeclisimizin 15/03/2023\n\n'
           'EK 1- PERİYODİK KONTROL TABAN VE TAVAN ÜCRETLERİ (01.01.2023-31.12.2023)\nDURAK SAYISI')
    out, p = parse(raw)
    assert p == 'Meclisimizin 15/03/2023'
    assert text(out, kind(out, 'heading')[0]) == 'MECLİS KARARI'
    assert kind(out, 'annex')[0]['label_raw'] == 'EK 1'


def test_report_after_council():
    raw = ('T.C.\n\nANKARA BÜYÜKŞEHİR\n\nBELEDİYE MECLİSİ\n\nK A R A R\n\n'
           'Altındağ İlçesi 1945.\n\nMeclis 1. Başkan V.\n\nDivan Katibi\n\nT.C.\n\n'
           'ANKARA BÜYÜKŞEHİR BELEDİYE MECLİSİ\n\nUlaşım Komisyonu Raporu\n\n'
           'Rapor No: 12 21.08.2020\n\nBÜYÜKŞEHİR BELEDİYE MECLİSİ BAŞKANLIĞINA\n\n'
           'Raporumuz Büyükşehir Belediye Meclisinin onayına arz olunur.\n\nKomisyon Başkanı')
    out, p = parse(raw, 'text.md')
    assert p == 'Altındağ İlçesi 1945.'
    assert len(kind(out, 'signature')) == 2
    assert len(kind(out, 'carried')) == 1
    assert any(text(out, h) == 'Ulaşım Komisyonu Raporu' for h in kind(out, 'heading'))


def test_bursa_masthead():
    raw = ('T.C.\nBURSA BÜYÜKŞEHİR BELEDİYESİ\nMECLİS KARARI\nKarar No : 936 Özeti: Gürsu Be\n'
           'Uygun Bulunan Karar:\nkarar verildi.\nMeclis Başkanı Katip Üye Katip Üye\n...../…./2024')
    out, p = parse(raw)
    assert p.startswith('Karar No :') and p.endswith('verildi.')
    assert any(text(out, h) == 'Uygun Bulunan Karar:' for h in kind(out, 'heading'))
    assert kind(out, 'signature')


def test_mersin_deliberation():
    raw = ('MERSİN BÜYÜKŞEHİR\nBELEDİYE MECLİSİ KARARI\nKarar Özeti: Teklifin\n'
           'KONUNUN GÖRÜŞÜLMESİ VE OYLANMASI SONUNDA\nkarar verildi.\n'
           'Büyükşehir Belediye Başkanı Meclis Katibi Meclis Yedek Katibi\nMeclis Başkanı')
    out, p = parse(raw)
    assert p.startswith('Karar Özeti:') and p.endswith('verildi.')
    assert any(text(out, h).startswith('KONUNUN') for h in kind(out, 'heading'))


def test_tekirdag_folio():
    raw = ('T.C. Tekirdağ Büyükşehir Belediyesi\n2026 Yılı - Nisan Meclis Dönemi\nYIL : 2026\n'
           'KARAR NO : 452\nKARAR\nTALEP:\nİmar ve Bayındırlık\nKOMİSYON RAPORU:\nİmar ve Bayındırlık\n'
           'KARAR:\nİmar ve Bayındırlık Komisyonu\nPowered by TCPDF (www.tcpdf.org)\n1 / 1')
    out, p = parse(raw, 'full-text.md')
    assert 'Powered by' not in p
    assert [text(out, h) for h in kind(out, 'heading')][-3:] == ['TALEP:', 'KOMİSYON RAPORU:', 'KARAR:']
    assert text(out, kind(out, 'note', 'page_number')[0]) == '1 / 1'


def test_numbered_topic():
    raw = ('2017-02-02\n28 - ARAÇ ALIM İŞİNDE KULLANILMAK ÜZERE İLLER BANKASI A.Ş. DEN KREDİ '
           'KULLANILMASI HK.\n\nİller Bankası A.Ş.\n×')
    out, p = parse(raw, 'summary.txt')
    assert p == 'İller Bankası A.Ş.'
    assert kind(out, 'heading')[0]['label_raw'] == '28'


def test_interleaved_annex_and_report():
    raw = ('MECLİS KARARI\nMeclisimizin 15/03/2023\nEK 1- PERİYODİK KONTROL\nDURAK SAYISI\n'
           'denilmektedir.\nPlan ve Bütçe Komisyonu Raporu\nMeclisimizin 15/03/2023\n'
           'EK 1- PERİYODİK KONTROL\nDURAK SAYISI\ndenilmektedir.')
    out, p = parse(raw)
    assert len(kind(out, 'carried')) == 1
    assert len(kind(out, 'annex')) == 2
    assert all(text(out, n).endswith('DURAK SAYISI') for n in kind(out, 'annex'))
    assert 'Plan ve' not in p and p.endswith('denilmektedir.')


def test_summary_lettered():
    out, _ = parse('a) Çardak Belediye Meclisinin 09/06/2014\nb) Çardak Belediye Meclisinin 07/11/2014', 'summary.txt')
    assert [n['label_raw'] for n in kind(out, 'paragraph')] == ['a)', 'b)']


def test_summary_compressed():
    out, _ = parse('14.Karatay İlçesi, Karaaslan\n15Karatay İlçesi, Karakulak\n16Karatay İlçesi, Gaziosmanpaşa', 'summary.txt')
    assert [n['label_raw'] for n in kind(out, 'paragraph')] == ['14.', '15', '16']


def test_summary_inline_execution():
    out, p = parse('İnegöl Belediyesi’nin 2021 Yılı Bütçesi\noy birliği ile karar verildi.19.10.2020\n', 'summary.txt')
    assert p.endswith('verildi.') and text(out, kind(out, 'note')[-1]) == '19.10.2020'


def test_summary_motions():
    out, _ = parse('Tekirdağ Büyükşehir Belediye Meclisinin\nÖnerge 1\nTekirdağ Büyükşehir Belediyesi\n'
                   'Önerge 5\nİlimiz Tekirdağ\n', 'summary.txt')
    assert [text(out, n) for n in kind(out, 'heading')] == ['Önerge 1', 'Önerge 5']


def test_circular_caption():
    out, p = parse('<div class="icerik">\n<div style="text-align: center;">GENELGE<br/>\n\n'
                   '(2020/02)</div>\n<div><br/>\nÜlkemizde son yıllarda alınan tedbirler\n</div>', 'genelge.md')
    assert 'GENELGE' not in p and 'GENELGE' in text(out, kind(out, 'heading')[0])


def test_municipal_publication():
    raw = ('MUNICIPALIDAD DE LIMÓN\nREFORMA AL REGLAMENTO PARA EL OTORGAMIENTO\n'
           'DE AYUDAS TEMPORALES, SUBVENCIONES Y APORTES\nEl Honorable Concejo Municipal en Sesión Ordinaria, Nº 182\n'
           'El Concejo Municipal de Limón en uso de sus facultades y atribuciones dispone y para que en lo sucesivo diga\n'
           'Publíquese en el Diario Oficial La Gaceta.\nAcuerdo definitivamente aprobado.')
    out = build({'articulo-1.md': raw.encode()}, 1, unit='l:cr')
    assert text(out, kind(out, 'provision')[0]) == raw.splitlines()[4]
    assert kind(out, 'signature') and len(kind(out, 'heading')) == 2
