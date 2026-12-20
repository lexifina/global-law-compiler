"""PIN boundary tests with invented records only."""
from compiler.frontends.ee_git.run_bundle import build


def test_collision_permutation():
    files = [('seadused/demo/para-%03d.md' % i, ('# § 1. Title\n\n%d\n' % i).encode()) for i in (1,2)]
    def mapping(rows):
        b,_ = build(rows,'test')
        paths = {t['tree_id']:t['build_spec']['digests']['file'] for t in b.rows('tree')}
        return {paths[n['tree_id']]:n.get('provision_key') for n in b.rows('node') if n['kind']=='provision'}
    assert mapping(files) == mapping(files[::-1])


def test_collision_insertion():
    files = [('seadused/demo/para-%03d.md' % i, ('# § 1. Title\n\n%d\n' % i).encode()) for i in (1,2,3)]
    for rows in (files[:2], files[::-1], files[1:]+files[:1]):
        b,_ = build(rows + [('seadused/demo/para-004.md', '# § 4. OK\n'.encode())], 'test')
        prov = [n for n in b.rows('node') if n['kind']=='provision']
        assert prov[-1].get('provision_key') and len(prov)==len(rows)+1
        for n in prov[:-1]:
            assert 'provision_key' not in n
            assert n['ext']['identity_pending'] == 'address_collision'
