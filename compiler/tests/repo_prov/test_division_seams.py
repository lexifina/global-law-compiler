"""Printed division captions between numbered articles in a single source."""
import pytest
from compiler.frontends.repo_prov import folder, ids, embedded


PT = ('n:pt', 'texto.md', 'Artigo 4.º\nRegras\n1 - Aplicam-se as seguintes medidas:\na) Cobrança;\nb) Multa.\n2 - O montante é devido.', 'SECÇÃO II\nDas medidas',
      'Artigo 5.º\nProcesso\nAplica-se o artigo anterior.')


def emit(tmp_path, monkeypatch, case, *, previous='', flags=None, addr='art:5', third=None, third_flags=None):
    unit, name, art, division, nex = case
    file = 'test/' + name
    (tmp_path / 'test').mkdir()
    text = previous + '\n'.join([art, division, nex])
    if third:
        text += '\n' + third
    data = text.encode()
    (tmp_path / file).write_bytes(data)
    start = previous.count('\n') + 1
    end = start + len(art.splitlines()) + len(division.splitlines())
    ctx = ['chap:i'] if unit == 'n:pt' else []
    chunks = [dict(path=['art:4'], file=file, label_raw=art.splitlines()[0].split(' –')[0],
                   line_start=start, line_end=end-1, context=ctx),
              dict(path=[addr], file=file, label_raw=nex.splitlines()[0].split(' –')[0],
                   line_start=end, line_end=end-1+len(nex.splitlines()), context=ctx, **(flags or {}))]
    if third:
        chunks.append(dict(path=['art:6'], file=file, label_raw='MADDE 6', line_start=chunks[-1]['line_end']+1,
                           line_end=len(text.splitlines()), context=ctx, **(third_flags or {})))
    if previous:
        chunks.insert(0, dict(path=['preamble'], file=file, label_raw=None, line_start=1, line_end=start-1))
    monkeypatch.setattr(folder, 'provisions_A', lambda *a: chunks)
    rec = dict(unit=unit, act='test', path='test', root=str(tmp_path), title='Test', work='w:'+unit+'/test',
               expression='current', holding=unit, retrieved_from='file:test', licence='test',
               official_url=None, commit='0' * 40, print_derived=None)
    out = {}
    folder.emit_act(out, rec, ids, 'test', {})
    roles = {'division_heading'}
    if unit == 'n:tr':
        roles.add('provision_heading')
    return [(n, b''.join(data[a:b] for _, a, b, _ in n['segments']).decode().strip()) for n in out['node']
            if n['kind'] == 'provision' or n['ext'].get('role') in roles]


@pytest.mark.parametrize('case', [PT, (*PT[:3], 'CAPÍTULO IV\nRecursos Humanos', PT[-1])])
def test_serial_title_between_articles(tmp_path, monkeypatch, case):
    out = emit(tmp_path, monkeypatch, case)
    assert [n['kind'] for n, _ in out] == ['provision', 'heading', 'provision']
    (_, first), (heading, title), (_, last) = out
    assert title == case[3] and heading['label_raw'] == title.splitlines()[0]
    assert all(line in case[2] for line in first.splitlines()) and last.startswith(case[4][:7])
    assert heading['segments'][0][1] == len((case[2]+'\n').encode())


@pytest.mark.parametrize('case,kw', [
    (PT, {'previous': 'Passa a ter a seguinte redação:\n«\n'}), (PT, {'addr': 'art:6'}),
    ((*PT[:2], PT[2].replace('Aplicam-se as seguintes medidas', 'Passa a ter a seguinte redação'), *PT[3:]), {}),
    ((*PT[:2], PT[2].replace('b) Multa.\n', ''), *PT[3:]), {}),
    ((*PT[:2], PT[2].replace('a)', 'i)'), *PT[3:]), {}),
    (PT, {'flags': {'form': True}}), (PT, {'flags': {'contents': True}}),
    ((*PT[:-1], PT[-1].replace('5', '6')), {}), ((*PT[:2], PT[2][:-1]+':', *PT[3:]), {}),
    ((*PT[:3], 'SECÇÃO II\nAplicam-se as regras.', PT[-1]), {}),
    ((*PT[:3], 'SECÇÃO II\nModelo ____', PT[-1]), {}), (('n:tl', *PT[1:]), {}),
])
def test_uncertain_title_kept(tmp_path, monkeypatch, case, kw):
    out = emit(tmp_path, monkeypatch, case, **kw)
    assert case[3] in out[bool(kw.get('previous'))][1]


def test_parallel_articles_keep_path_and_count():
    _, name, art, title, nex = PT
    A = '\n'.join([art, title, nex]).encode()
    mid = A.index(nex.encode())
    c = dict(file='a/'+name, path=['text'])
    ps = [dict(s=0, e=mid, kind='provision', path=['art:4'], label='Artigo 4.º'),
          dict(s=mid, e=len(A), kind='provision', path=['art:5'], label='Artigo 5.º')]
    parts = embedded.partition_members(A, 0, len(A), 'provision', c, ps, unit='n:pt')
    assert [p['kind'] for p in parts] == ['provision', 'heading', 'provision']
    assert parts[0] == dict(ps[0], e=len((art+'\n').encode())) and parts[-1] == ps[1]
    assert embedded._covers(A, 0, len(A), parts)


TR = ('n:tr', 'text.md', 'MADDE 4 – (1) Bu Yönetmelikte geçen;\na) Müdür: Merkez Müdürünü,\nifade eder.',
      'İKİNCİ BÖLÜM\nMerkezin Amacı ve Faaliyet Alanları\nMerkezin\namacı',
      'MADDE 5 – (1) Merkezin amacı, eğitim vermektir.')


@pytest.mark.parametrize('case', [
    TR, (*TR[:2], TR[2].replace('4 –', '4\n–'), *TR[3:]), (*TR[:3], TR[3].replace(' ve', '\nve'), TR[4]),
    (*TR[:2], 'MADDE 4 –\n(1) Toplantıları düzenlemek.',
     'ÜÇÜNCÜ BÖLÜM\nMerkezin\nYönetim Organları ve Görevleri\nMerkezin\nyönetim organları',
     'MADDE 5 –\n(1) Merkezin yönetim organları\nşunlardır:\na) Müdür.'),
    (*TR[:3], 'DÖRDÜNCÜ BÖLÜM\nÇeşitli ve Son\nHükümler\nPersonel\nihtiyacı',
     'MADDE 5\n– (1) Merkezin akademik, teknik ve\nidari personel ihtiyacı karşılanır.'),
])
def test_wrapped_serial_captions(tmp_path, monkeypatch, case):
    out = emit(tmp_path, monkeypatch, case)
    title, first, second = case[3].rsplit('\n', 2)
    assert [n['kind'] for n, _ in out] == ['provision', 'heading', 'provision', 'heading']
    assert [t for _, t in out] == [case[2], title, case[4], first + '\n' + second]
    prev, division, article, caption = [n for n, _ in out]
    assert article['ext']['path'] == ['art:5'] and article['label_raw'] == 'MADDE 5'
    assert caption['parent_key'] == article['node_key']
    assert prev['parent_key'] == division['parent_key'] == article['parent_key']
    assert division['label_raw'] == title.splitlines()[0]
    assert caption['segments'][0][1] == len((case[2]+'\n'+title+'\n').encode())


@pytest.mark.parametrize('case,kw', [
    (TR, {'flags': {'form': True}}), (TR, {'flags': {'contents': True}}), (TR, {'addr': 'art:8'}),
    (TR, {'previous': '“\n'}), (('n:cy', *TR[1:]), {}),
    ((*TR[:3], TR[3].replace('Merkezin Amacı', 'Merkezin Amacı:'), TR[4]), {}),
    ((*TR[:3], TR[3].replace('amacı', 'amacı.'), TR[4]), {}),
    ((*TR[:3], TR[3].replace('amacı', 'görevi'), TR[4]), {}),
    ((*TR[:3], TR[3].replace('Merkezin Amacı', '___'), TR[4]), {}),
    ((*TR[:4], TR[4].replace('5', '4')), {}),
    ((*TR[:4], TR[4].replace('eğitim vermektir', 'aşağıdaki şekilde değiştirilmiştir')), {}),
    ((*TR[:4], TR[4].replace('Merkezin', '“Merkezin')+'”'), {}),
    ((*TR[:4], TR[4].replace('Merkezin', 'Bitti. Merkezin')), {}),
])
def test_unconfirmed_serial_captions(tmp_path, monkeypatch, case, kw):
    assert not [n for n, _ in emit(tmp_path, monkeypatch, case, **kw)
                if n['ext'].get('role') == 'provision_heading']


MIDDLE = 'MADDE 5 – (1) Kontenjanlar her yıl belirlenir.'
THIRD = 'MADDE 6 – (1) Kabul işlemleri tamamlanır.'
PAIR = (*TR[:3], 'İKİNCİ BÖLÜM\nÖğrenci Kabul-Kayıt Koşulları ve Statüsü\nÖğrenci\nkontenjanları',
        MIDDLE + '\nÖğrenci\nkabul-kayıt koşulları')


@pytest.mark.parametrize('case', [
    PAIR,
    (*TR[:3], 'DÖRDÜNCÜ BÖLÜM\nDönem I, II ve III ile İlgili Hükümler\nDers\nkurulu',
     'MADDE 5 – (1) Dersler bu dönemde başlar.\nDers\nkurulu sınavı'),
    (*TR[:3], 'İKİNCİ BÖLÜM\nÖğrenci Kayıt ve Kabul İşlemleri, İntibak ve Yatay\nGeçişler\nKayıtla\nilgili genel esaslar',
     'MADDE 5 – (1) Öğrenciler kayıt edilir.\nKayıt\nyenileme ve öğrenim ücreti'),
    (*TR[:3], 'DÖRDÜNCÜ BÖLÜM\nÇeşitli ve Son\nHükümler\nMerkez\nbirimleri',
     'MADDE 5 – (1) Birimler kurulur.\nPersonel\nihtiyacı'),
])
def test_serial_pair(tmp_path, monkeypatch, case):
    out = emit(tmp_path, monkeypatch, case, third=THIRD)
    assert [n['kind'] for n, _ in out] == ['provision', 'heading', 'provision', 'heading', 'provision', 'heading']
    division, a, b = case[3].rsplit('\n', 2)
    middle, c, d = case[4].rsplit('\n', 2)
    assert [t for _, t in out] == [case[2], division, middle, a+'\n'+b, THIRD, c+'\n'+d]
    for i in (2, 4):
        assert out[i+1][0]['parent_key'] == out[i][0]['node_key']
        assert out[i][0]['ext']['path'] == [f'art:{i//2 + 4}']


@pytest.mark.parametrize('third,flags,edit', [
    (None, {}, {}), (THIRD.replace('6', '7'), {}, {}), (THIRD, {'reserved': True}, {}),
    (THIRD, {'form': True}, {}), (THIRD, {'contents': True}, {}), (THIRD, {'join': True}, {}),
    (THIRD, {}, {'belirlenir.': 'belirlenir:'}), (THIRD, {}, {'koşulları': 'koşulları.'}),
    (THIRD, {}, {'Öğrenci': '“Öğrenci'}), (THIRD, {}, {'Öğrenci': '___'}),
    (THIRD, {}, {'Öğrenci': 've'}), (THIRD, {}, {'Öğrenci': 'Öğrenci kabul'}),
    (THIRD.replace('Kabul işlemleri tamamlanır', 'Aşağıdaki şekilde değiştirilmiştir'), {}, {}),
])
def test_serial_pair_controls(tmp_path, monkeypatch, third, flags, edit):
    middle = PAIR[-1]
    for a, b in edit.items():
        middle = middle.replace(a, b)
    out = emit(tmp_path, monkeypatch, (*PAIR[:-1], middle), third=third, third_flags=flags)
    assert not [n for n, _ in out if n['ext'].get('role') == 'provision_heading']
