"""Segment roles (table 2) and acquisition commit (table 31), checked with the harness's own checks."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

LIST = (b'<Legislation NumberOfProvisions="1"><Body><P1><Pnumber>1</Pnumber><P1para>'
        b'<Text>The Minister may</Text><P2><Pnumber>a</Pnumber><P2para><Text>make rules;</Text></P2para></P2>'
        b'<P2><Pnumber>b</Pnumber><P2para><Text>issue notices,</Text></P2para></P2>'
        b'<Text>after consulting the board.</Text></P1para></P1></Body></Legislation>')
PLAIN = (b'<Legislation NumberOfProvisions="1"><Body><P1><Pnumber>1</Pnumber><P1para>'
         b'<P2><Pnumber>a</Pnumber><P2para><Text>make rules;</Text></P2para></P2>'
         b'</P1para></P1></Body></Legislation>')


def _emit(xml, **extra):
    from compiler.frontends.clml import run
    out = {}
    rec = dict(id='uksi/2000/1', version='made', holding='held', path='1.xml',
               original_url='https://www.legislation.gov.uk/uksi/2000/1', **extra)
    run.adapter.emit(out, rec, xml, {'uksi/2000/1'}, run.keys, 'test')
    return out


def _ix(out):
    from glcv.checks import Index
    from glcv.bundle import Bundle
    return Index(Bundle({}, out, out.pop('_blobs')))


def _roles(out):
    return [(n['kind'], [s[3] for s in n['segments']]) for n in out['node'] if any(s[3] for s in n['segments'])]


def test_roles_lead_in_and_closing():
    from glcv.checks import c02_roles, c03_replay, c03_inside_parent, c03_spans, c02_enums
    out = _emit(LIST)
    roles = _roles(out)
    assert roles and all(set(r) <= {'lead_in', 'between', 'closing'} for _, r in roles)
    flat = [x for _, r in roles for x in r]
    assert 'lead_in' in flat and 'closing' in flat
    A = out['_blobs'][out['text'][0]['text_sha256']]
    words = {s[3]: A[s[1]:s[2]].decode().strip() for n in out['node'] for s in n['segments'] if s[3]}
    assert 'The Minister may' in words['lead_in'] and 'after consulting' in words['closing']
    ix = _ix(out)
    for c in (c02_roles, c03_replay, c03_inside_parent, c03_spans, c02_enums):
        r = c(ix)
        assert r['ok'], (r['check'], r['examples'][:2])


def test_roles_absent_without_own_words():
    """A node whose words all lie in its children keeps one plain segment (no role)."""
    from glcv.checks import c02_roles
    out = _emit(PLAIN)
    assert all(len(n['segments']) == 1 and n['segments'][0][3] is None for n in out['node']
               if n['kind'] in ('provision', 'paragraph'))
    assert c02_roles(_ix(out))['ok']


def test_acquisition_commit():
    from compiler.frontends.clml import run
    from glcv.checks import c01_acquisition
    out = _emit(PLAIN, commit=run.COMMIT, retrieved_at=None)
    a = out['acquisition'][0]
    assert a['commit'] == run.COMMIT and len(run.COMMIT) == 40
    assert c01_acquisition(_ix(out))['ok']


def test_acquisition_without_commit_or_time_fails():
    """Negative control: a fetched file with neither commit, release nor retrieval time is reported."""
    from glcv.checks import c01_acquisition
    out = _emit(PLAIN, retrieved_at=None)
    assert out['acquisition'][0]['commit'] is None
    assert not c01_acquisition(_ix(out))['ok']
