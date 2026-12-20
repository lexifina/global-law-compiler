"""Single-article files where the local caption precedes the printed address."""
import pytest

from compiler.frontends.repo_prov import folder, ids


def emit(tmp, text, num=7):
    p = tmp / 'demo' / f'madde-{num}.md'
    p.parent.mkdir(exist_ok=True)
    p.write_bytes(text.encode())
    rec = dict(unit='n:tr', act='demo', path='demo', root=str(tmp), title='Test', work='w:n:tr/demo',
               expression='current', holding='n:tr', retrieved_from='file:' + str(tmp) + '/demo', licence='test',
               official_url=None, commit='0' * 40, print_derived=None)
    out = {}
    folder.emit_act(out, rec, ids, 'dev', {})
    return out['node']


@pytest.mark.parametrize('prefix', ['', 'BİRİNCİ BÖLÜM\nGenel Hükümler\n',
                                    'ÖRNEK YÖNETMELİK\nBİRİNCİ BÖLÜM\nGenel Hükümler\n'])
@pytest.mark.parametrize('label,tail', [('MADDE 7', ' – (1) Bu Yönetmelik.'),
                                        ('Madde 7', ' —Bu Yönetmelik.'), ('MADDE 7', '- (1) Hükümler.')])
def test_local_caption(tmp_path, prefix, label, tail):
    text = prefix + 'Yönetim Kurulu\r\n\r\n' + label + tail + '\r\n'
    nodes = emit(tmp_path, text)
    p, = [n for n in nodes if n['kind'] == 'provision']
    assert p['ext']['path'][-1] == 'art:7'
    assert p['label_source'] == 'text' and p['label_raw'] == label
    h, = [n for n in nodes if n['ext'].get('role') == 'provision_heading']
    _, a, b, _ = h['segments'][0]
    assert a == len(prefix.encode()) and text.encode()[a:b] == 'Yönetim Kurulu'.encode()
    assert bool([n for n in nodes if n['ext'].get('role') == 'division_heading']) == bool(prefix)


@pytest.mark.parametrize('body', ['MADDE 8 – (1) Hükümler.', 'MADDE 7 uyarınca.',
                                  'MADDE 7-8 kapsamı.', 'MADDE 7/A – (1) Hükümler.',
                                  '“MADDE 7 – (1) Hükümler.”', 'MADDE 7 – (1) Metin.\nMADDE 7 – (2) Metin.'])
def test_no_imputed_label(tmp_path, body):
    nodes = emit(tmp_path, 'Kapsam\n' + body + '\n')
    assert not any(n.get('label_raw') == 'MADDE 7' for n in nodes if n['kind'] == 'provision')


@pytest.mark.parametrize('prefix,caption', [
    ('', 'Tanımlar:'), ('', 'Amaç ve kapsam :'),
    ('İKİNCİ BÖLÜM\nMerkezin Amacı, Faaliyet Alanları\nve Merkez Etkinlikleri\n', 'Merkezin amacı'),
    ('DÖRDÜNCÜ BÖLÜM\n4735 Sayılı Kanuna Tabi Sözleşmelere İlişkin İşlemler\n', 'İşlemler'),
    ('İKİNCİ BÖLÜM\nÖrgütlenme,\nYönetim ve Görevler\n', 'Kapsam:'),
])
def test_caption_with_wrap_or_separator(tmp_path, prefix, caption):
    text = prefix + caption + '\nMadde 7- (1) Hükümler uygulanır.'
    nodes = emit(tmp_path, text)
    p, = [n for n in nodes if n['kind'] == 'provision']
    assert p.get('label_raw') == 'Madde 7'
    assert text.encode()[p['segments'][0][1]:].lstrip().startswith(b'Madde 7-')
    h, = [n for n in nodes if n['ext'].get('role') == 'provision_heading']
    _, a, b, _ = h['segments'][0]
    assert a == len(prefix.encode()) and text.encode()[a:b].decode() == caption
    if prefix:
        d, = [n for n in nodes if n['ext'].get('role') == 'division_heading']
        assert text.encode()[slice(*d['segments'][0][1:3])].decode().strip() == prefix.strip()


@pytest.mark.parametrize('prefix', ['Tanımlar::', 'Hüküm uygulanır.', 'İKİNCİ BÖLÜM\n4735 kişi.',
                                    'İKİNCİ BÖLÜM\n01 Sayılı Kanuna Tabi İşler\nKapsam',
                                    'İKİNCİ BÖLÜM\nGenel Hükümler\nve metin.\nKapsam'])
def test_no_prose_wrap(prefix):
    # The shared splitter can independently recognize a final caption.
    from compiler.frontends.repo_prov import embedded
    raw = (prefix + '\nMadde 7- (1) Hükümler uygulanır.').encode()
    c = dict(path=['art:7'], file='demo/madde-7.md')
    assert not embedded._label_below(raw, 0, len(raw), c)
    assert not embedded._printed_member(raw, 0, len(raw), c, None)


@pytest.mark.parametrize('prefix', ['', 'ÜÇÜNCÜ BÖLÜM\nMerkezin Organları ve Görevleri\n'])
@pytest.mark.parametrize('tail', [
    ' – (Değişik:RG-19/4/2020-31104)\n(1) Bu Yönetmelik.',
    ' – (Mülga:RG-10/1/2022-31715)(2)',
    ' – (Başlığı ile Birlikte Değişik:RG-13/7/2025-32955)',
    ' — (Değişik birinci fıkra: 28/11/2017-2017/11079 K.) Bu Yönetmelik.',
    ' – (27/7/1992 - 92/3310 K.) Bu Yönetmelik.',
    ' – (l) Yönetim Kurulu.',
    ' – 2 nci maddede yer alan işlemler.',
    ' — 3984 sayılı Kanunun değişik 12 nci maddesi gereğince.',
    '. Bu Yönetmelik.', ' – a) Kapsam.',
    ' –- (1) Bu Yönetmelik.', '. — (1) Bu Yönetmelik.', ' – 2954 Sayılı Kanun.',
])
def test_single_member_printed_body(tmp_path, prefix, tail):
    text = prefix + 'Yönetim Kurulu:\n\nMadde 7' + tail
    nodes = emit(tmp_path, text)
    p, = [n for n in nodes if n['kind'] == 'provision']
    assert p['ext']['path'] == ['art:7']
    assert p.get('label_raw') == 'Madde 7' and p['label_source'] == 'text'
    h, = [n for n in nodes if n['ext'].get('role') == 'provision_heading']
    _, a, b, _ = h['segments'][0]
    assert text.encode()[a:b].decode() == 'Yönetim Kurulu:'
    assert text.encode()[p['segments'][0][1]:].lstrip().decode() == 'Madde 7' + tail
    assert bool([n for n in nodes if n['ext'].get('role') == 'division_heading']) == bool(prefix)


@pytest.mark.parametrize('body', [
    'Madde 8 – (Mülga:RG-10/1/2022-31715)', 'Madde 7-8 sayılı Kanun.', 'Madde 7 – (bkz. Madde 8)',
    'Madde 7 – (Değişik koşullar)', '“Madde 7 – (Mülga:RG-10/1/2022-31715)”',
    'Madde 7.A Başlık.', 'Madde 7.3 sayılı karar.', 'Madde 7 – a) Kapsam.\nMadde 9 – (1) Hükümler.',
])
def test_no_secondary_member_binding(tmp_path, body):
    nodes = emit(tmp_path, 'Kapsam\n' + body)
    assert not any(n.get('label_raw') == 'Madde 7' for n in nodes)


@pytest.mark.parametrize('prefix,num,prior', [
    ('ON BİRİNCİ BÖLÜM\nSanatta Yeterlik Programı', 7, ''),
    ('ÜÇÜNCÜBÖLÜM\nGenel Hükümler', 7, ''),
    ('İşyeri Hekimlerinin Eğitimleri ve Sınavları', 7, 'ALTINCI BÖLÜM'),
    ('İşyeri Hekimlerinin Eğitimleri ve Sınavları', 7,
     'ALTINCI BÖLÜM\n(Değişik bölüm başlığı:RG-18/12/2014-29209)'),
    ('GENEL HÜKÜMLER HAKKINDA YÖNETMELİK', 1, ''),
    ('GENEL HÜKÜMLER HAKKINDA\nYÖNETMELİK', 1, ''),
])
def test_article_after_front(tmp_path, prefix, num, prior):
    if prior:
        emit(tmp_path, 'Madde 6 – (1) Bu Yönetmelik.\n' + prior, 6)
    text = prefix + '\nAmaç ve kapsam\n' + f'MADDE {num} – (1) Bu Yönetmelik.'
    nodes = emit(tmp_path, text, num)
    p, = [n for n in nodes if n['kind'] == 'provision' and n['ext']['path'] == [f'art:{num}']]
    assert p.get('label_raw') == f'MADDE {num}' and p['label_source'] == 'text'
    h, = [n for n in nodes if n['ext'].get('role') == 'provision_heading']
    _, a, b, _ = h['segments'][0]
    assert text.encode()[a:b].decode() == 'Amaç ve kapsam'
    assert any(n['kind'] == 'heading' and n['segments'][0][1:3] == [0, len(prefix.encode())] for n in nodes)


@pytest.mark.parametrize('prefix,prior,body', [
    ('Genel hükümler', 'Sonuç.', 'MADDE 7 – (1) Hükümler.'),
    ('Genel hükümler', 'ALTINCI BÖLÜM', 'MADDE 8 – (1) Hükümler.'),
    ('GENEL HÜKÜMLER HAKKINDA YÖNETMELİK', '', 'MADDE 7 – (1) Hükümler.'),
    ('ON BİRİNCİ BÖLÜM\nBaşlık', '', 'MADDE 7 – (1) Hükümler.\nMADDE 9 – (1) Test.'),
    ('“ON BİRİNCİ BÖLÜM\nBaşlık', '', 'MADDE 7 – (1) Hükümler.”'),
    ('ON KURAL BÖLÜM\nBaşlık', '', 'MADDE 7 – (1) Hükümler.'),
])
def test_no_uncertain_front(tmp_path, prefix, prior, body):
    if prior:
        emit(tmp_path, 'Madde 6 – (1) Bu Yönetmelik.\n' + prior, 6)
    nodes = emit(tmp_path, prefix + '\nAmaç ve kapsam\n' + body)
    assert not any(n.get('label_raw') == 'MADDE 7' for n in nodes)


@pytest.mark.parametrize('previous', [
    'Madde 6 – (1) Bu Yönetmelik.',
    'MADDE 6 – (Değişik:RG-19/4/2020-31104)\n(1) Bu Yönetmelik.',
])
@pytest.mark.parametrize('end', ['Fonun Gelir ve Giderleri, Denetim,', 'Fonun Gelir ve Giderleri,\nDenetim,'])
def test_division_carry_across_members(tmp_path, previous, end):
    start = 'İKİNCİ BÖLÜM\n' + end
    head = 'İzleme ve Periyodik Raporlar'
    local = 'Fonun gelir ve giderleri'
    text = head + '\n' + local + '\nMadde 7 — Fonun gelir ve giderleri aşağıda sıralanır.'
    left = previous + '\n' + start
    emit(tmp_path, left, 6)
    nodes = emit(tmp_path, text)
    provisions = {n['ext']['path'][0]: n for n in nodes if n['kind'] == 'provision'}
    assert set(provisions) == {'art:6', 'art:7'}
    assert provisions['art:7'].get('label_raw') == 'Madde 7'
    assert provisions['art:6']['segments'][0][2] == len(previous.encode())
    headings = [n for n in nodes if n['kind'] == 'heading']
    assert len(headings) == 3
    for n, doc, value, role in zip(headings, [left, text, text], [start, head, local],
                                    ['division_heading', 'division_heading', 'provision_heading']):
        _, a, b, _ = n['segments'][0]
        assert n['ext']['role'] == role
        assert doc.encode()[a:b].decode() == value


@pytest.mark.parametrize('anchor,hanging,front', [
    ('İKİNCİ BÖLÜM', 'Fonun Gelir ve Giderleri.', 'İzleme'),
    ('İKİNCİ BÖLÜM', 'Fonun Gelir ve Giderleri,', 'İzleme.'),
    ('İKİNCİ BÖLÜM', 'Fonun Gelir ve Giderleri,', '1) İzleme'),
    ('İKİNCİ BÖLÜM', 'Fonun Gelir ve Giderleri,', '“İzleme'),
    ('“İKİNCİ BÖLÜM', 'Fonun Gelir ve Giderleri,', 'İzleme'),
    ('İKİNCİ BÖLÜM', 'Yönetim Kurulu karar alır.', 'İzleme'),
    ('BÖLÜM', 'Fonun Gelir ve Giderleri,', 'İzleme'),
    ('Madde 5', 'Fonun Gelir ve Giderleri,', 'İzleme'),
])
def test_no_uncertain_carry(tmp_path, anchor, hanging, front):
    emit(tmp_path, 'Madde 6 – (1) Bu Yönetmelik.\n' + anchor + '\n' + hanging, 6)
    nodes = emit(tmp_path, front + '\nFonun gelir ve giderleri\nMADDE 7 – (1) Bu Yönetmelik.')
    assert not any(n.get('label_raw') == 'MADDE 7' for n in nodes)
