"""A sighting must keep its registered scope and distinct expression digest."""
import pytest
from compiler.ids.registry import Registry
from compiler.ids.crosswalk import Crosswalk, OCC_FIELDS
from compiler.ids.canon import IdentityError, hashed_key


def setup_row():
    reg=Registry()
    w,v,a,b=[reg.mint(k,'first_seen','g') for k in ['work','expression','provision','provision']]
    row=dict.fromkeys(OCC_FIELDS)
    row.update(generation='g',work=w,version=v,new_occurrence=hashed_key('node',['tree',1]),
               address='1',pexpr=hashed_key('pexpr',['words']),label='1',provision_key=a,
               outcome='new',flags=[],candidates=[],basis='first_seen')
    return Crosswalk(reg),row,b


@pytest.mark.parametrize('field,bad',[('work','version'),('version','work'),('pexpr','new_occurrence'),('new_occurrence','pexpr')])
def test_types(field,bad):
    x,row,b=setup_row()
    x.add_occurrence(row.copy())
    assert x.sightings(row['work'],row['version'])[row['provision_key']]['pexpr']==row['pexpr']
    y,r,_=setup_row()
    r[field]=r[bad]
    with pytest.raises(IdentityError):
        y.add_occurrence(r)


@pytest.mark.parametrize('source',['input','generation'])
def test_freeze(source):
    x,row,b=setup_row()
    a=row['provision_key']
    x.add_occurrence(row)
    target=row if source=='input' else x.generation('g')[0]
    target['provision_key']=b
    assert set(x.sightings(row['work'],row['version']))=={a}
