from common import *
import math,sys
from itertools import combinations

def interval(k,n):
 z=1.959964;mid=(k+z*z/2)/(n+z*z);d=z*math.sqrt(k*(n-k)/n+z*z/4)/(n+z*z)
 return [max(0.,round(mid-d,5)),min(1.,round(mid+d,5))]

def summary(split):
 f=Path('bench/'+split+'.jsonl');meta=json.load(open('bench/'+split+'.log'));assert hashlib.sha256(f.read_bytes()).hexdigest()==meta['sha'];data=list(lines(f));assert len(data)==meta['rows']==len(set(x['key'] for x in data))
 m=C.defaultdict(list);out={'replay':meta,'would_catch':{},'would_reject':{},'intervals':{},'combinations':{},'experiments':{},'benchmarks':{}}
 for x in data:m[x['kind'],x['status']].append(x)
 for (k,v),a in m.items():
  n=len(a);pos=v=='copy';title='would_catch' if pos else 'would_reject';stats=dict(sample=n);unc=dict(population=a[0]['N'],unaligned=sum(not x['aligned'] for x in a),excerpt_only=sum(x['context']!='source' for x in a),methods={});cc={}
  methods=['script','tree']
  if k in ['Repeated word','Numbers and dates']:methods+=['comparison']
  if k in ['Numbers and dates','List numbering','Punctuation','Past expiry']:methods+=['Z3','Lean']
  for method in methods:
   catch=sum(method in x['mask'] for x in a);p=catch if pos else n-catch
   stats[method]=p;unc['methods'][method]=dict(interval=interval(p,n),aligned_no_alarm=sum(x['aligned'] and method not in x['mask'] for x in a))
  for pair in combinations(methods,2):
   l,r=pair;cc[' + '.join(pair)]={'both_flag':sum(l in x['mask'] and r in x['mask'] for x in a),'either_flags':sum(l in x['mask'] or r in x['mask'] for x in a)}
  out[title][k]=stats;out['intervals'].setdefault(title,{})[k]=unc;out['combinations'].setdefault(title,{})[k]=cc
  if not pos:continue
  rounded=round(100*stats['script']/n,3);out['benchmarks']['Known errors caught by the passage rule: '+k]=['%','up',rounded,100,'New held-out check. Not a forecast for unread texts.']
 out.update(replay_note='Counts on the same held-out passages by type and prior verdict. Reject means no matching flag, including a missing parse, not a legal dismissal. Approximate 95% Wilson intervals; copied contexts may be correlated. Omitted methods not tested. The solver and proof check the same extracted numbers, not the legal premise. Do not add methods.')
 gains=[]
 for k in ['Punctuation','Numbers and dates']:
  par=k=='Punctuation';name='Check the whole bracket structure' if par else 'Read calendar conflicts before other number flags'
  b=[x for x in data if x['kind']==k];counts=[]
  def keep(x,after):return ('tree' if after else 'script') in x['mask'] if par else (x['score']==8 if after else x['score']>0)
  for phase in [False,True]:
   q=[x for x in b if keep(x,phase)];counts.append(dict(read=len(q),real=sum(x['status']=='copy' for x in q),false=sum(x['status']=='rejected' for x in q)))
  u,v=counts;lost=sum(x['status']=='copy' and keep(x,False) and not keep(x,True) for x in b);extra=sum(x['status']=='copy' and keep(x,True) and not keep(x,False) for x in b);ok=lost==0 and v['false']<u['false']
  out['experiments'][name]=dict(before=u,after=v,lost=lost,added=extra,kept=ok,sample=len(b),decision='Keep all cases for review. Reject as a hard filter.' if not ok else 'Keep as a priority rule.')
  gains.append(dict(what=name,unit='readings on the test sample',before=u['read'],after=v['read'],lost=f'{lost} real errors lost; {extra} gained',kept=ok))
 out['gains']=gains;return out
if __name__=='__main__':
 split=sys.argv[1] if len(sys.argv)>1 else 'test';o=summary(split);put('bench/'+('scores' if split=='test' else split+'_scores')+'.json',o);print(o['would_catch'],o['experiments'])
