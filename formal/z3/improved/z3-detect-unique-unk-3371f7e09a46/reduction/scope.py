"""proofimp-z3-20261217-1105
One line per retired item. Review tests do not change the standard's gates.
"""
import json,sys,gzip
from pathlib import Path as P
assert __debug__
sys.path.insert(0,'.')
from consumers import parser,plain
ids=P('ids').read_text().splitlines()
assert len(ids)==78 and set(ids)=={f'detect:Check_{s}:{i}' for s,lo,hi in [('dev',103,144),('test',88,123)] for i in range(lo,hi+1)}
parse=parser()
def observe(text,token='1',at=0):
 return parse(dict(kind='List numbering',offset=at,end=at+len(token)+2,why='('+token+')',cc='',lang=''),text)['arguments']
# Empty, no neighbor, zero sentinel, grammar boundaries, off-target focus.
for text,token in [('', '1'),('1. ','1'),('0. \n0. ','0'),('1. \n0. ','1'),('1000. \n1000. ','1000'),('1. \n1. ','2')]:
 assert observe(text,token)==[]
assert observe('999. \n999. ','999')==[('unique',999,999)]
assert observe('1. \n1. ','1',10)==[]
print('id\tstatus\taction\tx\ty\tanswer\tgates_failed\tq_before\tq_after\tconsumer_phase_line\tL001-L019_review')
obs=json.load(open('consumers.json'))
with gzip.open('sources.jsonl.gz') as g,open('manifest.jsonl') as m,open('evidence.jsonl') as e:
 for i,src,man,ev in zip(ids,g,m,e,strict=True):
  q,a=json.loads(src);v=json.loads(man);r=json.loads(ev);z=json.loads(a['evidence'])
  assert i==q['id']==a['id']==r['id']==v['original_id'] and q==v['before']==v['after']
  assert q['q']==0 and not q['excellent'] and q['failed'] and q['points'] and q['remaining']==['L004','L008','L014','L017']
  assert v['action']=='retire' and v['new_id'] is None and v['change'] and v['why']
  assert all(t['scope']==i and t['attempt'] and t['result'] and t['evidence'].endswith('#'+i) for t in v['angles'].values())
  x,y=r['background'];bit=r['flag'];assert bit==plain(x,y)==(z['answer']=='unsat') and r['words']
  # L001..4, L007..8, L014, L015, L017, L018: distinguish producer examples from measured arguments and readings.
  assert r['fixture']['kind']=='generated fixture only' and z['op']=='unique' and q['strength']=='plain'
  assert q['receipt'] is None and [x,y]==[z['x'],z['y']] and q['query']==[z['answer']]
  # Independent predictions for synthetic positive, negative, flip and exclusion controls.
  assert observe(f'{y}. \n{x}. ',str(y))==[('unique',y,x)] and bit==plain(y,x)
  assert not observe(f'{x}. \n{y}. ',str(x),len(str(x))+len(str(y))+6)
  assert not observe(f'{x}. \n0. ',str(x))
  assert len(r['twins'])==4 and {t['predicted'] for t in r['twins']}=={False,True}
  for t in r['twins']:
   l,h=map(lambda s:int(s.split('.')[0]),t['text'].splitlines());assert (l==h)==t['decision']==t['predicted'] and t['reject_swapped']
  # L005,006,012,013,016,019: constructive drops and constant release.
  assert z['box']==z['erased']=='sat' and bool(z['core'])==bit
  assert len(r['drops'])==3 and len(r['rejected'])==5 and len(r['peer_change_no_pair'])==2
  for j,t in enumerate(r['drops']):
   u,w=t['witness'];assert [u==x,w==y,u!=w]==[not (k==j and bit) for k in range(3)] and t['changed']==bit
  for name in ('left','right','both'):
   cases=r['free'][name];assert [u==w for u,w in cases]==[True,False]
   assert all((name!='left' or w==y) and (name!='right' or u==x) for u,w in cases)
  # L009..11: quotient representative, actual mask users, and count all changes on inversion.
  assert r['alias'] in ids
  phase=i.split(':')[1][6:];users=[d for d in obs[phase] if [x,y] in d['args']];assert users
  ch=sum(d['decision']!=any((u==w)^([u,w]==[x,y]) for u,w in d['args']) for d in users)
  assert r['consumer'][phase]['single_flip_detected']==ch
  print(i,'complete','retire',x,y,z['answer'],','.join(q['failed']),q['q'],v['after']['q'],phase+':'+str(users[0]['line']),'reviewed_not_cleared',sep='\t')
