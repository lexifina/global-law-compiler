"""A second full occurrence cannot certify the first is complete."""
import pytest
from importlib.util import find_spec as _find_spec
from unittest import SkipTest as _SkipTest

if _find_spec("compiler.frontends.taxast") is None:
    raise _SkipTest("compiler.frontends.taxast is not integrated on this branch")

from compiler.frontends.taxast import importer as m

@pytest.mark.parametrize('length',[2000,8000,20000])
def test_repeat_full(length):
    t='item '*(length//5-1)+'value'
    n={'text':t,'refs':[]}
    assert not m.node_faults(n,t,set(),{})
    assert 'capped_payload' in m.node_faults(n,t+' plus '+t,set(),{})

@pytest.mark.parametrize('suffix',[' OF ACT NO. 1 OF 2009',' of act no. 1 of 2009',' of the Income Tax Act'])
def test_qualified_case(suffix):
    t={}
    n=dict(text='Section 15'+suffix,refs=[dict(raw='Section 15',at=0,resolved=True,to='X/A/15')])
    assert m.node_faults(n,n['text'],{'X/A/15'},t) or any(x.get('claim')=='unverified' and x.get('ref')==0 for x in t.get('notes',[]))
