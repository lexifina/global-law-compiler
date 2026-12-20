"""Relative byte offsets in folder, multi-chunk and standalone publications."""
from collections import Counter

import pytest

from compiler.frontends.repo_prov import adapter, embedded, folder, ids


def parts(body, tail, kind='provision'):
    a = ('ñ.\n' + body + '\r\n\r\n  ' + tail).encode()
    p = embedded.split_file(a, 4, len(a), kind, {'path': ['art:2']})
    if not p:
        return []
    assert embedded._covers(a, 4, len(a), p)
    assert sum(bool(x.get('orig')) for x in p) == 1
    assert all(x['s'] < x['e'] <= len(a) for x in p)
    return [(x['kind'], a[x['s']:x['e']].decode()) for x in p]


@pytest.mark.parametrize('tail', [
    'Visto, il Guardasigilli: FIRMA\nRegistrato alla Corte dei conti.',
    'Fait à Alger, le 5 Rajab 1442 correspondant au 17 février 2021.\nSignature.',
    'Fait à Kinshasa, le 12 novembre 2014.',
    'Dado en la Presidencia de la República.—San José, a los seis días.',
    'Comuníquese al Presidente de la República para su promulgación.',
    'صدر برياسة الجمهورية فى 16 جمادى الأولى سنة 1394.',
    'Президент України ПІДПИС\nм. Київ, 19 березня 1999 року N 528-XIV',
    'Budapest, 1999. április 8.\nElnök',
    'Dated this 15th day of July, 1929.\nMinister for Finance.',
    'GIVEN under the Official Seal of the Minister.',
    'Publique-se.\nO Presidente.',
])
def test_signature_at_line_start(tail):
    body = '# Article 2\nEntrée en vigueur.'
    assert parts(body, tail) == [('provision', body + '\r\n\r\n'), ('signature', '  ' + tail)]


@pytest.mark.parametrize('kind', ['provision', 'signature'])
def test_sibling_annex(kind):
    a = parts('Le présent acte est adopté.', 'Annexe II\nTable des matières.', kind)
    assert [k for k, s in a] == [kind, 'annex']
    assert a[-1][1].strip() == 'Annexe II\nTable des matières.'


@pytest.mark.parametrize('tail', [
    'Comuníquese, etc.', 'Comuníquese a la Secretaría General.', 'Fait à ,le .\nSignature du demandeur',
    'Dated at _____', 'In witness whereof we sign ______', 'Minister for Health.',
    'IL PRESIDENTE DELLA REPUBBLICA\nPROMULGA la seguente legge:', 'Annexe II du décret',
    '«Texte à insérer.\nFait à Alger, le 17 février.»',
])
def test_controls(tail):
    assert not parts('Article 2. Text.', tail)


def test_serial_file_only_final_provision_and_label_kept():
    end = 'Fait à Alger, le 17 février.'
    a = f'Article 1. Début.\n{end}\nArticle 2. Validité.\n{end}'.encode()
    chunks = [dict(path=[f'art:{i}'], label_raw=f'Article {i}', file='a', context=['part:1'],
                   line_start=i*2-1, line_end=i*2) for i in (1, 2)]
    nodes, st = [], Counter()

    def child(k, par, th, s, e, **kw):
        nodes.append(dict(kind=k, s=s, e=e, **kw))
        return nodes[-1]

    folder._file_nodes(a, 'h', {}, chunks, child, st, {}, {'unit': 't:xx'}, 'w')
    assert (st['provisions'], st['signature']) == (2, 1)
    p, q = [p for p in nodes if p['kind'] == 'provision']
    assert end in a[p['s']:p['e']].decode()
    assert q['label_raw'] == 'Article 2' and q['ext']['path'] == ['art:2']
    assert nodes[-1]['s'] == q['e'] == a.rindex(end.encode())


def test_loose_member():
    rec = dict(unit='t:xx', act='a', path='a.md', work='w:t:xx/a', expression='current', holding='t:xx',
               licence='test', retrieved_from='file:a.md')
    src = 'Art. 2.\nSi applica.\nVisto, il Guardasigilli: FIRMA'.encode()
    out = {}
    adapter.emit(out, rec, src, ids, 'dev')
    signatures = [n for n in out['node'] if n['kind'] == 'signature']
    assert len(signatures) == 1
    assert signatures[0]['segments'][0][1] == src.index(b'Visto,')


def test_trailing_title_shared_byte_partition():
    p = parts('Droit à un recours.', 'CHAPITRE II\nTarifs')
    assert [k for k, s in p] == ['provision', 'heading']
    assert p[1][1].strip() == 'CHAPITRE II\nTarifs'


def test_loose_partition_title():
    rec = dict(unit='t:xx', act='a', path='a.md', work='w:t:xx/a', expression='current', holding='t:xx',
               licence='test', retrieved_from='file:a.md')
    src = 'Article 2.\nDroit à un recours.\nCHAPITRE II\nTarifs'.encode()
    out = {}
    adapter.emit(out, rec, src, ids, 'dev')
    h = [n for n in out['node'] if n['kind'] == 'heading']
    assert any(n['segments'][0][1:3] == [src.index(b'CHAPITRE'), len(src)] for n in h)


def test_guard_rejects_piece_beyond_extent():
    assert not embedded._covers(b'a b', 0, 1, [dict(s=0, e=3)])


@pytest.mark.parametrize('unit,body,tail,kind', [
    ('n:kr', '공포한 날부터 시행한다.', '부칙', 'annex'),
    ('n:tw', '公布施行。', '第二章 總則', 'heading'),
    ('n:kr', '공포한 날부터 시행한다.', '부 칙에 따른다.', None),
    ('n:kr', '「시행한다.', '부칙\n」', None),
    ('n:tw', '公布施行。', '第二章 的規定執行。', None),
    ('n:xx', '공포한 날부터 시행한다.', '[별지 제1호서식] 근무상황부', None),
])
@pytest.mark.parametrize('serial', [False, True])
def test_regional_partition(unit, body, tail, kind, serial):
    first = body + '\n'
    a = (first + tail).encode()
    chunk = dict(path=['art:1'], label_raw='1', file='a', line_start=1, line_end=2)
    if serial:
        chunk['context'] = []
    nodes, nested, parent = [], [], {}

    def child(k, par, th, s, e, **kw):
        (nodes if par is parent else nested).append((k, s, e))
        return kw

    folder._file_nodes(a, 'h', parent, [chunk], child, Counter(), {}, {'unit': unit}, 'w')
    cut = len(first.encode())
    assert nodes == ([('provision', 0, cut), (kind, cut, len(a))] if kind else [('provision', 0, len(a))])
    assert nested == ([('heading', cut, len(a))] if kind == 'annex' else [])


def test_loose_regional_partition():
    rec = dict(unit='n:tw', act='a', path='a.md', work='w:n:tw/a', expression='current', holding='n:tw',
               licence='test', retrieved_from='file:a.md')
    a = '第十條\n公布施行。\n附表一'.encode()
    out = {}
    adapter.emit(out, rec, a, ids, 'dev')
    assert [n['segments'][0][1:] for n in out['node'] if n['kind'] == 'annex'] == [
        [a.index('附表一'.encode()), len(a), None]]
