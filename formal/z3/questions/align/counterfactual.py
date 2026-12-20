"""Metamorphic check of a proposal only. Changed copies are not legislation or candidates."""
from align.rate import *
import hashlib,copy,time
mk=lambda s:hashlib.sha256(s.encode()).hexdigest()

def trial():
 start=time.process_time();edited=Counter()
 for t in rows:
  k=t['id'];known=claims[k]
  if not (isinstance(known,list) and known):continue
  item,=known;a,b,u=measure(item);assert a==b
  for side,d in enumerate(t['docs']):
   # Locate with the earlier, blind field's unit count; require just one literal span.
   part=item['packet']['pair']['annotation']['groups'][side][0];quote=part['quote'];text=d['text'];assert text.count(quote)==1
   unit=quote.split()[-1];assert unit in ['years','days','jours','ans','dae']
   for replacement in (str(a),str(a+2)):
    v=copy.deepcopy(t);z=v['docs'][side];z['text']=text.replace(quote,replacement+' '+unit);z['sha']=mk(z['text']);z['ref']='EDIT—not a legal source';v['id']='controlled-change'
    task,=process(v);assert task['words']==item['words'] and list(task['loc'])==item['loc']
    expected=[a,b,u];expected[side]=int(replacement);assert measure(task)==tuple(expected)
    altered=replacement!=str(a);edited[side,'magnitude change' if altered else ('digits only' if text!=z['text'] else 'unchanged')]+=1
 print(edited,'CPU',time.process_time()-start)
if __name__=='__main__':trial()
