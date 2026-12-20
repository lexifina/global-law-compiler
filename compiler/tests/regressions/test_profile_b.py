from importlib.util import find_spec as _find_spec
from unittest import SkipTest as _SkipTest

if _find_spec("compiler.frontends.taxast") is None:
    raise _SkipTest("compiler.frontends.taxast is not integrated on this branch")

from compiler.frontends.taxast.importer import node_faults


def test_act_qualified():
    t={}
    n=dict(kind='section',text='Section 15 of Act No. 1 of 2009',refs=[
        dict(raw='Section 15',to='X/A/15',at=0,external=False,resolved=True)])
    faults=node_faults(n,n['text'],{'X/A/15'},t)
    assert faults or any(x.get('ref')==0 and x.get('claim')=='unverified' for x in t.get('notes',[]))


def test_preview():
    n=dict(kind='note',id='X/A/doc',parent=None,text='01 A 3%',refs=[])
    t={}
    assert not node_faults(n,n['text'],set(),t)
    t={}
    assert node_faults(n,n['text']+'\n02 B 7%\n03 C 11%',set(),t) or t.get('gap') or t.get('notes')
