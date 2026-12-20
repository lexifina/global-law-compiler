"""Recreate the 64 faithful blind cards, freeze all, THEN solve. Don't give the solver any reader, gold or expected answer as a field."""
from pathlib import Path
import sys,json,collections,time,hashlib
from route import canonical,digest,lock,save_lock,open_lock,route,root
from rounds import prepare
P=root/'validation'
def read(f):return json.loads((P/(f+'.json')).read_text())
def build():
 origins={r['id']:r for r in read('input')};cs=read('cases');out=read('output');v=read('sources');dec=read('back');todo={};cpu=time.process_time()
 cards={s.split(' ',1)[0]:s.split(' ',1)[1] for s in (P/'review.txt').read_text().splitlines()}
 for uid,u in read('review_key').items():
  if not dec[uid] or u['sham']:continue
  i=u['id'];q=cs[i];p=origins[q['origin']];x=out[i];parts=p['parts'];e=dict(id=i,source='held constitution '+parts[0]['cc'],parts=parts,origin_sha=v[p['id']],texts=q['texts'],lang=x['lang'],type=q['type'])
  if 'edit' in q:e.update(change=q['edit'],changed_sha=digest(q['texts']))
  c=prepare(e);assert c['rows']==x['rows'] and c['second']==x['second'];r=c['reader_card']
  assert cards[uid]==json.dumps(r['texts'],ensure_ascii=False)+' → '+r['readback']
  l=lock(dict(c,approval=dict(reader='blind-h4',id=uid,receipt=c['receipt'],faithful=True)));save_lock(l);todo[i]=l['sha256']
 (P/'locked.json').write_text(canonical(todo));print('frozen',len(todo),digest(todo),'cpu',round(time.process_time()-cpu,4))
def solve():
 r={};t=collections.Counter();cpu=0
 for i,h in read('locked').items():
  q=json.loads((root/'locks'/(h+'.json')).read_text());assert q['sha256']==h;c=open_lock(q);d=route(q);cpu+=d['cpu'];r[i]=d
  if 'error' in d:print(i,d['error'])
  t['edited' if 'change' in c['evidence'] else 'held',d['answer']]+=1
 (P/'routed.json').write_text(canonical(r));print(t,'cpu',round(cpu,4))
if __name__=='__main__':{'lock':build,'solve':solve}[sys.argv[1]]()
