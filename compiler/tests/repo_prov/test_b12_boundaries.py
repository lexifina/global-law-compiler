"""N100 regression cases; synthetic material, line breaks and numbered anchors retained."""
import pytest

from compiler.frontends.repo_prov import embedded as E, arrangement, folder, ids


def split(t, path='art:1'):
    a = t.encode()
    p = E.split_file(a, 0, len(a), 'provision', {'path': [path]})
    assert p and E._covers(a, 0, len(a), p)
    return [(x['kind'], a[x['s']:x['e']].decode()) for x in p]


@pytest.mark.parametrize('text,formula', [
    ('ARTICULO 4. Comuníquese al Poder Ejecutivo.\n', 'FIRMA - SELLO'),
    ('Articolo 2. La legge è in vigore.\n', 'Dato dalla Nostra Residenza, addì 1 marzo.\nI CAPITANI REGGENTI'),
    ('Art. 11.— Vigencia.\n\n—60—\n', 'DADO en Santo Domingo de Guzmán, Distrito Nacional,\na los dos días.'),
    ('Art. 3. São aplicáveis.\n', 'Publique-se e cumpra-se como nele se contém.\nPaços do Governo da República.'),
])
def test_execution(text, formula):
    k = split(text + formula)
    assert k[-1] == ('signature', formula)
    assert k[0][0] == 'provision' and '—60—' not in k[0][1]


def test_execution_does_not_consume_regulation():
    t = ('# Artículo 3\n.- Refrendo\nDISPOSICIÓN COMPLEMENTARIA DEROGATORIA\nÚnica.- Derógase.\n'
         'Dado en la Casa de Gobierno, en Lima.\nFIRMAS\nREGLAMENTO DE LA LEY\nCAPÍTULO I\n'
         'DISPOSICIONES GENERALES\nArtículo 1.- Objeto\n1.1 Texto.\nArtículo 2.- Alcance\n2.1 Texto.')
    k = split(t, 'art:3')
    assert ('heading', 'CAPÍTULO I\nDISPOSICIONES GENERALES') in k
    assert ('signature', 'Dado en la Casa de Gobierno, en Lima.\nFIRMAS') in k
    assert [x.splitlines()[0] for y, x in k if y == 'provision'] == [
        '# Artículo 3', 'Única.- Derógase.', 'Artículo 1.- Objeto', 'Artículo 2.- Alcance']


def test_preceding_chapter_not_section_label():
    t = '## Kapittul 1\n## Almennar ásetingar\n§ 1. Reglur.'
    assert split(t, 'par:1') == [('heading', t[:t.index('§')].strip()), ('provision', '§ 1. Reglur.')]


def test_supplement_articles_not_references():
    k = split('부칙 <법률 제123호>\n제1조(시행일) ① 시행한다.\n② 생략\n제2조부터 제5조까지 생략\n'
              '제6조(다른 법률의 개정) ① 개정한다.\n제2조제10호 및 제3조를 삭제한다.\n제7조 생략', 'buchik:123')
    assert k[0] == ('heading', '부칙 <법률 제123호>')
    assert [x.split()[0] for y, x in k if y == 'provision'] == ['제1조(시행일)', '제2조부터', '제6조(다른', '제7조']


def test_part_between_provisions_damaged_contents_caption():
    t = ('ARRANGEMENT OF SECTIONS\n1. Citation\n2. Definitions\n3. Scope of environmental rules\n'
         'BE IT ENACTED\n1. Law.\n2. Terms.\nPART VIII\nPOLLUTION CONTROL\nCoverage of rules\n3.\n(1) Scope.')
    a = t.encode()
    p = arrangement.split(a, 0, len(a), {}, E._lines, E._piece, E._seq, E._annex)
    assert p and E._covers(a, 0, len(a), p)
    assert p[-2]['kind'] == 'heading' and a[p[-2]['s']:p[-2]['e']] == b'PART VIII\nPOLLUTION CONTROL'
    assert a[p[-1]['s']:].startswith(b'Coverage of rules')


def emit(tmp_path, files):
    d = tmp_path / 'test'
    d.mkdir()
    for name, text in files.items():
        (d / name).write_text(text)
    (d / 'index.txt').write_text(''.join(name + '\n' for name in files))
    rec = dict(unit='t:xx', act='test', path='test', root=str(tmp_path), title='Test', work='w:t:xx/test',
               expression='current', holding='t:xx', retrieved_from='file:test', licence='test',
               official_url=None, commit='0' * 40, print_derived=None)
    out = {}
    _, st = folder.emit_act(out, rec, ids, 'test', {})
    return out['node'], st


def test_reprint_reference_not_heading(tmp_path):
    nodes, _ = emit(tmp_path, {'reprint-notes.md': '### 4: Amendments incorporated in this consolidation\n'
                               'Law Act 2023 (2023 No 25):\nPart 2 subpart 13\n\nLaw Act 2021: section 147'})
    assert any(n['kind'] == 'note' for n in nodes)
    assert not any(n['kind'] == 'heading' for n in nodes)


def test_enacted_regulations_displace_contents(tmp_path):
    ts = {f'regulation-{i}.md': f'Regulation {i}\n\n{i}. Caption.\n' for i in range(1, 5)}
    ts['regulation-3.md'] += ('PART III.\nDUTIES\n4. Caption.\nS.I. No. 1 of 1960.\nREGULATIONS\n'
                              'I, MINISTER, in exercise of the powers conferred, make the following regulations:\n'
                              'PART I. GENERAL.\n1. The title.\n2. In force.\nPART II. TERMS.\n3. Definition.')
    ts['regulation-4.md'] = 'Regulation 4\n\n4. The requirements apply.'
    nodes, st = emit(tmp_path, ts)
    regs = [n for n in nodes if n['kind'] == 'provision']
    assert len(regs) == st['provisions'] == 4
    assert [n['ext']['path'] for n in regs] == [[f'reg:{j}'] for j in range(1, 5)]
    assert sum(n['kind'] == 'heading' for n in nodes) >= 2
    assert sum(n['ext'].get('path_source') == 'embedded' for n in regs) == 3


def test_not_a_terminal_signature():
    a = 'Art. 2. Vigencia.\nDADO en Santo Domingo de Guzmán,\nANEXO\nArtículo 1. Texto.'.encode()
    assert not E.execution(a, 0, len(a), {})


def test_ambiguous_supplement_numbers():
    a = '부칙 <법률 제123호>\n제1조(시행일) 본문\n제1조(시행일) 본문'.encode()
    assert not E.split_file(a, 0, len(a), 'provision', {'path': ['buchik:123']})


def test_do_not_demote_earlier_enacted_file(tmp_path):
    nodes, _ = emit(tmp_path, {'regulation-1.md': 'Regulation 1\n1. No person shall enter.',
                               'regulation-2.md': 'Regulation 2\n2. Caption.\nS.I. No. 1 of 1960.\nREGULATIONS\n'
                                                  'I, MINISTER, in exercise of the powers make the following regulations:\n'
                                                  'PART I. GENERAL.\n1. Title.\n2. In force.'})
    assert any(n['kind'] == 'provision' and n['ext'].get('member') == 1 for n in nodes)
