"""Read held excerpts back from the index. No search in a different version if a digest fails."""
from pathlib import Path
from collections import defaultdict
import json,hashlib,re
from held import c
from route import digest,canonical,require

def verify(origins):
 by=defaultdict(list);out={};n=0
 for r in origins:
  for p in r['parts']:by[p['cc'],p['act']].append(p)
 for (cc,act),ps in by.items():
  require(re.fullmatch('[a-z]{2}',cc) and cc not in ('at','cl','au'))
  idx=defaultdict(list)
  for source,file,l,t in c.execute(f"select prov_id,file,label_raw,text from '../../index/{cc}/provisions.parquet' where act_id=?",[act]).fetchall():idx[source,file].append(dict(label_raw=l,text=t))
  for p in ps:
   require(p['field'] in ('text','label_raw'))
   def matches(row):
    f=row[p['field']];a,b=p['start'],p['end']
    return isinstance(f,str) and hashlib.sha256(f.encode()).hexdigest()==p['sha'] and 0<=a<=b<=len(f) and f[a:b]==p['text']
   require(any(matches(r) for r in idx[p['source'],p['file']]),'edition or offsets changed: '+p['source']);n+=1
 for r in origins:
  require(r['id'] not in out);out[r['id']]=digest(r['parts'])
 print(n,'held spans checked in',len(out),'origins,',len(by),'acts')
 return out
if __name__=='__main__':
 import sys
 p=Path(sys.argv[1] if len(sys.argv)>1 else 'validation');d=verify(json.loads((p/'input.json').read_text()))
 (p/'sources.json').write_text(canonical(d))
