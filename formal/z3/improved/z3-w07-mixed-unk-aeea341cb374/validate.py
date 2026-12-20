# proofimp-z3-20261217-1140
# Fail closed on score, source, identifier or decision substitution; not an admission tool.
import copy,json,sys,gzip,collections
from pathlib import Path as P
if not __debug__:raise RuntimeError('checks disabled')
def match(i,m,q,r):
 assert i==m['original_id']==q['id']==r['id'] and q==r['quality']
 assert q['kind']=='z3' and q['failed'] and q['version']=='v3' and q['family'] in ('w07:next','w07:distinct')
 assert m['points']==q['points'] and m['quality_version']==q['version'] and m['original_codes']==q['original']
 assert m['gates']=={k:q[k]for k in ['failed','strength','verified','remaining']}
 assert 'L014' in q['remaining'] and m['Q_before']==m['Q_after']==q['q']==0
 assert m['excellent_before'] is m['excellent_after'] is q['excellent'] is False
 assert m['evidence']==q['evidence'] and m['status']=='retired_plain' and m['new_id'] is None
 assert m['change'] and m['why']
ids=P('ids').read_text().splitlines();assert len(set(ids))==len(ids)==78
path='manifest.stage' if sys.argv[1:]==['stage'] else 'manifest.jsonl'
c=collections.Counter()
for j,(i,m,q,r) in enumerate(zip(ids,map(json.loads,open(path)),map(json.loads,open('official.jsonl')),json.load(gzip.open('sources.json.gz'))['rows'],strict=True)):
 match(i,m,q,r)
 for key in ['veto','point','promotion','replacement','id','evidence']:
  a=copy.deepcopy(m)
  if key=='veto':a['gates']['failed']=[]
  if key=='point':a['points']['binding']=1
  if key=='promotion':a['excellent_after']=True
  if key=='replacement':a['new_id']='mutant'
  if key=='id':a['original_id']=ids[j-1]
  if key=='evidence':a['evidence']=''
  try:match(i,a,q,r)
  except AssertionError:c[key]+=1
  else:raise ValueError((i,key))
print('manifest mutation rejections:',dict(c))
