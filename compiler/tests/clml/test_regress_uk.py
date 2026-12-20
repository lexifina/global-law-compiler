"""UK CLML regressions (tester cases for FLAG-10102, 10119, 10122..10125, plus encoding controls)."""
import os, sys
import pytest
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))


def test_mixed_order():
    from compiler.frontends.clml.scan import scan, el_text
    data = b"<Text>before <Emphasis>not</Emphasis> after</Text>"
    elements, spans = scan(data)
    index = {}
    for t in spans:
        index.setdefault(t[2], []).append(t)
    assert el_text(data, elements, index, 0) == "before not after"


@pytest.mark.parametrize('key', ['Ref', 'Start', 'End'])
def test_clml_error_attr(key):
    from compiler.frontends.clml.scan import scan
    for attrs in [f'err:{key}="missing" {key}="target"', f'{key}="target" err:{key}="missing"']:
        e = scan(f'<Section xmlns:err="http://www.legislation.gov.uk/namespaces/error" {attrs}/>'.encode())[0][0]
        assert e.attrs.get(key) == 'target'
        assert 'missing' in e.attrs.values()


def test_bom_and_encoding():
    from compiler.frontends.clml.scan import scan, ScanError
    from compiler.frontends.clml import adapter
    A = adapter.parse(b'\xef\xbb\xbf<Legislation><Text>a</Text></Legislation>')[0]
    assert A.strip() == b'a'
    with pytest.raises(ScanError):
        scan(b'<Legislation><Text>\xff</Text></Legislation>')
    A = adapter.parse('<Legislation><Text>x\ufffdy</Text></Legislation>'.encode())[0]
    assert '\ufffd' in A.decode()


def _uk_emit(xml, held=('uksi/2000/1',)):
    from compiler.frontends.clml import run
    out = {}
    rec = dict(id='uksi/2000/1', version='made', holding='held', path='1.xml',
               original_url='https://www.legislation.gov.uk/uksi/2000/1')
    run.adapter.emit(out, rec, xml, set(held), run.keys, 'test')
    return out


def _ix(out):
    from glcv.checks import Index
    from glcv.bundle import Bundle
    return Index(Bundle({}, out, out.pop('_blobs')))


def test_uk_editorial_count():
    out = _uk_emit(b'<Legislation NumberOfProvisions="1"><ExplanatoryNotes><P1group><P1><Pnumber>1</Pnumber>'
                   b'<Text>Note</Text></P1></P1group></ExplanatoryNotes></Legislation>')
    from glcv.checks import c03_counts, c02_content_model
    ix = _ix(out)
    assert c03_counts(ix)['ok']
    assert c02_content_model(ix)['ok']
    ed = [n for n in out['node'] if n['kind'] == 'editorial']
    assert ed and all(n['ext']['editorial_by'] == 'publisher' for n in ed)
    p = [n for n in out['node'] if n['kind'] == 'provision']
    assert p[0]['ext']['normative'] is False and 'provision_key' not in p[0]
    assert 'provision_candidate' not in p[0]['ext']
    assert p[0].get('label_raw') == '1'


def test_uk_editorial_negative():
    """A P1 outside the notes stays enacted words: no editorial marks."""
    out = _uk_emit(b'<Legislation NumberOfProvisions="1"><Body><P1><Pnumber>1</Pnumber>'
                   b'<P1para><Text>Rule</Text></P1para></P1></Body></Legislation>')
    assert not any(n['kind'] == 'editorial' for n in out['node'])
    p = [n for n in out['node'] if n['kind'] == 'provision'][0]
    assert 'editorial_by' not in p.get('ext', {}) and p['ext']['provision_candidate'].startswith('uk:')
    assert 'provision_key' not in p and p['ext']['identity_pending'] == 'no_resolver'


@pytest.mark.skipif(not os.path.exists('/data/lint/nat2/index/gb-uk-publisher-originals/levels.parquet'),
                    reason='needs the held index')
def test_uk_index_balance():
    from compiler.frontends.clml import run
    from glcv.checks import c08_index, Index
    b, _ = run.build(['uksi/2003/1702'], run.manifest(), run.index_acts(), 'test')
    assert c08_index(Index(b))['ok']


def test_uk_index_shortfall_stays():
    """A real shortfall (tree below the numbered units) is not explained away."""
    from compiler.frontends.clml import run
    d = {"legacy": 4, "numbered": {"reg:1", "reg:2", "reg:3"}, "other": {"pre": 1}, "repeats": 0}
    assert 'explanation' in run.index_row('x/1', d, 3)
    assert 'explanation' not in run.index_row('x/1', d, 2)


@pytest.mark.parametrize('prefix', ['https://notlegislation.gov.uk', 'https://example.invalid/legislation.gov.uk',
                                    'https://legislation.gov.uk.example.invalid', 'ftp://www.legislation.gov.uk',
                                    'https://www.legislation.gov.uk/x'])
def test_uk_target_authority(prefix):
    out = _uk_emit(('<Legislation><Citation URI="' + prefix + '/id/uksi/2000/1">see</Citation></Legislation>').encode())
    rows = out.get('reference', [])
    assert len(rows) == 1 and rows[0]['resolution'] != 'resolved'


@pytest.mark.parametrize('prefix', ['http://www.legislation.gov.uk', 'https://legislation.gov.uk'])
def test_uk_target_positive(prefix):
    out = _uk_emit(('<Legislation><Citation URI="' + prefix + '/id/uksi/2000/1/regulation/2">see</Citation>'
                    '</Legislation>').encode())
    r = out['reference'][0]
    assert r['resolution'] == 'resolved' and r['target_instrument'] == 'w:gb/uksi/2000/1'
    assert r['uri'] == prefix + '/id/uksi/2000/1/regulation/2'
    assert 'target_path' not in r  # a URI tail is evidence, not a canonical address path (FLAG-10144)


@pytest.mark.parametrize('xml,res', [(b'<InternalLink Ref="s1">section one</InternalLink>', 'not_found'),
                                     (b'<Citation URI="urn:unmapped">Act</Citation>', 'ambiguous'),
                                     (b'<Citation>Act</Citation>', 'ambiguous'),
                                     (b'<P1 id="s1"><InternalLink Ref="s1">this</InternalLink></P1>', 'self'),
                                     (b'<Citation URI="http://www.legislation.gov.uk/id/ukpga/1900/9">A</Citation>',
                                      'not_held'),
                                     (b'<Citation URI="http://www.legislation.gov.uk/european/directive/2001/1">'
                                      b'D</Citation>', 'not_held')])
def test_uk_target_missing(xml, res):
    from glcv.checks import c05_references
    out = _uk_emit(b'<Legislation>' + xml + b'</Legislation>')
    rows = out.get('reference', [])
    assert len(rows) == 1 and rows[0]['resolution'] == res
    assert c05_references(_ix(out))['ok']


TREATY = (b'<Legislation xmlns="http://www.legislation.gov.uk/namespaces/legislation" NumberOfProvisions="2">'
          b'<Secondary><Body><P1 id="article-1"><Pnumber>1</Pnumber><P1para><Text>Citation.</Text></P1para></P1>'
          b'<P1 id="article-2"><Pnumber>2</Pnumber><P1para><Text>Declared.</Text></P1para></P1></Body>'
          b'<Schedules><Schedule><Number>SCHEDULE</Number><ScheduleBody>'
          b'<Pblock><Number>ARTICLE I</Number><P><Text>Paragraph 1 is replaced.</Text></P></Pblock>'
          b'<Pblock><Title>Article II</Title><P><Text>Entry into force.</Text></P></Pblock>'
          b'<Pblock><Title>Interpretation</Title><P><Text>Not an article.</Text></P></Pblock>'
          b'<P><Text>x</Text><BlockAmendment><Pblock><Title>Article 9</Title><P><Text>quoted</Text></P></Pblock>'
          b'</BlockAmendment></P></ScheduleBody></Schedule></Schedules></Secondary></Legislation>')


def test_uk_treaty_articles_counted():
    """Scheduled treaty articles are Article cross-headings, outside quoted text only (uksi/1996/730 shape)."""
    from compiler.frontends.clml import adapter
    A, root, els, ext, texts, rng = adapter.parse(TREATY)
    assert adapter.article_divisions(els, ext, A) == 2


def test_uk_treaty_articles_explain_only_with_evidence():
    """The legacy index numbers treaty articles as art:i..; explained only when the file shows as many
    Article cross-headings as the shortfall (negative control: one fewer stays a loss)."""
    from compiler.frontends.clml import run
    d = {"legacy": 5, "numbered": {"art:1", "art:2", "art:i", "art:ii"}, "other": {"pre": 1}, "repeats": 0}
    r = run.index_row('x/1', d, 2, 2)
    assert 'explanation' in r and r['crosswalk']['article_cross_headings'] == 2
    assert 'explanation' not in run.index_row('x/1', d, 2, 1)
    assert 'explanation' not in run.index_row('x/1', d, 2, 0)


# ---- full-corpus run gen1 (506c204): 8 files with P1 inside a table's lead-in text, 18 unmapped elements ----

@pytest.mark.parametrize('authority', ['www.legislation.gov.uk:bad', 'www.legislation.gov.uk:99999',
                                       'legislation.gov.uk:80', '@www.legislation.gov.uk',
                                       'u:p@www.legislation.gov.uk', 'WWW.LEGISLATION.GOV.UK'])
def test_uk_uri_authority_whole(authority):
    from compiler.frontends.clml.adapter import parse_uri
    r = parse_uri('https://' + authority + '/id/uksi/2001/4')
    if authority.startswith('WWW'):
        assert r == ('id', 'uksi/2001/4', '')
    else:
        assert r == (None, None, None)


def test_uk_bad_port_kept_as_ambiguous():
    out = _uk_emit(b'<Legislation NumberOfProvisions="1"><Body><P1><Pnumber>1</Pnumber><P1para><Text>See '
                   b'<Citation URI="http://www.legislation.gov.uk:bad/id/uksi/2000/1">the Order</Citation>'
                   b'</Text></P1para></P1></Body></Legislation>')
    r = out['reference']
    assert len(r) == 1 and r[0]['resolution'] == 'ambiguous'


TAB = (b'<Legislation NumberOfProvisions="3"><Body><P1><Pnumber>1</Pnumber><P1para><Text>Rule</Text></P1para></P1>'
       b'<P1><Pnumber>2</Pnumber><P1para><BlockAmendment><Tabular><Number>TABLE 1</Number><TableText>'
       b'<P1><Pnumber>1</Pnumber><P1para><Text>This table applies.</Text></P1para></P1></TableText>'
       b'<table><tbody><tr><td>a</td><td>b</td></tr></tbody></table></Tabular></BlockAmendment></P1para></P1>'
       b'</Body></Legislation>')


def test_uk_tabletext_units_counted():
    from glcv.checks import c02_content_model, c03_counts
    out = _uk_emit(TAB)
    ix = _ix(out)
    assert c02_content_model(ix)['ok'] and c03_counts(ix)['ok']
    k = {n['node_key']: n for n in out['node']}
    p = [n for n in out['node'] if n['kind'] == 'provision']
    assert len(p) == 3
    inner = p[2]
    assert k[inner["parent_key"]]['kind'] == 'division'
    t = [n for n in out['node'] if n['kind'] == 'table']
    assert len(t) == 1 and k[t[0]["parent_key"]]['kind'] == 'division'


def test_uk_tabletext_plain_stays_note():
    """Negative: lead-in text without numbered units stays a note of the table."""
    out = _uk_emit(b'<Legislation NumberOfProvisions="0"><Body><Tabular><TableText><Para><Text>Lead in</Text>'
                   b'</Para></TableText><table><tbody><tr><td>a</td></tr></tbody></table></Tabular></Body>'
                   b'</Legislation>')
    from glcv.checks import c02_content_model
    assert c02_content_model(_ix(out))['ok']
    assert not any(n['kind'] == 'division' for n in out['node'])
    assert any(n['kind'] == 'note' for n in out['node']) and any(n['kind'] == 'table' for n in out['node'])


def test_uk_keylist_and_brace_group():
    xml = (b'<Legislation NumberOfProvisions="1"><Body><P1><Pnumber>1</Pnumber><P1para><Text>where</Text>'
           b'<KeyList Separator="="><KeyListItem><Key>A</Key><ListItem><Para><Text>the amount</Text></Para>'
           b'</ListItem></KeyListItem></KeyList><DecoratedGroup Decoration="}"><GroupItem><Para><Text>x</Text>'
           b'</Para></GroupItem><GroupItemRef Ref="t1"/></DecoratedGroup></P1para></P1></Body></Legislation>')
    out = _uk_emit(xml)
    from glcv.checks import c02_content_model, c03_counts
    ix = _ix(out)
    assert c02_content_model(ix)['ok'] and c03_counts(ix)['ok']
    assert not any(n['kind'] == 'unparsed' for n in out['node'])
    pt = [n for n in out['node'] if n['kind'] == 'point']
    assert len(pt) == 1 and pt[0].get('label_raw') == 'A'


# ---- FLAG-10138: legacy numbered units that the file holds as non-P1 constructs (uksi/2012/344 shape) ----

SCHREF = (b'<Legislation xmlns="http://www.legislation.gov.uk/namespaces/legislation" NumberOfProvisions="2">'
          b'<Secondary><Body><P1 id="article-1"><Pnumber>1</Pnumber><P1para><Text>Citation.</Text></P1para></P1>'
          b'<P1 id="article-2"><Pnumber>2</Pnumber><P1para><Text>Amendment.</Text></P1para></P1></Body>'
          b'<Schedules><Schedule><Number>SCHEDULE</Number><Reference>Article 11</Reference><ScheduleBody>'
          b'<P><Text>x</Text><BlockAmendment><P1group><Title>t</Title><P1><Pnumber>7</Pnumber>'
          b'<P1para><Text>quoted</Text></P1para></P1></P1group></BlockAmendment></P></ScheduleBody></Schedule>'
          b'</Schedules></Secondary></Legislation>')


def _desig(xml):
    from compiler.frontends.clml import adapter
    A, root, els, ext, texts, rng = adapter.parse(xml)
    return adapter.designations(els, ext, A)


def test_uk_designations_quoted_p1_not_counted():
    p1, found = _desig(SCHREF)
    assert p1 == {"1", "2"}
    assert ("*", "7") in found and "quoted text" in found[("*", "7")]
    assert found[("article", "11")].startswith("Reference in ")


def test_uk_unit_basis_explains_schedule_reference():
    from compiler.frontends.clml import run
    d = {"legacy": 3, "numbered": {"art:1", "art:2", "art:11"}, "other": {}, "repeats": 0}
    r = run.index_row("uksi/2012/344", d, 2, 0, _desig(SCHREF))
    assert list(r["crosswalk"]["unit_basis"]) == ["art:11"]
    assert r["crosswalk"]["unit_basis"]["art:11"].startswith("Reference")
    assert "explanation" in r and "art:11 = Reference" in r["explanation"]


def test_uk_unit_basis_negative_controls():
    from compiler.frontends.clml import run
    desig = _desig(SCHREF)
    # a unit the file shows nowhere: the shortfall stays unexplained
    d = {"legacy": 3, "numbered": {"art:1", "art:2", "art:12"}, "other": {}, "repeats": 0}
    r = run.index_row("x/1", d, 2, 0, desig)
    assert r["crosswalk"]["unit_basis"]["art:12"] is None and "explanation" not in r
    # more units matched to P1 numbers than the tree holds provisions: stays unexplained
    d = {"legacy": 3, "numbered": {"art:1", "art:2", "art:11"}, "other": {}, "repeats": 0}
    assert "explanation" not in run.index_row("x/1", d, 1, 0, desig)
    # no designations given (older callers): no explanation
    assert "explanation" not in run.index_row("x/1", d, 2, 0, None)


def test_uk_emit_stats_json_safe():
    import json
    from compiler.frontends.clml import run
    out = {}
    rec = dict(id="uksi/2012/344", version="made", holding="test", path="1.xml", original_url="test")
    tid, st = run.adapter.emit(out, rec, SCHREF, {rec["id"]}, run.keys, "test")
    assert "_designations" in st
    st.pop("_designations")
    json.dumps(st)


# ---- FLAG-10139: XML references, not HTML entity correction ----

def test_uk_xml_refs_exact():
    from compiler.frontends.clml import adapter, scan
    x = b'<Legislation><Text>a&#149;b&#x95;c&amp;#149;&lt;&apos;&#9;&#x1F600;</Text></Legislation>'
    assert adapter.parse(x)[0].strip().decode() == "a\x95b\x95c&#149;<'\t\U0001F600"
    assert scan.attrs(b' URI="a&#149;b&amp;c&#x2022;"')["URI"] == "a\x95b&c\u2022"
    # an HTML-only entity name is not an XML predefined reference: kept as written
    assert scan.attrs(b' T="&bull;"')["T"] == "&bull;"
    # CDATA is literal
    assert adapter.parse(b"<Legislation><Text><![CDATA[&#149;]]></Text></Legislation>")[0].strip() == b"&#149;"


# ---- FLAG-10140: the tree id is bound to the exact implementation ----

def test_uk_tree_id_binds_implementation():
    """identity/1 (compiler.ids.keys, pinned): t: = tree_key(work, expression, m: rendition, four digests);
    a change in any of the four digests is a new tree key; root node key has the empty path."""
    import re as _re
    from compiler.frontends.clml import run, adapter
    from compiler.ids import keys as K
    assert _re.fullmatch(r"[0-9a-f]{64}", adapter.IMPL)
    xml = b"<Legislation><Body><P1><Pnumber>1</Pnumber><P1para><Text>a</Text></P1para></P1></Body></Legislation>"
    rec = dict(id="uksi/2000/1", version="made", holding="test", path="1.xml", original_url="test", commit="c0")
    out = {}
    tid, st = run.adapter.emit(out, rec, xml, {rec["id"]}, run.keys, "test")
    r, t, a = out["rendition"][0], out["tree"][0], out["acquisition"][0]
    spec = adapter.build_spec()
    assert set(spec) == {"schema", "adapter", "rules", "labels"}
    assert t["build_spec"]["digests"]["implementation"] == adapter.IMPL
    assert {k: t["build_spec"]["digests"][k] for k in spec} == spec
    assert r["components"] == [[r["text"], adapter.RECIPE], [a["source_sha256"], adapter.MARKUP]]
    # FLAG-70135: the expression is the instrument version, x:gb/<id>/<version>
    assert r["expression"] == "x:gb/uksi/2000/1/made"
    assert r["rendition_id"] == K.rendition_key(r["expression"], "publisher_structured", [tuple(c) for c in r["components"]])
    assert tid == K.tree_key(r["work"], r["expression"], r["rendition_id"], spec)
    assert a["acquisition_id"] == K.acquisition_key(a["source_sha256"], "test", "1.xml", "commit", "c0")
    for f in spec:
        assert tid != K.tree_key(r["work"], r["expression"], r["rendition_id"], dict(spec, **{f: "0" * 64}))
    nodes = {n["node_key"]: n for n in out["node"]}
    assert t["root_key"] == K.node_key(tid, [])
    kids = [n for n in out["node"] if n["parent_key"] == t["root_key"]]
    assert kids and all(n["node_key"] == K.node_key(tid, [n["ord"]]) for n in kids)
    for n in out["node"]:          # every node key recomputes from its ord path below the root
        path, cur = [], n
        while cur["parent_key"] is not None:
            path.append(cur["ord"]); cur = nodes[cur["parent_key"]]
        assert n["node_key"] == K.node_key(tid, list(reversed(path)))


def test_uk_subtree_keys_identity_core():
    """subtree_key(content, kind, [(child kind, child subtree)], not_read) from compiler.ids.keys."""
    from compiler.frontends.clml import run
    from compiler.ids import keys as K
    from glcv.bundle import Bundle
    xml = b"<Legislation><Body><P1><Pnumber>1</Pnumber><P1para><Text>a</Text></P1para></P1></Body></Legislation>"
    rec = dict(id="uksi/2000/1", version="made", holding="test", path="1.xml", original_url="test", commit="c0")
    out = {}
    run.adapter.emit(out, rec, xml, {rec["id"]}, run.keys, "test")
    blobs = out.pop("_blobs")
    b = run.finish(Bundle(manifest={"key_spec": run.KEY_SPEC}, tables=out, blobs=blobs))
    assert run.KEY_SPEC.startswith("identity/1@")
    ns = b.rows("node")
    by = {n["node_key"]: n for n in ns}
    for n in ns:
        ch = sorted((c for c in ns if c["parent_key"] == n["node_key"]), key=lambda c: c["ord"])
        unread = n.get("quality") in ("unread", "span_only") or n["kind"] in ("formula", "figure", "unparsed")
        assert n["subtree_key"] == K.subtree_key(n["content_key"], n["kind"],
                                                 [(c["kind"], c["subtree_key"]) for c in ch], not_read=unread)
        assert n["content_key"].startswith("c:") and n["subtree_key"].startswith("b:")


def test_uk_provision_candidate_pending():
    """FLAG-70134: the parser mints no provision key; a repeated address marks its whole group."""
    out = _uk_emit(b'<Legislation NumberOfProvisions="2"><Body><P1><Pnumber>1</Pnumber>'
                   b'<P1para><Text>A</Text></P1para></P1><P1><Pnumber>1</Pnumber>'
                   b'<P1para><Text>B</Text></P1para></P1></Body></Legislation>')
    assert not any('provision_key' in n for n in out['node'])
    p = [n for n in out['node'] if n['kind'] == 'provision']
    assert len(p) == 2 and len({n['ext']['provision_candidate'] for n in p}) == 2
    assert all(n['ext']['identity_pending'] == 'address_collision' for n in p)
