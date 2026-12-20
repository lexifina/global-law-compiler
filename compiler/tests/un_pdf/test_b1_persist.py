"""B1 identifiers belong on disk, not only in a secondary mapping."""
import json
import os

import pytest
from glcv import keys
from glcv.bundle import Bundle
from glcv.checks import Index
from compiler.frontends.un_pdf import adapter, b1, extract, run

pytestmark = pytest.mark.skipif(not os.getenv('GLC_IDS'), reason='requires pinned identity core')


def sample():
    tables, attempts = {}, []
    # Equal extracted layers do not imply the same acquisition. Only one has an instant.
    for i in ('1', '2'):
        doc = {'id': 'unts-i-' + i, 'path': i + '.pdf'}
        if i == '1':
            doc['document_source'] = {'retrieved_at_utc': '2026-01-01T00:00:00Z'}
        ex = extract.split(b'ARTICLE 1\nFirst article body.\nARTICLE 2\nSecond article body.\n\f')
        tree, _ = adapter.emit(tables, doc, i.encode(), keys, 'run', ex=ex)
        attempts.append(dict(id=doc['id'], tree_id=tree))
    return run.finish(Bundle({'key_spec': keys.REF_SPEC}, tables, tables.pop('_blobs'))), attempts


def test_bind_without_inventing_a_revision():
    ids = b1._ids(os.environ['GLC_IDS'])
    bundle, attempts = sample()
    b = b1.bind(bundle.tables, bundle.blobs.__getitem__, ids, ids.registry.Registry(), 'run', b1.build_spec())
    assert len(b.tree) == 2
    assert b.tree[attempts[1]['tree_id']]['q'] is None
    a = bundle.rows('acquisition')[0]
    assert b.tree[attempts[0]['tree_id']]['q'] == ids.keys.acquisition_key(
        a['source_sha256'], a['holding'], a['path'], 'retrieved_at', a['retrieved_at'])


def test_persist_links_and_repeat():
    ids = b1._ids(os.environ['GLC_IDS'])
    K = ids.keys
    digests = []
    for _ in range(2):
        bundle, attempts = sample()
        spec = b1.build_spec()
        bound = b1.persist(bundle, attempts, ids, spec)
        # Round trip the JSON rows so no in-memory references can repair broken joins.
        bundle = Bundle(json.loads(json.dumps(bundle.manifest)),
                        json.loads(json.dumps(bundle.tables)), bundle.blobs)
        ix = Index(bundle)
        assert bundle.manifest['key_spec'].startswith('identity/1')
        assert len(bound.node) == len(ix.nodes) > 2
        assert [a['tree_id'] for a in attempts] == [t['tree_id'] for t in bundle.rows('tree')]
        for t, r in zip(bundle.rows('tree'), bundle.rows('rendition'), strict=True):
            assert t['rendition'] == r['rendition_id']
            assert t['tree_id'] == K.tree_key(r['work'], r['expression'], t['rendition'], spec)
            assert t['root_key'] == K.node_key(t['tree_id'], [])
            assert ix.by_key[t['root_key']]['parent_key'] is None
        for n in ix.nodes:
            path, cur = [], n
            while cur['parent_key']:
                path.insert(0, cur['ord'])
                cur = ix.by_key[cur['parent_key']]
            assert n['tree_id'] == cur['tree_id']
            assert n['node_key'] == K.node_key(n['tree_id'], path)
            assert n['content_key'] == K.content_key(ix.own_words(n))
            children = [(c['kind'], c['subtree_key']) for c in ix.children.get(n['node_key'], [])]
            unread = n.get('quality') in ('unread', 'span_only') or n['kind'] in ('formula', 'figure', 'unparsed')
            assert n['subtree_key'] == K.subtree_key(n['content_key'], n['kind'], children, not_read=unread)
        digests.append(bundle.digest())
    assert digests[0] == digests[1]


def test_retain_independent_rerun(tmp_path, monkeypatch):
    import sys
    pdf = tmp_path / 'one.pdf'
    pdf.write_bytes(b'one')
    doc = dict(id='unts-i-1', path=pdf.name, sha256=b1._sha(pdf.read_bytes()))
    metadata = b1._sha(b'metadata')
    frozen = tmp_path / 'frozen.json'
    frozen.write_text(json.dumps(dict(metadata_sha256=metadata, ids=[[doc['id'], doc['path'], doc['sha256']]])))
    monkeypatch.setattr(run, 'rows', lambda: ({doc['id']: doc}, metadata))
    monkeypatch.setattr(adapter, 'READ_ROOT', str(tmp_path))
    calls = []

    def layer(path):
        calls.append(path)
        return extract.split(b'ARTICLE 1\nFirst article body.\nARTICLE 2\nSecond article body.\n\f')

    monkeypatch.setattr(extract, 'extract', layer)
    monkeypatch.setattr(b1, '_planted', lambda *args: {})
    monkeypatch.setattr(sys, 'argv', ['b1', '--out', str(tmp_path), '--workers', '1', '--frozen', str(frozen)])
    b1.main()
    assert calls == [str(pdf)] * 3  # eligibility layer check before the draw, then two independent builds
    receipt = json.loads((tmp_path / 'bundle.json').read_text())
    primary = tmp_path / 'trees'
    repeat = tmp_path / '_rerun' / 'trees'
    assert receipt['rerun']['path'] == str(repeat)
    a, b = Bundle.load(primary), Bundle.load(repeat)
    assert a.digest() == b.digest() == receipt['rerun']['digest'] == receipt['trees']['digest']
    K = b1._ids(os.environ['GLC_IDS']).keys
    for built in (a, b):
        assert built.manifest['commit'] == receipt['commit']
        assert built.manifest['branch'] == receipt['branch']
        tree, = built.rows('tree')
        assert tree['root_key'] == K.node_key(tree['tree_id'], [])
        assert built.blobs[doc['sha256']] == pdf.read_bytes()
    for path in primary.rglob('*'):
        if path.is_file() and path.name != 'stats.jsonl':
            assert not path.samefile(repeat / path.relative_to(primary))
    (repeat / 'tables/tree.jsonl').write_text('')
    assert Bundle.load(repeat).digest() != Bundle.load(primary).digest()


def test_expression_excludes_interleaved_language_and_keeps_continuation():
    ids = b1._ids(os.environ['GLC_IDS'])
    en = 'The parties shall apply this agreement from the first day of the year.\n'
    cont = 'The parties shall also act in good faith.\n'
    for suffix in ('', ' aux autres États'):
        fr = 'Les parties appliquent cet accord à compter du premier jour de l’année' + suffix + '.\n'
        pages = ['Article 1\n' + en + 'Article 2\n' + en,
                 'Article premier\n' + fr + 'Article 2\n' + fr,
                 cont + 'Article 3\n' + en + 'Article 4\n' + en,
                 'Article 3\n' + fr + 'Article 4\n' + fr]
        ex = extract.split(('\f'.join(pages) + '\f').encode())
        tables = {}
        adapter.emit(tables, dict(id='unts-i-1', path='1.pdf'), b'1', keys, 'run', ex=ex)
        bundle = run.finish(Bundle({'key_spec': keys.REF_SPEC}, tables, tables.pop('_blobs')))
        b = b1.bind(bundle.tables, bundle.blobs.__getitem__, ids, ids.registry.Registry(), 'run', b1.build_spec())
        art, = [n for n in bundle.rows('node') if n.get('label_raw') == 'Article 2' and len(n['segments']) == 2]
        assert b.node[art['node_key']]['e'] == ids.keys.pexpr_key(en + cont)
