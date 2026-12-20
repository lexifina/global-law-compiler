"""Changing an alias record after insertion cannot redirect an earlier citation."""
import pytest
from compiler.ids.registry import Registry
from compiler.ids.crosswalk import Crosswalk, alias

@pytest.mark.parametrize('side',['input','output','collection'])
def test_redirect(side):
    reg=Registry()
    src,dst=[reg.mint('provision','first_seen','g') for _ in range(2)]
    x=Crosswalk(reg)
    row=alias('pub','s','1',src,{'text':'a'*64,'start':0,'end':1})
    out=x.add_alias(row)
    assert x.lookup('s','1')['targets']==[src]
    exposed={'input':row,'output':out,'collection':x.aliases[0]}[side]
    if exposed is not None:
        try:exposed['target']=dst
        except TypeError:pass
    assert x.lookup('s','1')['targets']==[src]
