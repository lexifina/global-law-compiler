"""FLAG-10191: equal stripped text read from different markup gives distinct renditions and trees;
the same file gives the same keys. B1 exact source: the root spans the whole stripped text, so the
tree rebuilds every byte of it, blank lead and tail included."""
import hashlib
from compiler.frontends.clml import run

XML = (b'<Legislation NumberOfProvisions="1">\n\t\t<Secondary><Body><P1><Pnumber>1'
       b'</Pnumber><P1para>%s</P1para></P1></Body></Secondary>\n\t</Legislation>\n')
BODIES = (b'<Text>Alpha</Text>', b'<BlockAmendment><Text>Alpha</Text></BlockAmendment>',
          b'<P2><P2para><Text>Alpha</Text></P2para></P2>',
          b'<Text><Citation URI="http://www.legislation.gov.uk/id/uksi/2000/1">Alpha</Citation></Text>')


def emit(body):
    out = {}
    rec = dict(id='uksi/2000/1', version='made', holding='held', path='1.xml',
               original_url='https://www.legislation.gov.uk/uksi/2000/1', commit='a' * 40)
    run.adapter.emit(out, rec, XML % body, {rec['id']}, run.keys, 'test')
    return out


def test_markup_bound_into_rendition_and_tree():
    a = [emit(b) for b in BODIES]
    b = [emit(x) for x in BODIES]
    ids = [o['tree'][0]['tree_id'] for o in a]
    assert ids == [o['tree'][0]['tree_id'] for o in b]                      # stable rebuild
    assert len(set(ids)) == len(ids)                                         # distinct trees
    assert len({o['rendition'][0]['rendition_id'] for o in a}) == len(ids)   # distinct renditions
    assert len({o['text'][0]['text_sha256'] for o in a}) == 1                # same stripped text
    for o in a:
        r = o['rendition'][0]
        assert r['components'][1][0] == o['source'][0]['source_sha256'] and r['recipe'] == run.adapter.RECIPE


def test_root_spans_whole_text():
    for body in BODIES:
        o = emit(body)
        th = o['text'][0]['text_sha256']
        txt = o['_blobs'][th]
        assert txt[:1].isspace()                       # the fixture has a blank lead
        root = next(n for n in o['node'] if n['parent_key'] is None)
        assert root['segments'][0][1:3] == [0, len(txt)]
        assert hashlib.sha256(txt).hexdigest() == th
