"""P7 pre-review: screen every tree; never count an alert as a decision."""
from copy import deepcopy
from hashlib import sha256

import pytest

from compiler.frontends.taxast.boundary_review import candidates
from compiler.frontends.taxast.review_census import measure, rates


TEXT = '§\nArtigo 2.º\nTexto final.\nANEXO\nTabela de taxas\n'.encode()
SHA = sha256(TEXT).hexdigest()
A = TEXT.index(b'Artigo')
B = TEXT.index(b'ANEXO')
N = len(TEXT)


def fixture():
    doc = dict(source={'parser': 'p_generic'}, cc='PT', lang='pt')
    root = dict(kind='instrument', tree_id='t', node_key='root', parent_key=None,
                segments=[[SHA, 0, N, None]], ext=dict(tax=dict(doc=doc, file='pt/act')))
    art = dict(kind='provision', tree_id='t', node_key='n', parent_key='root',
               segments=[[SHA, A, N, None]], ext=dict(tax=dict(id='act/2')))
    return [root, art]


def read(sha):
    assert sha == SHA
    return TEXT


def test_annex_projection_is_diagnostic_in_bytes():
    rows = fixture()
    before = deepcopy(rows)
    assert list(candidates(rows, read)) == [dict(file='pt/act', node='act/2', blob=SHA,
                                                piece=[A, N], review_only=True,
                                                proposed=[[A, B, 'provision'], [B, N, 'annex']])]
    assert rows == before
    assert not list(candidates(rows, lambda _: b'%PDF-1.4'))
    assert not list(candidates(rows, lambda _: None))


def test_exclude_child_and_grandchild():
    rows = fixture()
    rows.append(dict(rows[1], kind='paragraph', node_key='p', parent_key='n',
                     segments=[[SHA, A, B, 'lead_in']]))
    rows.append(dict(rows[1], kind='point', node_key='q', parent_key='p',
                     segments=[[SHA, B, N, None]]))
    assert not list(candidates(rows, read))
    # A child with only a lead-in still contains the grandchild's whole extent.
    rows[2]['segments'] = [[SHA, A, A + 1, 'lead_in']]
    rows[3]['segments'] = [[SHA, A + 1, N, None]]
    assert not list(candidates(rows, read))


def test_hits_are_not_confirmations():
    rows = fixture()
    metrics, hits, proposals = measure(rows, read, 's01', {})
    assert metrics['documents'] == 1 and metrics['lost'] == 0 and metrics['bytes'] == N
    assert metrics['hits'] == len(hits) > 0
    assert metrics['proposals'] == len(proposals) == 1
    assert metrics['proposal:annex'] == 1
    summary = rates(metrics)
    assert summary['serious'] is None and summary['closing_only'] is None
    assert summary['candidate_rate'] == 1 and summary['lost_rate'] == 0
    assert summary['unadjudicated'] == len(hits)


@pytest.mark.parametrize('start,end,role', [(A, B, 'lead_in'), (A, B - 1, 'lead_in')])
def test_loss_check_is_not_root_hash_only(start, end, role):
    rows = fixture()
    rows[1]['segments'] = [[SHA, start, end, role], [SHA, B + 2, N, 'closing']]
    assert measure(rows, read, 's01', {})[0]['lost'] == 1
    rows = fixture()
    rows.append(dict(rows[1], node_key='extra'))
    assert measure(rows, read, 's01', {})[0]['lost'] == 1


def test_bad_blob_is_fatal():
    with pytest.raises(ValueError, match='blob'):
        measure(fixture(), lambda _: TEXT[::-1], 's01', {})


def test_unaligned_not_pass():
    rows = fixture()[:1]
    rows[0]['segments'] = []
    metrics = measure(rows, read, 's00', {})[0]
    assert metrics['no_rendition'] == 1 and rates(metrics)['lost_rate'] is None
    with pytest.raises(ValueError, match='unbound'):
        measure(rows + fixture()[1:], read, 's00', {})


def test_all_including_quarantine(tmp_path):
    import gzip
    import json
    from compiler.tests.shared.absorb import scan_shard
    from compiler.frontends.taxast.review_census import scan

    gen = tmp_path / 'gen'
    out = tmp_path / 'out'
    shard = gen / 's00'
    (shard / 'tables').mkdir(parents=True)
    (shard / 'blobs').mkdir()
    (shard / 'blobs' / SHA).write_bytes(TEXT)
    rows = fixture()
    rows[1]['ext']['tax']['seq'] = 0
    (shard / 'tables' / 'node.jsonl').write_text(''.join(json.dumps(r)+'\n' for r in rows))
    stats = dict(id='pt/act', status='imported', tree_id='t', nodes=1, rows=2,
                 provisions=1, eligible=False)
    (shard / 'stats.jsonl').write_text(json.dumps(stats)+'\n')
    entry = dict(shard='s00', files=1, trees=1, digest='d', reload_digest_equal=True,
                 reload_replay_ok=1)
    manifest = dict(entry, commit='c', pin='p', implementation='i', ownership=None,
                    input=dict(run_summary_sha256='sum'))
    (shard / 'manifest.json').write_text(json.dumps(manifest))
    (gen / 'shards.json').write_text(json.dumps([entry]))
    with pytest.raises(ValueError, match='pin'):
        scan(gen, tmp_path / 'wrong', 'x')
    scan(gen, out, 'c')
    report = json.loads((out / 'census.json').read_bytes())
    country = report['countries']['PT']
    assert country['documents'] == 1 and country['eligible'] == 0
    assert report['all'] == report['parsers']['p_generic'] == country
    with gzip.open(out / 'review.jsonl.gz', 'rt') as f:
        record = json.load(f)
    hits, _ = scan_shard(str(shard), 'glc-p7-tax')
    assert record['hits'] == [[h.node_key, h.cls, h.conf, h.blob, h.offset] for h in hits]
    assert record['metrics']['hits'] == len(hits) == country['unadjudicated']
    (gen / 'shards.json').write_text(json.dumps([entry, entry]))
    with pytest.raises(ValueError, match='duplicate'):
        scan(gen, tmp_path / 'repeated', 'c')
