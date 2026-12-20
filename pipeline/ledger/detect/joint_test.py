"""Five negative controls plus one valid synthetic joint receipt. Nothing persistent."""
from pathlib import Path
import json, tempfile, gzip, runpy, sys
M=runpy.run_path(sys.argv[1] if len(sys.argv)>1 else 'joint_check.py')
review=M['review'];digest=M['digest']
with tempfile.TemporaryDirectory(dir='.') as work:
 d=Path(work);m=d/'manifest.json';review.__globals__['MAN']=m
 u=dict(part='test',unit='fixture',cc='xx');x=dict(**u,sig='abc',levels={'acts':1});m.write_text(json.dumps({'units':[x]}))
 c=dict(hashes={'joint.py':'demo','manifest.json':digest(m),'scope.re':digest(Path('scope.re'))},checks={'abc':{'name':'Demo','gate':'e','langs':['fr']}},versions={},shards=1,n=1,mode='all')
 (d/'contract.json').write_text(json.dumps(c))
 r=dict(**u,sig='abc',old='abc',diff=False,counts=[['acts','fr','',1]],fault={},hits={'abc':1},candidates={'abc':1})
 f=dict(**u,level='acts',lang='fr',k='abc',sha='a'*24,score=33,position=2,a=2,b=4,words='et',evidence='ç et')
 def test(recs,flags,fail=''):
  (d/'s0000.json').write_text(json.dumps(recs))
  with gzip.open(d/'s0000.gz','wt') as g:
   for flag in flags:print(json.dumps(flag),file=g)
  try:t=review(d,True)
  except AssertionError as e:
   if fail and fail in str(e):print('blocked',fail);return
   raise
  assert not fail and t['raw_flags']==1 and t['received']==1 and not t['issues']
  print('valid synthetic receipt')
 test([r],[f]);test([r],[],'mismatched receipt');test([r,r],[f],'duplicate');test([r],[dict(f,lang='de')],'language or level');test([r],[dict(f,position=0)],'context');test([dict(r,counts=[['acts','fr','',2]])],[f],'levels')
