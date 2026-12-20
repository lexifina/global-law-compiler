"""Contested inputs must not be emitted on weak or contradictory evidence."""
from hashlib import sha256
from compiler.frontends.ee_git.run_bundle import ownership

PIN = '123456789'
PATH = 'seadused/tums/para-001.md'
DATA = b'fixture\r\n'


def route(relation='same_version', vid=PIN, excerpt=False, pin=PIN):
    w = dict(index_unit='ee', index_act_id='seadused/tums', tree_kind='whole_act',
             upstream_file='whole', versions=[{'version_id':vid}], version_relation=relation)
    ex = dict(w, act='ee_tums_para-1_gl_20250101', tree_kind='excerpt', upstream_file='excerpt',
              official_url='https://www.riigiteataja.ee/akt/'+PIN)
    p = ownership.Partition(([w] if relation else [])+([ex] if excerpt else []),
                            {'tums':pin}, 'a'*64, 'fixture', {'excerpt':sha256(b'fixture\n').hexdigest()})
    return p(PATH, DATA)[0]


def test_whole_held_despite_excerpt_format():
    assert route(excerpt=True) != 'emit'


def test_missing_version_is_not_a_match():
    assert route(vid=None,pin=None) in ('held','quarantine')


def test_conflicting_other_version():
    assert route('other_version') in ('held','quarantine')


def test_distinct_version():
    assert route('other_version','123456788') == 'emit'
