"""Additional real examples. Explicitly no claims on applicability or intended wording."""
from bind import *
from rounds import prepare
from words import literally
from route import open_lock
from copy import deepcopy

def source():
 for d in read('extra/sample.json'):
  i=d['id'];ps=d['parts'];l={'X31':'en','X46':'hi'}.get(i,d['lang'])
  if i in ('X31','X46'):
   for p in ps:p['lang']=l
  yield dict(id=i,type=d['type'],lang=l,texts=[p['text'] for p in ps],parts=ps,origin_sha=digest(ps),source='held record '+','.join(p['cc'] for p in ps))

def plant(c):
 # Each substitution intentionally changes a *literal extraction* in the back-translation.
 k=c['type'];r=deepcopy(c['rows']);a=r[0]
 if k=='overlap': a[1]=str(int(a[1])-100000)
 elif k=='brackets':a[0]=')'+a[0]
 elif k in ('omission','doubled'):a[1]=a[0] if a[0]!=a[1] else a[0]+'zz'
 else:a[0]=str(int(a[0])+5)
 return dict(c['reader_card'],readback=literally(k,r))

def batch2():
 p=Path('extra');cs={};ref={};cards={};sham={};counts=collections.Counter()
 def add(i,d,bad=False):
  j=digest(d)[:12];assert j not in cards
  cards[j]=dict(id=i,receipt=digest(d),card=d)
  if bad:sham[j]=False
 for e in source():
  k=e['type'];i=e['id']
  try:c=prepare(e)
  except ValueError as x:ref[i]=str(x);continue
  cs[i]=c;counts[k]+=1;add(i,c['reader_card'])
  if counts[k] in (1,4):add(i+' bad',plant(c),True)
 once(p/'review.txt',''.join(j+' '+json.dumps(cards[j]['card']['texts'],ensure_ascii=False)+' → '+cards[j]['card']['readback']+'\n' for j in sorted(cards)))
 once(p/'key.json',cards);once(p/'sham.json',sham);once(p/'refused.json',ref)
 print(counts,'drafts',len(cs),'damaged',len(sham),'rejected',ref,digest(cards))
 mode=sys.argv[1:];assert mode in ([],['--freeze'],['--solve'])
 if not mode:return
 prior=read(p/'locked.json') if mode==['--solve'] else None
 v=read(p/'back.json');assert set(v)==set(cards);assert all(v[j] is False for j in sham)
 ok={}
 for i,c in cs.items():
  j=c['receipt'][:12];assert cards[j]['id']==i
  if v[j] is not True:print('declined',i);continue
  l=lock(dict(c,approval=dict(reader='blind-h15',id=j,receipt=c['receipt'],faithful=True)));save_lock(l);ok[i]=l['sha256']
 once(p/'locked.json',ok);print('locked',len(ok),digest(ok))
 if prior is not None:
  assert prior==ok;z={i:route(read('locks/'+h+'.json')) for i,h in ok.items()};once(p/'routed.json',z);print(sum(d['cpu'] for d in z.values()),collections.Counter((d['type'],d['answer']) for d in z.values()));print([i for i,d in z.items() if d['answer']=='signal'])
if __name__=='__main__':batch2()
