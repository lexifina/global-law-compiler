from grade import *
import tempfile,pathlib,contextlib,io

def checked(file):
 src=sources();keys=json.load(open('predict'))['rows']; issues=[];new=[];defer=[]
 for s in open(file):
  if not s.strip():continue
  head,quote,note=map(str.strip,s.split('|'));k,*row=head.split()
  assert k in keys
  if len(row)==7 and row[-2] in KEYS[-1].split() and row[-1] in KEYS[-2].split() and not(row[-1] in KEYS[-1].split() and row[-2] in KEYS[-2].split()):
   row[-2],row[-1]=row[-1],row[-2];issues.append((k,'mode/start order'))
  if row!=['?'] and not(len(row)==7 and row[0].isdigit() and all(a in b.split() for a,b in zip(row[1:],KEYS))):
   defer.append(k);issues.append((k,'invalid labels')); row=['?']
  new.append(' '.join([k]+row)+' | '+quote+' | '+note)
 # Validate as if outside input; no change to quotes or categories
 with tempfile.NamedTemporaryFile(mode='w',dir='.') as w:
  w.write('\n'.join(new));w.flush(); ans=labels(w.name,src,keys)
 return {k:t for k,t in ans.items() if k not in defer},issues
if __name__=='__main__':
 p=json.load(open('predict'))['rows'];d=byid({k:run(s) for k,s in sources().items()});assert json.loads(json.dumps(d))==p
 a,u=checked('a');b,v=checked('b');g={k:t for k,t in a.items() if k in b and b[k]==t};
 print(json.dumps(dict(edits=[u,v],same=len(g),positive=sum(x!=None for x in g.values()),readerDisagreement={k:[a.get(k,'INVALID'),b.get(k,'INVALID')] for k in d if k not in g},rule=compare(d,g),A=compare(d,a),B=compare(d,b))))
