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
