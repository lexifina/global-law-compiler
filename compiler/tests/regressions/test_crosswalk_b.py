"""Crosswalk temporal and single-target invariants."""
from compiler.ids.registry import Registry
from compiler.ids.crosswalk import Crosswalk,alias,OCC_FIELDS
from compiler.ids.canon import IdentityError,hashed_key

def instance():
    r=Registry();w,v,a,b=[r.mint(k,'first_seen','g') for k in ['work','expression','provision','provision']]
    return Crosswalk(r),w,v,a,b

def test_date_insert():
    x,w,v,a,b=instance()
    try:
        x.add_alias(alias('pub','s','1',a,{'text':'a'*64,'start':0,'end':1},valid_from='2025-02-29'))
    except IdentityError:return
    assert False,'accepted non-leap February 29'

def test_date_lookup():
    x,w,v,a,b=instance()
    x.add_alias(alias('pub','s','1',a,{'text':'a'*64,'start':0,'end':1},valid_from='2024-02-29',valid_to='2025-03-01'))
    assert x.lookup('s','1','2024-02-29')['targets']==[a]
    try:result=x.lookup('s','1','2025-02-30')
    except IdentityError:return
    assert result['outcome']!='resolved'

def test_collision():
    x,w,v,a,b=instance()
    row=dict.fromkeys(OCC_FIELDS)
    if "candidates" in row:row.update(candidates=[],basis="first_seen")
    row.update(generation='g',work=w,version=v,new_occurrence=hashed_key('node',['tree',1]),address='1',pexpr=hashed_key('pexpr',['words']),label='1',provision_key=a,outcome='new',flags=[])
    x.add_occurrence(row)
    try:x.add_occurrence(dict(row,provision_key=b))
    except IdentityError:return
    assert len(x.sightings(w,v))==1
