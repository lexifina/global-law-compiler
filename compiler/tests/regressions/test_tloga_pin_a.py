"""PIN boundary tests with invented records only."""
from compiler.frontends.ee_git.run_bundle import build


def test_collision_permutation():
    files = [('seadused/demo/para-%03d.md' % i, ('# § 1. Title\n\n%d\n' % i).encode()) for i in (1,2)]
    def mapping(rows):
        b,_ = build(rows,'test')
        paths = {t['tree_id']:t['build_spec']['digests']['file'] for t in b.rows('tree')}
        return {paths[n['tree_id']]:n.get('provision_key') for n in b.rows('node') if n['kind']=='provision'}
    assert mapping(files) == mapping(files[::-1])


def test_source_path_binding():
    files = [('seadused/%s/para-001.md' % act, b'# 1. Title\n') for act in ('demo','other')]
    b,_ = build(files,'test')
    acq = {a['acquisition_id']:a['path'] for a in b.rows('acquisition')}
    by_text = {t['text_sha256']:t['acquisition'] for t in b.rows('text')}
    for tree in b.rows('tree'):
        d = tree['build_spec']['digests']
        assert acq[tree.get('acquisition', by_text[d['text']])] == d['file']


def test_pending_tax_ownership():
    b,_ = build([('seadused/demo/para-001.md',b'# 1. Title\n'),
                 ('seadused/tums/para-004.md',b'# 1. Fixture\n')], 'test')
    assert {n['ext']['act'] for n in b.rows('node') if n['kind']=='instrument'} == {'demo'}


def test_three_way_and_unrelated_key():
    from itertools import permutations
    other = ("seadused/demo/para-004.md", "# § 2. Control\n".encode())
    files = [("seadused/demo/para-%03d.md" % i, ("# § 1. Title\n\n%d\n" % i).encode()) for i in (1,2,3)]
    def rows(inputs):
        bundle,_ = build(inputs, "test")
        paths = {t["tree_id"]: t["build_spec"]["digests"]["file"] for t in bundle.rows("tree")}
        return {paths[n["tree_id"]]:n for n in bundle.rows("node") if n["kind"] == "provision"}
    key = rows([other])[other[0]]["provision_key"]
    assert key
    for group in permutations(files + [other]):
        m = rows(list(group))
        assert m[other[0]]["provision_key"] == key
        for path,_ in files:
            assert not m[path].get("provision_key")
            assert m[path]["ext"]["identity_pending"] == "address_collision"
