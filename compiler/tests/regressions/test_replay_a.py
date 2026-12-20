"""CLML XML semantics and build identity."""
def test_xml_numeric_refs_not_html():
    from compiler.frontends.clml import adapter, scan
    x = b'<Legislation><Text>a&#149;b&#x95;c&amp;#149;</Text></Legislation>'
    assert adapter.parse(x)[0].strip() == 'a\x95b\x95c&#149;'.encode()
    assert scan.attrs(b' URI="a&#149;b"')['URI'] == 'a\x95b'


def test_p1_build_not_gen1_parser():
    from compiler.frontends.clml import run
    # Gen1 clml-0.1.0 folded TableText into the table. The same bytes must
    # not get the gen1 build id after the structural mapping changes.
    xml = b'<Legislation><Tabular><TableText><P1><Pnumber>1</Pnumber><Text>lead</Text></P1></TableText></Tabular></Legislation>'
    rec = dict(id='uksi/2000/1', version='made', holding='test', path='1.xml', original_url='test')
    out = {}
    tid, st = run.adapter.emit(out, rec, xml, {rec['id']}, run.keys, 'test')
    assert st['provisions']
    r = out['rendition'][0]
    d = out['tree'][0]['build_spec']['digests']
    assert d['parser'] != 'clml-0.1.0'
    spec = {name: d[name] for name in run.keys.BUILD_SPEC_FIELDS}
    args = r['work'], r['expression'], r['rendition_id']
    assert tid == run.keys.tree_key(*args, spec)
    assert tid != run.keys.tree_key(*args, dict(spec, adapter='0'*64))
