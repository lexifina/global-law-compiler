"""Exact value agreement, not solver accuracy. No use of answer fields."""
import json,pathlib,collections,sys,hashlib
P=pathlib.Path('validation')
def read(f):return json.loads((P/f).read_text())
def save(f,d): (P/f).write_text(json.dumps(d,ensure_ascii=False,indent=1))
for l in (P/'pin').read_text().splitlines():
 sha,f=l.split();assert sha==hashlib.sha256(pathlib.Path(f).read_bytes()).hexdigest(),f
cases=read('cases.json');output=read('output.json');gold={}
for g in ('lists','values','references'):
 a=read('gold-'+g+'.json');assert set(a)=={s.split()[0] for s in (P/(g+'.txt')).read_text().splitlines()};gold.update(a)
# literal exactly space-delimited words: reconstruct planted transformations without either tokenizer
sources={d['id']:[p['text'] for p in d['parts']] for d in read('input.json')}
def expected(c):
 k=c['type'];u=c['card']
 if k in ('omission','doubled'):
  orig=sources[c['origin']][0].split(' ');x=orig.copy()
  if 'edit' in c:
   if k=='doubled':x.insert(2,x[2])
   else:del x[2]
  return [x]+([orig] if k=='omission' else [])
 a=gold[u]
 if a is None:return None
 if k=='calendar':return [['%04d-%02d-%02d'%tuple(a)]]
 z=list(map(str,a))
 if k=='bands':return [[z[0],z[-1]],z]
 if k in ('figures','locator'):return [[w] for w in z]
 return [z]
res={};counts=collections.defaultdict(collections.Counter);bad=[]
for id,c in cases.items():
 k=c['type'];a=expected(c);o=output[id];b=o.get('rows');l=o['lang'];stage='edited' if 'edit' in c else 'unaltered'
 flag=('correct' if a==b else 'wrong_fields') if b and a else ('unsupported' if b else 'miss' if a else 'declined')
 if flag in ('wrong_fields','unsupported'):bad.append(id)
 res[id]=dict(expected=a,status=flag)
 for i in (k+'|'+l+'|'+stage,k+'|'+l,k+'|'+stage,k,stage,'all'):
  z=counts[i];z[flag]+=1;z['n']+=1
save('judged.json',res);save('by_group.json',dict(sorted(counts.items())))
for k in sorted({c['type'] for c in cases.values()})+['unaltered','edited','all']:print(k,dict(counts[k]))
print('disputes',bad[:30]);print('languages',sorted({o['lang'] for o in output.values()}))
if (P/'back.json').exists():
 a=read('back.json');m=read('review_key.json');assert a.keys()==m.keys();c=collections.Counter(('control' if r['sham'] else 'readback',a[u]) for u,r in m.items());print('review',c);print('review disputes',[u for u,r in m.items() if not r['sham'] and a[u]!=1]);save('review_count.json',{str(k):v for k,v in c.items()})
