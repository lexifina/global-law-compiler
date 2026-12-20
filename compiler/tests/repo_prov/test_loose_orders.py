"""Unnumbered loose files and separate local attachment titles."""
import pytest
from compiler.frontends.repo_prov import adapter, embedded, ids


DO = ('Res. núm. 1\nVista: La Ley.\nRESUELVE:\nÚnico: Aprobar el Convenio.\n'
      'Dada en la Sala de Sesiones.\nFirma\n- 125 -\nLey. núm. 14-25 que modifica')
ZA = ("8 UNION GAZETTE EXTRAORDINARY, 14TH JUNE, 1957.\nAct.\nBE IT ENACTED by the Queen as follows:\n"
      '1. The following sections are hereby inserted in the code:\n"4. Text."\n'
      '· 2. This Act shall be called the Example Act, 1957.')
ZAF = 'act/1957/2/text.md'
DOF = 'resoluciones/2025/resolucion-1-25/texto.md'


def emit(unit, path, text):
    rec = dict(unit=unit, act='a', path=path, work='w:'+unit+'/a', expression='current', holding=unit,
               licence='test', retrieved_from='file:'+path)
    one = {}
    src = text.encode()
    adapter.emit(one, rec, src, ids, 'dev')
    out = one['node'][1:]
    leaves = [src[n['segments'][0][1]:n['segments'][0][2]] for n in out]
    assert b''.join(b''.join(leaves).split()) == b''.join(src.split())
    return out


def test_resolution_issue():
    out = emit('n:do', DOF, DO)
    assert [n['kind'] for n in out] == 'preamble enacting_words provision signature furniture heading'.split()
    assert (out[2]['label_raw'], out[2]['ext']['path']) == ('Único:', ['text'])


def test_gazette_short_title():
    out = emit('n:za', ZAF, ZA)
    assert [n['kind'] for n in out] == 'preamble enacting_words provision provision'.split()
    assert [(n['label_raw'], n['ext']['path']) for n in out[2:]] == [('1.', ['sec:1']), ('2.', ['sec:2'])]
    assert out[3]['segments'][0][1] == ZA.encode().index('· 2.'.encode())


@pytest.mark.parametrize('unit,path,text', [
    ('n:za', ZAF, ZA.replace('2.', '3.')), ('n:za', ZAF, ZA.replace('"4.', '2.')),
    ('n:za', ZAF, ZA.replace('This Act shall be called', 'An amendment of')),
    ('n:za', 'bill/text.md', ZA), ('n:za', DOF, DO), ('n:do', 'files/texto.md', DO),
    ('n:do', DOF, DO.replace('Único:', 'Texto:')),
])
def test_no_loose_order(unit, path, text):
    assert [n['kind'] for n in emit(unit, path, text)] == ['provision']


ID = '# Lampiran\n' + ''.join('LAMPIRAN PERATURAN DAERAH KABUPATEN A NOMOR : TAHUN 2002\n'
                             'TENTANG\n'+t+'\nNASKAH '+t+'\n' for t in ('POLA DASAR', 'PROGRAM DAERAH'))


def split(t, path='z:3'):
    src = t.strip().encode()
    c = dict(path=[path, 'ann'], file='perda/z3-lampiran.md', _members={})
    return embedded.split_file(src, 0, len(src), 'provision', c, unit='l:id-test')


def test_separate_titles():
    pieces = split(ID) or []
    assert [p['kind'] for p in pieces] == ['annex', 'annex']
    assert pieces[1]['s'] == pieces[0]['e'] == ID.encode().rindex(b'LAMPIRAN')
    assert pieces[0]['s'] == 0 and pieces[1]['e'] == len(ID.strip().encode())


def test_repeated_or_substantive_attachment():
    assert not split(ID.replace('PROGRAM DAERAH', 'POLA DASAR'))
    assert not split(ID+'Pasal 1\nText')
    assert not split(ID, 'z:1')
