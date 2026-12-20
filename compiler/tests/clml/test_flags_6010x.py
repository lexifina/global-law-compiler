"""FLAG-60102 (title and expression rows), FLAG-60103 (URI forms without /id/), FLAG-70135 (rights, terms,
work-scoped expression, per-table digests). Written before the code."""
import hashlib
from clml.test_regress_uk import _uk_emit

DOC = (b'<Legislation xmlns="http://www.legislation.gov.uk/namespaces/legislation" NumberOfProvisions="1">'
       b'<ukm:Metadata xmlns:dc="http://purl.org/dc/elements/1.1/" '
       b'xmlns:ukm="http://www.legislation.gov.uk/namespaces/metadata">%s</ukm:Metadata>'
       b'<Secondary><Body><P1group><P1><Pnumber>1</Pnumber><P1para><Text>Words.</Text></P1para></P1></P1group>'
       b'</Body></Secondary></Legislation>')


def _text(out):
    return out['_blobs'][out['text'][0]['text_sha256']]


def test_title_expression_row():
    out = _uk_emit(DOC % b'<dc:title>The Example Order 2000</dc:title><dc:language>en</dc:language>')
    (x,) = out['expression']
    assert x['of'] == 'w:gb/uksi/2000/1'
    assert x['lang'] == 'en' and x['ext']['lang_basis'] == 'dc:language'
    assert x['history_kind'] == 'as_enacted' and x['as_at'] is None
    assert x['authentic'] == 'unknown'
    th, s, e = x['title_span']
    assert th == out['text'][0]['text_sha256'] and _text(out)[s:e] == b'The Example Order 2000'
    # the rendition and the tree name this expression, and it is scoped to the work
    assert out['rendition'][0]['expression'] == x['expression_id']
    assert out['tree'][0]['build_spec']['expression'] == x['expression_id']
    assert x['expression_id'].startswith('x:gb/uksi/2000/1/')
    (a,) = out['alias']
    assert a['instrument'] == 'w:gb/uksi/2000/1' and a['alias'] == 'The Example Order 2000'
    assert a['kind'] == 'short_title' and a['lang'] == 'en' and a['evidence'][1:] == [s, e]


def test_no_language_stated_is_undetermined():
    out = _uk_emit(DOC % b'<dc:title>T</dc:title>')
    (x,) = out['expression']
    assert x['lang'] == 'und' and x['ext']['lang_basis'] == 'not_stated'


def test_title_outside_metadata_or_other_namespace_ignored():
    d = DOC % b'<other:title xmlns:other="urn:x">Wrong</other:title>'
    out = _uk_emit(d)
    (x,) = out['expression']
    assert 'title_span' not in x and not out.get('alias')


def test_two_files_two_expressions():
    from compiler.frontends.clml import run
    a, b = {}, {}
    for o, i in ((a, 'uksi/2000/1'), (b, 'uksi/2000/2')):
        rec = dict(id=i, version='made', holding='held', path=i + '.xml',
                   original_url='https://www.legislation.gov.uk/' + i)
        run.adapter.emit(o, rec, DOC % b'<dc:title>T</dc:title>', {i}, run.keys, 'test')
    assert a['expression'][0]['expression_id'] != b['expression'][0]['expression_id']


def test_acquisition_rights_and_terms():
    out = _uk_emit(DOC % b'')
    (q,) = out['acquisition']
    assert q['rights']['hold'] == 'yes' and q['rights']['release_outside'] == 'unknown'
    assert q['terms_ref']['address'] == 'https://www.legislation.gov.uk/help'
    assert q['terms_ref']['licence_address'] ==         'https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/'
    assert len(q['terms_ref']['sha256']) == 64
    assert 'All content is available under the Open Government Licence v3.0' in q['terms_clause']
    assert 'legislation.gov.uk/terms' not in q['licence']


def test_uri_without_id():
    from compiler.frontends.clml.adapter import parse_uri
    assert parse_uri('https://www.legislation.gov.uk/uksi/1990/2628') == ('id', 'uksi/1990/2628', '')
    assert parse_uri('http://www.legislation.gov.uk/uksi/1990/2628/made') == ('id', 'uksi/1990/2628', 'made')
    assert parse_uri('http://www.legislation.gov.uk/id/uksi/1990/2628/regulation/3') == \
        ('id', 'uksi/1990/2628', 'regulation/3')
    assert parse_uri('http://www.legislation.gov.uk/id/ukpga/Vict/44-45/12') == ('id', 'ukpga/Vict/44-45/12', '')
    assert parse_uri('http://www.legislation.gov.uk/ukpga/Geo5/6-7/50/section/1') == \
        ('id', 'ukpga/Geo5/6-7/50', 'section/1')
    assert parse_uri('http://www.legislation.gov.uk/help') == (None, None, None)
    assert parse_uri('http://www.legislation.gov.uk/uksi/1990') == (None, None, None)
    assert parse_uri('http://www.legislation.gov.uk/eur/2016/679') == ('eu', None, None)


def test_bundle_table_digests():
    from compiler.frontends.clml import run
    from glcv.bundle import canon
    man = run.manifest()
    i = sorted(man)[0]
    b, st = run.build([i], man, run.index_acts(), 'test')
    d = b.manifest['table_sha256']
    assert set(d) == set(b.tables)
    for t, rows in b.tables.items():
        h = hashlib.sha256("".join(l + "\n" for l in sorted(canon(r) for r in rows)).encode()).hexdigest()
        assert d[t] == h


# ---- second round (16 Dec): the title on the tree root, publisher anchors mapped to nodes ----------------

def _root(out):
    (t,) = out['tree']
    return next(n for n in out['node'] if n['node_key'] == t['root_key'])


def test_root_carries_title():
    out = _uk_emit(DOC % b'<dc:title>The Example Order 2000</dc:title>')
    assert _root(out)['ext']['title'] == 'The Example Order 2000'
    out = _uk_emit(DOC % b'')
    assert 'title' not in (_root(out).get('ext') or {})


LINKS = (b'<Legislation xmlns="http://www.legislation.gov.uk/namespaces/legislation">'
         b'<Secondary><Body>'
         b'<P1 id="regulation-1"><Pnumber>1</Pnumber><P1para><Text>See %s.</Text></P1para></P1>'
         b'</Body><Schedules><Schedule id="schedule-8"><Number>SCHEDULE 8</Number><ScheduleBody>'
         b'<Part id="schedule-8-part-1"><Number>PART 1</Number>'
         b'<P1 id="schedule-8-part-1-paragraph-3" shortId="schedule-8-paragraph-3"><Pnumber>3</Pnumber>'
         b'<P1para><Text>Three. %s</Text></P1para></P1>'
         b'<P1 id="schedule-8-part-1-paragraph-11" shortId="schedule-8-paragraph-11"><Pnumber>11</Pnumber>'
         b'<P1para><Text>Eleven one.</Text></P1para></P1></Part>'
         b'<Part id="schedule-8-part-2"><Number>PART 2</Number>'
         b'<P1 id="schedule-8-part-2-paragraph-11" shortId="schedule-8-paragraph-11"'
         b' IdURI="http://www.legislation.gov.uk/id/uksi/2000/1/schedule/8/part/2/paragraph/11"><Pnumber>11</Pnumber>'
         b'<P1para><Text>Eleven two.</Text></P1para></P1></Part>'
         b'</ScheduleBody></Schedule></Schedules></Secondary></Legislation>')


def _links(a, b=b''):
    out = _uk_emit(LINKS % (a, b))
    nodes = {n['node_key']: n for n in out['node']}
    return out, nodes, out['reference']


def _text_of(out, n):
    s = min(g[1] for g in n['segments'])
    e = max(g[2] for g in n['segments'])
    return _text(out)[s:e]


def test_anchor_by_id_maps_to_node():
    out, nodes, (r,) = _links(b'<InternalLink Ref="schedule-8-part-1-paragraph-3">paragraph 3</InternalLink>')
    assert r['resolution'] == 'self' and r['target_instrument'] == 'w:gb/uksi/2000/1'
    x = r['ext']
    assert x['anchor'] == 'schedule-8-part-1-paragraph-3' and x['anchor_basis'] == 'id'
    n = nodes[x['target_node']]
    assert n['label_raw'] == '3' and b'Three.' in _text_of(out, n)
    assert x['target_provision_candidate'] == n['ext']['provision_candidate']
    assert 'target_path' not in r


def test_anchor_unique_short_id_is_self():
    out, nodes, (r,) = _links(b'<InternalLink Ref="schedule-8-paragraph-3">paragraph 3</InternalLink>')
    assert r['resolution'] == 'self' and r['ext']['anchor_basis'] == 'shortId'
    assert nodes[r['ext']['target_node']]['label_raw'] == '3'


def test_anchor_short_id_several_from_outside_lists_candidates():
    out, nodes, (r,) = _links(b'<InternalLink Ref="schedule-8-paragraph-11">paragraph 11</InternalLink>')
    # the anchor names a place in this instrument: self, but no single node is chosen
    assert r['resolution'] == 'self' and r['target_instrument'] == 'w:gb/uksi/2000/1'
    x = r['ext']
    assert x['anchor_basis'] == 'shortId_several' and 'target_node' not in x
    assert len(x['anchor_candidates']) == 2
    assert {nodes[k]['label_raw'] for k in x['anchor_candidates']} == {'11'}


def test_anchor_short_id_several_same_part_chosen():
    out, nodes, (r,) = _links(b'x', b'<InternalLink Ref="schedule-8-paragraph-11">paragraph 11</InternalLink>')
    x = r['ext']
    assert r['resolution'] == 'self' and x['anchor_basis'] == 'shortId_nearest'
    assert b'Eleven one.' in _text_of(out, nodes[x['target_node']]) and len(x['anchor_candidates']) == 2


def test_anchor_missing_still_not_found():
    out, nodes, (r,) = _links(b'<InternalLink Ref="schedule-9">Schedule 9</InternalLink>')
    assert r['resolution'] == 'not_found' and 'target_node' not in (r.get('ext') or {})


def test_self_uri_tail_maps_to_node():
    u = b'http://www.legislation.gov.uk/id/uksi/2000/1/schedule/8/part/2/paragraph/11'
    out, nodes, (r,) = _links(b'<Citation URI="' + u + b'">paragraph 11 of Part 2</Citation>')
    assert r['resolution'] == 'resolved' and r['target_instrument'] == 'w:gb/uksi/2000/1'
    assert r['ext']['anchor_basis'] == 'IdURI' and 'target_path' not in r
    assert b'Eleven two.' in _text_of(out, nodes[r['ext']['target_node']])


def test_anchor_rows_pass_c05():
    from glcv.checks import c05_references
    from clml.test_regress_uk import _ix
    for a in (b'<InternalLink Ref="schedule-8-paragraph-11">p</InternalLink>',
              b'<InternalLink Ref="regulation-1">r</InternalLink>',
              b'<InternalLink Ref="schedule-9">s</InternalLink>'):
        res = c05_references(_ix(_uk_emit(LINKS % (a, b''))))
        assert res['ok'], res['examples']


# FLAG-60110 (index bug, tree side): a local-act style Primary body yields its provisions in the tree, and
# a repeated label is kept on both rows and marked address_collision, never dropped.
PRIM = (b'<Legislation xmlns="http://www.legislation.gov.uk/namespaces/legislation" NumberOfProvisions="3">'
        b'<Primary><Body>'
        b'<P1group><Title>Short title</Title><P1><Pnumber>1</Pnumber><P1para><Text>One.</Text></P1para></P1></P1group>'
        b'<P1group><Title>Interpretation</Title><P1><Pnumber>2</Pnumber><P1para><Text>Two.</Text></P1para></P1></P1group>'
        b'<P1group><Title>Again</Title><P1><Pnumber>2</Pnumber><P1para><Text>Two again.</Text></P1para></P1></P1group>'
        b'</Body></Primary></Legislation>')


def test_primary_body_provisions_kept_and_duplicates_marked():
    out = _uk_emit(PRIM)
    prov = [n for n in out['node'] if n['kind'] == 'provision']
    assert [n['label_raw'] for n in prov] == ['1', '2', '2']
    # repeated label in separate groups: both rows kept, distinct candidates (group ordinal in the address)
    assert len({n['ext']['provision_candidate'] for n in prov}) == 3
    t = _text(out)
    for w in (b'One.', b'Two.', b'Two again.'):
        assert w in t


def test_same_address_twice_marked_collision_not_dropped():
    xml = PRIM.replace(b'</P1></P1group><P1group><Title>Again</Title><P1>', b'</P1><P1>')
    out = _uk_emit(xml)
    prov = [n for n in out['node'] if n['kind'] == 'provision']
    assert [n['label_raw'] for n in prov] == ['1', '2', '2']
    assert [n['ext']['identity_pending'] for n in prov] == ['no_resolver'] + ['address_collision'] * 2
    assert prov[1]['ext']['provision_candidate'] != prov[2]['ext']['provision_candidate']
    assert b'Two again.' in _text(out)
