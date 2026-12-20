from pathlib import Path
import hashlib,json,gzip,collections
P=Path('../../../compose/v3');A=[]
for r in json.load(open('take3.json')):
 p=P/r['path'];assert hashlib.sha256(p.read_bytes()).hexdigest()==r['digest']
 d,=[d for d in map(json.loads,gzip.open(p))if d['component']==r['component'] and d['meta']['act_id']==r['act']];a=d['answers'][r['i']];assert a['signal'] and a['question']['kind']==r['kind']
 q={k:v['result'] for k,v in a.items() if type(v)==dict and 'result'in v};c=a['cvc5'];diff=[k for k in q if q[k]!=c.get(k)];un=a['unresolved'];cc=r['cc']
 if cc in ('bm','ws','ug') and not r['kind'].startswith('service'):
  for z in un:print(cc,z,d['atoms'][z]['source']['words'][:130].replace('\n',' '))
 A.append(dict(cc=cc,kind=r['kind'],results=q,differences=diff,unknown=un,core=a.get('core_recheck')))
print(collections.Counter((a['results']['positive'],str(a['core']),tuple(a['differences']),bool(a['unknown']))for a in A));print(collections.Counter((k[:4],v)for a in A for k,v in a['results'].items()))
Path('witness3.json').write_text(json.dumps(A))
