"""Evaluate a named finite set of readings, locking EVERY question before the first call.
No change in the binders after a refusal. A digest is not an authenticity check."""
from route import digest,route,lock,save_lock,canonical,text,T,identity,joined
from logic import require
from bridge import grounded,evidence
import sys,json,time

def assess(entry,record=True):
 result=dict(answer='unknown',legal='not adjudicated');locks=[]
 try:
  keys=entry['readings'];require(keys and type(keys)==list and len(keys)<=50 and len(set(keys))==len(keys) and all(map(text,keys)),'name each reading once')
  require(set(entry['variants'])==set(keys),'incomplete list');receipts={};readers=set();same=set()
  for name in keys:
   item=entry['variants'][name];approval=item['approval'];c=grounded(item['evidence'])
   require(entry['case']==digest([c['type'],c['source'],c['evidence']['docs']]),'not the same text and task')
   w=c['evidence']['annotation'];same.add(digest([w['units'],w['world']['facts'] if c['type'] in joined else None]))
   require(len(same)==1,'changed case or unit between readings')
   l=lock(dict(c,approval=approval));receipts[name]=l['sha256'];locks.append(l);readers.update((approval['reader'],c['extractor'],c['second_by']))
  require(len(set(receipts.values()))==len(keys),'duplicate submission')
  claim=entry.get('closed_by');closed=claim is not None
  if closed:
   require(identity(claim['reader']) not in map(identity,readers) and claim['receipt']==digest([entry['case'],receipts]) and claim['exhaustive'] is True,'no separate coverage attestation')
   evidence(claim['grounds'],len(c['evidence']['docs']))
  if record:
   for l in locks:save_lock(l)
   from pathlib import Path
   f=Path(__file__).with_name('locks')/('bundle-'+digest(entry)+'.json')
   if not f.exists():f.write_text(canonical(entry))
   require(f.read_text()==canonical(entry))
  result.update(locks=receipts,closed=closed,sha256=digest(entry));out=[route(l,record) for l in locks];result.update(results=dict(zip(keys,out)))
  labels=[d['answer'] for d in out];robust=all(s=='signal' for s in labels)
  if 'signal' in labels:result.update(answer='robust under listed readings' if robust and closed else 'lead under some reading')
  elif closed and all(s=='clear on these facts' for s in labels):result.update(answer='clear under listed readings')
  result.update(unknowns=labels.count('unknown'),cpu=round(sum(d['cpu'] for d in out),6))
 except Exception as e:result.update(error=type(e).__name__+': '+str(e)[:200])
 return result
if __name__=='__main__':
 for line in sys.stdin:print(canonical(assess(json.loads(line))),flush=True)
