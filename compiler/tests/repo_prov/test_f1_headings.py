"""Whole acts the splitter held as one provision (F1, wave 2): numbered headings and designator lines read by
common.md_split. Bodies are excerpts of repository-provision documents of the b17 sample (tree ids noted)."""
import pytest

from compiler.frontends.repo_prov import adapter, ids


def emit(tmp, lines):
    """The loose-file emit of compiler/tests/repo_prov/test_ordinals.py."""
    p = tmp / 'demo' / 'texto.md'
    p.parent.mkdir()
    p.write_text('\n'.join(lines) + '\n')
    rec = dict(unit='n:pt', act='demo', path='demo/texto.md', root=str(tmp), title='Test', work='w:n:pt/demo',
               expression='current', holding='n:pt', retrieved_from='file:' + str(tmp) + '/demo', licence='test',
               official_url=None, commit='0' * 40, print_derived=None)
    out = {}
    adapter.emit(out, rec, p.read_bytes(), ids, 'dev')
    return out['node'], p.read_bytes()


def chunks(body):
    lines, seps, fm, front, ch, whole = adapter.layout(body + '\n')
    return [(c['path'], lines[c['a']].strip()[:24], c['context']) for c in ch], whole, lines


# t:a6783182a004 (LT law XIII-2876): '#### N straipsnis.' headings held as one provision
LT = ('LIETUVOS RESPUBLIKOS\nĮSTATYMAS\n2020 m. balandžio 30 d. Nr. XIII-2876\nVilnius\n'
      '#### 1 straipsnis. Įstatymo paskirtis ir taikymas\n1. Šis įstatymas reguliuoja vartojimo sutartis.\n'
      '#### 2 straipsnis. Pagrindinės šio įstatymo sąvokos\n1. Bilietas – dokumentas.\n'
      '#### 3 straipsnis. Sutarties nutraukimo apribojimai\n1. Paslaugų teikėjas negali nutraukti sutarties.')


def test_lithuanian_articles(tmp_path):
    ch, whole, _ = chunks(LT)
    assert not whole and [p for p, _, _ in ch] == [['pre'], ['art:1'], ['art:2'], ['art:3']]
    nodes, _ = emit(tmp_path, LT.split('\n'))
    assert [n['label_raw'] for n in nodes if n['kind'] == 'provision'] == ['1 straipsnis', '2 straipsnis', '3 straipsnis']


# t:90441f022672 (MD law 320/2012): plain 'Articolul N.' lines under a chapter line
MD = ('# Legea nr. 320 din 27.12.2012 cu privire la activitatea Poliției\n\nLEGE\n\n'
      'Parlamentul adoptă prezenta lege organică.\n\nCapitolul I DISPOZIŢII GENERALE\n\n'
      'Articolul 1. Obiectul şi sfera de reglementare (1) Prezenta lege stabileşte cadrul juridic.\n\n'
      'Articolul 2. Poliţia Poliţia este o instituţie publică specializată a statului.\n\n'
      'Capitolul II ORGANIZAREA POLIŢIEI\n\nArticolul 3. Cadrul juridic Poliţia activează conform Constituţiei.')


def test_designator_lines_and_chapters(tmp_path):
    ch, whole, lines = chunks(MD)
    assert not whole and [p for p, _, _ in ch] == [['pre'], ['art:1'], ['art:2'], ['art:3']]
    ctx = [c for _, _, c in ch]
    assert ctx[1] == ctx[2] != ctx[3] and ctx[3]
    # the chapter lines are left between the chunks, where the emitter reads division headings
    assert not any('Capitolul' in x for p, x, _ in ch)
    nodes, data = emit(tmp_path, MD.split('\n'))
    heads = [data[n['segments'][0][1]:n['segments'][0][2]].decode() for n in nodes if n['kind'] == 'heading']
    assert any(h.startswith('Capitolul II') for h in heads)
    assert not any(b'Capitolul' in data[n['segments'][0][1]:n['segments'][0][2]] for n in nodes if n['kind'] == 'provision')


# t:7d07f01181fa (BR lei complementar): '§ 1º' ... are paragraphs of 'Art. 1º', not provisions
BR = ('Art. 1º\nFicam criadas na Comarca de Parnamirim a 3ª Vara Criminal.\n\n'
      '§ 1º As competências específicas da 1ª Vara Criminal estão no Anexo IX.\n\n'
      '§ 2º A 4ª Vara Cível terá a competência do anexo.\n\n§ 3º Fica renomeada a atual Vara da Fazenda Pública.')


# t:f33110c8054d (FR): a list of amended articles is not a count of provisions
FR = '# Article 2\n\nA modifié les dispositions suivantes :\n\n-Arrêté du 25 février 2016\n\nArt. 1,\n\nArt. 2\n'


@pytest.mark.parametrize('body', [BR, FR, MD.replace('Articolul 2.', 'Articolul 4.'),
                                  LT.replace('2 straipsnis. Pagrindinės', '2 straipsnis pagrindinės')])
def test_no_count_no_split(body):
    ch, whole, _ = chunks(body)
    assert whole or not any(p[0].startswith('art:2') for p, _, _ in ch)
