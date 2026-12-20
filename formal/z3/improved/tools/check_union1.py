"""Different algorithm, same supplied numeric data."""
import json,gzip,hashlib,sys,collections
from pathlib import Path
assert __debug__
read=lambda name:list(map(json.loads,Path(name).read_bytes().splitlines()))
sha=lambda v:hashlib.sha256((json.dumps(v,sort_keys=True,separators=(',',':'))+'\n').encode()).hexdigest()
rows=json.load(gzip.open('sources.json.gz'))['rows'];tests=json.load(gzip.open('challenges.json.gz'))
plain=read('plain.jsonl');official=read('official.jsonl');manifest=read(sys.argv[1]);reviews=read('reviews.jsonl')
ids=Path('ids').read_text().splitlines();assert len(set(ids))==len(ids)==271
n=collections.Counter();seen=set()

def expand(cells):
 pts=set()
 for u,v in cells:
  assert u<=v;pts.update(range(u,v+1))
 return pts

def answer(m,A,B):
 a,b=expand(A),expand(B)
 return box & ((a^b) if m=='either' else a-b)

def locked(A,B):return {k+str(i)+'_'+s:v for k,arr in zip('ab',[A,B]) for i,p in enumerate(arr) for s,v in zip(['from','to'],p)}

def witness(w,keep,ref):
 x,X,Y=w; assert x in box and len(X)==len(A) and len(Y)==len(B)
 changed=locked(X,Y);assert all(changed[k]==facts[k] for k in keep)
 assert (x in answer(m,X,Y))!=(x in ref);n['checked_models']+=1

# Independent projection. A single fixed endpoint forces that point only:
# the other endpoint can coincide with it. Both fixed force the entire cell.
def different(keep,ref):
 def limits(side,count):
  lo=set();hi=set();fixed={k:v for k,v in facts.items() if k in keep}
  for j in range(count):
   p=side+str(j);a=fixed.get(p+'_from');b=fixed.get(p+'_to')
   hi.update(range(l if a is None else a,(h if b is None else b)+1))
   if a!=None and b!=None:lo.update(range(a,b+1))
   elif a!=None:lo.add(a)
   elif b!=None:lo.add(b)
  return lo&box,hi&box
 a,Amax=limits('a',len(A));b,Bmax=limits('b',len(B));must=a-Bmax;may=Amax-b
 if m=='either':must|=b-Amax;may|=Bmax-a
 return bool((may-ref)|(ref-must))

for i,row,r,q,mf,review in zip(ids,rows,plain,official,manifest,reviews,strict=True):
 assert i==row['id']==r['id']==q['id']==mf['original_id']==review['id']
 assert row['quality']==q and mf['gates']=={k:q[k] for k in ['verified','failed']} and mf['points']==q['points']
 assert mf['before_q']==mf['after_q']==q['q']==0 and mf['new_id']==None and mf['status']=='retired'
 assert [mf[k+'_sha'] for k in ('plain','review','score')]==list(map(sha,[r,review,q]))
 assert len(review['angles'])==5 and len(review['defects'])==19
 l,h=row['domain'];box=set(range(l,h+1));n['points']+=len(box)
 z=row['rules'];t=row['twin']['rules'];m=z['mode'];A=z['a'];B=z['b'];facts=locked(A,B)
 ref=answer(m,A,B);tref=answer(m,t['a'],t['b']);assert bool(ref)!=bool(tref)
 assert ref==expand(r['result']) and tref==expand(r['twin']) and r['background']==[l,A,B]
 assert expand(r['other_mode'])==answer('either' if m=='a_only' else 'a_only',A,B)
 c=r['controls'];X,Y=c['clean'];assert [X,Y]==([t['a'],t['b']] if ref else [A,B]);x=c['removed']
 assert not answer(m,X,Y) and answer(m,X,c['wrong_B'])=={x} and not answer(m,X,c['stable_B'])
 assert list(map(expand,c['observed']))==[set(),{x},set()];n['control_pairs']+=1
 if r['paragraph']:
  p=r['paragraph'];assert (len(box)-len(B)==2)==p['length_only']==bool(ref)
  assert ref^tref=={len(B)+1} and not {x for x,y in row['worked']} & (ref^tref)
  for a in p['cross']:
   out=(set(range(1,a['max']+1))&expand(a['request']))-expand(B)
   assert out==expand(a['actual']);n['shortcut_wrong' if bool(out)!=a['prediction'] else 'shortcut_right']+=1
 key=r['challenge'];u=tests[key];assert set(facts)==set(u['drops'])
 if key in seen:continue
 seen.add(key);allkeys=set(facts)
 for s,w in u['drops'].items():
  assert different(allkeys-{s},ref)==bool(w)
  if w:witness(w,allkeys-{s},ref)
  n['drops']+=1
 for w,target in zip(u['erased'],[set(),box],strict=True):witness(w,set(),target)
 if not ref:
  cert=u['minimum_by_deletion'];keep=set(cert);assert keep<=set(row['lift']['core']) and not different(keep,set())
  for k,w in cert.items():witness(w,keep-{k},set());n['core_deletions']+=1
assert set(tests)==seen
print('Oracle OK',len(ids),'ids',len(seen),'challenges',dict(n))
