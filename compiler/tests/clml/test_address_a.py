"""Publisher anchors must not be serialized as canonical address paths."""
import re
from compiler.frontends.clml import run


def test_internal_path():
    xml = (b'<Legislation><P1 id="section-7"><Pnumber>7</Pnumber>'
           b'<Text>See <InternalLink Ref="section-7">section 7</InternalLink>.</Text>'
           b'</P1></Legislation>')
    rec = dict(id='ukla/2025/1', version='enacted', holding='test', path='1.xml', original_url='test')
    out = {}
    run.adapter.emit(out, rec, xml, {rec['id']}, run.keys, 'test')
    link, = out['reference']
    assert link['ref'] == 'section-7'
    if link.get('target_path'):
        assert re.fullmatch(r'#[a-z][a-z0-9_]*:[^/#;@\s]+(/[a-z][a-z0-9_]*:[^/#;@\s]+)*', link['target_path'])


def test_held_uri_tail():
    uri = 'https://www.legislation.gov.uk/id/ukpga/2024/2/section/7'
    xml = ('<Legislation><P1><Pnumber>1</Pnumber><Text>'
           f'<Citation URI="{uri}">section 7</Citation>'
           '<InternalLink Ref="missing">absent</InternalLink>'
           '</Text></P1></Legislation>').encode()
    rec = dict(id='ukla/2025/1', version='enacted', holding='test', path='1.xml', original_url='test')
    out = {}
    run.adapter.emit(out, rec, xml, {rec['id'], 'ukpga/2024/2'}, run.keys, 'test')
    held, missing = out['reference']
    assert held['uri'] == uri and held['resolution'] == 'resolved'
    assert held['target_instrument'] == run.adapter.work_of('ukpga/2024/2')
    assert missing['resolution'] == 'not_found' and missing['ref'] == 'missing'
    assert 'target_path' not in held and 'target_path' not in missing
