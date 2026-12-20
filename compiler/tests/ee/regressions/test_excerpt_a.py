"""Other-version evidence must agree with both URL and PIN."""
from compiler.frontends.ee_git.ownership import Partition


def test_excerpt_contradiction():
    for vid in ['123456788', '123456789']:
        ex = dict(index_unit='ee', index_act_id='seadused/tums', tree_kind='excerpt',
                  act='ee_tums_para-1_gl_20250101', upstream_file='example',
                  official_url='https://www.riigiteataja.ee/akt/123456788',
                  version_relation=f'other_version:{vid}(index 123456789)',
                  version_certainty='certain', versions=[{'version_id':vid}])
        part = Partition([ex], {'tums':'123456789'}, 'a'*64, 'fixture')
        actual = part('seadused/tums/para-001.md', b'example')[0]
        assert actual == ('emit' if vid == '123456788' else 'quarantine'), (vid, actual)
