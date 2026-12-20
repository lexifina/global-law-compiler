"""Detached material at clause boundaries and an optional inclusive-count replay."""
from hashlib import sha256
import json
import os
from pathlib import Path

import pytest


def edge(flag, text, marker):
    return pytest.param(text, marker, id=f'FLAG-{flag}-{marker[:4]}',
                        marks=pytest.mark.xfail(reason=f'FLAG-{flag}', raises=AssertionError))


@pytest.mark.parametrize('source,marker', [
    edge(10269, '부 칙 <조례 제6169호, 2026. 8. 10.>\n이 조례는 공포한 날부터 시행한다.\n\n'
         '[별지 제1호서식] 신청서\n[별지 제2호서식] 통지서\n', '[별지 제1'),
    edge(10269, '부 칙 <조례 제6169호, 2026. 8. 10.>\n이 조례는 공포한 날부터 시행한다.\n\n'
         '별표_1_목록 <삭제 2017.4.10.>\n별표_2_목록\n', '별표_1_'),
    edge(10270, '26. § A.\n\n27. § B.\n X. Y. s. k.,\n miniszterelnök\n', 'miniszterelnök'),
    edge(10270, '26. § A.\n\n27. § B.\n X. Y. s. k.,\n miniszterelnök\nHATÁROZATOK\n1. A.\n', 'miniszterelnök'),
    edge(10271, '# Ortsrecht\n\n- Gemeinde: X\n- Hinweis: Sammlung\n\n'
         '- Text: nicht übernommen - nur die Angaben oben\n', '- Text:'),
    edge(10272, '## AN ACT\n\nFor relief.\n\nJune 3, 1948\n\n[H. R. 2384]\n\n'
         '[Private Law 333]\n\nThat the Secretary may pay.\n\nApproved June 3, 1948.\n', 'Approved'),
    edge(10272, '# 407.516. Odometer.\n\n1. Rule.\n\n3. Penalty.\n\n\xad\xad--------\n\n'
         '(L. 1983 S.B. 9, A.L. 2014 S.B. 491)\n\nEffective 1-01-17\n', '(L. 1983'),
])
def test_external_lines(source, marker):
    pytest.importorskip('lawlint.adapters.core')
    adapter = pytest.importorskip('compiler.frontends.repoact.adapter')
    lines, _, _, front, chunks, _ = adapter.layout(source, None)
    i, = [j for j, line in enumerate(lines) if line.strip().startswith(marker)]
    owners = [adapter._kind(c['path']) for c in chunks if c['a'] <= i < c['b']]
    owners.extend(k for k, a, b, _ in front if a <= i < b)
    if not owners:
        pytest.fail('detached material discarded')
    assert 'provision' not in owners


@pytest.mark.xfail(reason='FLAG-10273', raises=AssertionError)
def test_approved_instrument():
    pytest.importorskip('lawlint.adapters.core')
    adapter = pytest.importorskip('compiler.frontends.repoact.adapter')
    text = ('ПОСТАНОВЛЕНИЕ\nПравительство Российской Федерации постановляет:1. Утвердить '
            'прилагаемые Правила.\nПредседатель Правительства\nРоссийской Федерации X. УТВЕРЖДЕНЫ\n'
            'постановлением Правительства\nРоссийской Федерации\nот 27 августа 2014 г. № 865\n'
            'ПРАВИЛА\n1. Предмет.\n2. Сроки.\n')
    chunks = adapter.layout(text, None)[4]
    if not chunks:
        pytest.fail('empty layout')
    assert not any(c['a'] <= 1 and c['b'] > 8 and adapter._kind(c['path']) == 'provision'
                   for c in chunks)


@pytest.mark.xfail(reason='FLAG-10274', raises=AssertionError)
def test_stated_inclusive_count():
    """Set REPO_GR_SAMPLE to the unsealed sample shard containing act 5201."""
    if not os.getenv('REPO_GR_SAMPLE'):
        pytest.skip('requires repo-act sample with the Greek memorandum')
    root = Path(os.environ['REPO_GR_SAMPLE']).resolve()
    for d in [*reversed(root.parents), root, root/'tables', root/'blobs']:
        if d.is_symlink() or (d/'SEALED.md').exists():
            pytest.skip('not a direct unsealed shard')
    digest = 'ece4c8ac9ab18d718f84addd9c738f6fd49cb6a6d249053a15af6df04e412505'
    blob, nodes = root/'blobs'/digest, root/'tables/node.jsonl'
    if blob.is_symlink() or nodes.is_symlink() or sha256(blob.read_bytes()).hexdigest() != digest:
        pytest.fail('wrong witness')
    with nodes.open('rb') as stream:
        matches = [json.loads(line) for line in stream if digest.encode() in line]
    tree, = {n['tree_id'] for n in matches}
    # TOC [902,2501): two outer articles plus incorporated 1–14.
    # Do not manufacture text to meet this threshold; retain extraction diagnostics.
    assert sum(n['kind'] == 'provision' for n in matches if n['tree_id'] == tree) == 16


@pytest.mark.parametrize('digest,marker,offset,wrong', [
    pytest.param('9127b8086423', '[별표 1]', 31026, 'provision',
                 marks=pytest.mark.xfail(reason='FLAG-10284', raises=AssertionError)),
    pytest.param('aae3ef0c30da', 'Approved', 666, 'provision',
                 marks=pytest.mark.xfail(reason='FLAG-10285', raises=AssertionError)),
    pytest.param('c17dae0fe4f3', 'Melléklet az 52/2005.', 4737, 'provision',
                 marks=pytest.mark.xfail(reason='FLAG-10286', raises=AssertionError)),
    pytest.param('625881feca95', 'Yleissäännös', 126, 'preamble',
                 marks=pytest.mark.xfail(reason='FLAG-10287', raises=AssertionError)),
    pytest.param('bf5f1abed39a', 'Çeşitli ve Son Hükümler', 8171, 'provision',
                 marks=pytest.mark.xfail(reason='FLAG-10288', raises=AssertionError)),
    pytest.param('5fcf21306c00', '4. § (1) bekezdés', 17990, 'provision',
                 marks=pytest.mark.xfail(reason='FLAG-10289', raises=AssertionError)),
    pytest.param('795f67652ba5', 'Amaç', 248, 'preamble',
                 marks=pytest.mark.xfail(reason='FLAG-10290', raises=AssertionError)),
    ('bf5f1abed39a', 'MADDE 9', None, 'preamble'),
])
def test_frozen_boundaries(digest, marker, offset, wrong):
    """Replay c6f58a0 source bytes through the imported adapter, not stored rows."""
    if not os.getenv('REPO_EDGE_SAMPLE'):
        pytest.skip('requires repo-act sample with the boundary witnesses')
    root = Path(os.environ['REPO_EDGE_SAMPLE']).absolute()/'blobs'
    for d in [*reversed(root.parents), root]:
        if d.is_symlink() or (d/'SEALED.md').exists():
            pytest.skip('not a direct unsealed shard')
    blob, = root.glob(digest+'*')
    if blob.is_symlink():
        pytest.fail('not a direct blob')
    data = blob.read_bytes()
    if sha256(data).hexdigest() != blob.name:
        pytest.fail('digest mismatch')
    if offset is None:
        offset = data.index(marker.encode(), 8171)
    if not data.startswith(marker.encode(), offset):
        pytest.fail('unexpected source')
    pytest.importorskip('lawlint.adapters.core')
    adapter = pytest.importorskip('compiler.frontends.repoact.adapter')
    keys = pytest.importorskip('glcv.keys')
    rec = dict(unit='n:test', act=digest, path=digest+'.md', work='w:n:test/'+digest,
               expression='current', holding='n:test', retrieved_from='file:/fixture/'+digest,
               retrieved_at='2026-12-15T00:00:00Z')
    out = {}
    adapter.emit(out, rec, data, keys, 'test')
    # A gap in layout() can become a heading during emission.
    owners = [n['kind'] for n in out['node'] if n['kind'] not in ('instrument', 'division')
              for _, a, b, _ in n['segments'] if a <= offset < b]
    if not owners:
        pytest.fail('material discarded')
    if marker == 'MADDE 9':
        assert owners == ['provision']
    assert wrong not in owners
