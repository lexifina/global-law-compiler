"""Import safety probes. No live inputs required."""
import hashlib,json,pytest
from importlib.util import find_spec as _find_spec
from unittest import SkipTest as _SkipTest

if _find_spec("compiler.frontends.taxast") is None:
    raise _SkipTest("compiler.frontends.taxast is not integrated on this branch")

from compiler.frontends.taxast import spans,importer,ownership

@pytest.mark.parametrize('text,src', [('tax < 5 and rate > 9','tax 9'), ('< 15% >','nothing'),('1^2','12'),('^','none'),('1 000 20','100020')])
def test_not_exact(text,src):
    assert spans.check(text,src) not in spans.EXACT

def test_publisher_boundary():
    assert ownership.tree_kind(dict(tree=True,file='tt/sda_76.01_20261211.json',official_url='https://rgd.legalaffairs.gov.tt/act'))!='not_an_instrument'

@pytest.mark.parametrize('case',['missing_span','dangling','wrong_at','replacement'])
def test_local_fault(case):
    text='Art �1' if case=='replacement' else 'Art 1'
    raw=text.encode()
    ref=dict(raw=text,to='absent' if case=='dangling' else 'A',resolved=True,external=False,at=int(case=='wrong_at'))
    node=dict(id='A',kind='section',parent=None,num='1',title=None,text=text,text_sha1=hashlib.sha1(raw).hexdigest(),span=None if case=='missing_span' else dict(start=0,end=len(raw)),repealed=False,in_force_from=None,amended_by=[],refs=[ref])
    doc=dict(format='taxast/1',cc='ZZ',act='A',source=dict(file='s',sha256=hashlib.sha256(raw).hexdigest(),bytes=len(raw)),nodes=[node])
    try:
        result=importer.import_tree(json.dumps(doc).encode(),'zz/a.json','v',raw)
    except importer.IntegrityError:
        return
    assert result['faults'] or result['nodes'][1]['quality']!='ok' or result['tree']['gaps']

def test_unmap_budget():
    from compiler.frontends.taxast.align import Alignment
    class Events(list):
        passes=0
        def __iter__(self):
            self.passes+=1
            return super().__iter__()
    a=Alignment(b'x\r\n'*100)
    a.events=Events(a.events)
    assert [a.unmap(i) for i in range(200)]==[i+i//2 for i in range(200)]
    assert a.events.passes<=1
