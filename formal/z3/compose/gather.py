"""Regenerate held inputs in a private work folder; do not redistribute that folder."""
from trees import *
from readwide import sets
import gzip

def gather(wants,dest):
 dest=Path(dest);dest.mkdir(exist_ok=True)
 for x in plans():
  unit=x['unit'];items={a:i for i,(u,a) in enumerate(wants) if unit==u and not (dest/f'{i}.gz').exists()}
  if not items:continue
  for a in read(x,want=items):
   i=items.pop(a['act_id']);
   with gzip.open(dest/f'{i}.gz','wt')as o:json.dump(a,o,default=str,ensure_ascii=False)
  assert not items

def held():
 for i,(cc,aid,d)in enumerate(sets()):
  a=json.load(gzip.open(f'asked/{i}.gz'));assert cc==a['cc'] and aid==a['act_id']
  yield i,a,d
if __name__=='__main__':
 gather([(cc,aid)for cc,aid,d in sets()],'asked')
 for i,a,d in held():
  if any(z['question']['kind']=='turnout' for z in d['answers']):
   print(i,a['cc'],len(a['pp']),sum(len(p['text'])for p in a['pp']),a['title'][:50])
