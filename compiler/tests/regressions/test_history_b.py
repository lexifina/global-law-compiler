"""Previous generations must precede their successors."""
import pytest
from compiler.ids.registry import Registry
from compiler.ids.crosswalk import Crosswalk,OCC_FIELDS
from compiler.ids.canon import IdentityError,hashed_key

def test_chronology():
    reg=Registry()
    w,v,a,b=[reg.mint(k,'first_seen','g') for k in ['work','expression','provision','provision']]
    x=Crosswalk(reg)
    def fresh(k,g,n):
        return dict(dict.fromkeys(OCC_FIELDS),generation=g,work=w,version=v,new_occurrence=hashed_key('node',['tree',n]),address=str(n),pexpr=hashed_key('pexpr',[n]),label=str(n),provision_key=k,outcome='new',flags=[],candidates=[],basis='first_seen')
    def keep(src,to):
        return dict(src,previous_generation=src['generation'],generation=to,old_occurrence=src['new_occurrence'],old_pexpr=src['pexpr'],old_address=src['address'],from_version=v,outcome='kept')
    first=fresh(a,'g',1); second=fresh(b,'h',2)
    for row in (first,second,keep(first,'h')):
        x.add_occurrence(row)
    before=x.snapshot()
    with pytest.raises(IdentityError):
        x.add_occurrence(keep(second,'g'))
    assert x.snapshot()==before
    x.add_occurrence(keep(second,'i'))
    assert Crosswalk.from_blobs(reg,occurrences=x.snapshot()).snapshot()==x.snapshot()
