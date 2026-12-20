"""PIN boundary tests with invented records only."""
from compiler.frontends.ee_git.run_bundle import build


def test_source_path_binding():
    files = [('seadused/%s/para-001.md' % act, b'# 1. Title\n') for act in ('demo','other')]
    b,_ = build(files,'test')
    acq = {a['acquisition_id']:a['path'] for a in b.rows('acquisition')}
    by_text = {t['text_sha256']:t['acquisition'] for t in b.rows('text')}
    for tree in b.rows('tree'):
        d = tree['build_spec']['digests']
        assert acq[tree.get('acquisition', by_text[d['text']])] == d['file']


def test_reverse_path_binding():
    files = [('seadused/%s/para-001.md' % act, b'# 1. Title\n') for act in ('other','demo')]
    b,_ = build(files,'test')
    assert len(b.rows('text')) == 1
    acq = {a['acquisition_id']:a['path'] for a in b.rows('acquisition')}
    for tree in b.rows('tree'):
        assert acq[tree['acquisition']] == tree['build_spec']['digests']['file']
