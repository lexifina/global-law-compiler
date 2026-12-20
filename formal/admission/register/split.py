from pathlib import Path as P
import re,json,hashlib
out=P('proofs/register')
paths='formal/Juris/*.lean formal/*.lean formal/validation/*.lean formal/events/*.lean formal-wave/wlform-lean/evidence/*.lean formal-bulk/*.lean formal-bulk/broad/*.lean kit/formal/*.lean macro/*.lean macro/birth/*.lean detect/bench/*.lean'.split()
def split():
 for p in sorted({p for g in paths for p in P().glob(g)},key=lambda p:('Test' in str(p),'broad' in str(p),str(p))):
  s=p.read_text();sha=hashlib.sha256(p.read_bytes()).hexdigest()
  for m in re.finditer(r'^(?:(?:private|protected) )?(?:theorem|lemma) (\S+)([\s\S]*?)(?=^(?:\S|\Z)|\Z)',s,re.M):
   name=m[1];st,_,pr=m[2].partition(':=');st=' '.join(st.split());k=name if not name.startswith('q_') else st.split('(')[1].split()[0]
   yield dict(id=str(p)+':'+name,path=str(p),sha=sha,line=s.count('\n',0,m.start())+1,name=name,key=k,statement=st,proof=pr.strip())
if __name__=='__main__':
 r=list(split());print(len(r),sum(not a['proof'] for a in r));(out/'lean.json').write_text(json.dumps(r,ensure_ascii=False));(out/'blind.txt').write_text('\n'.join(dict.fromkeys(a['key']+' '+a['statement'] for a in r if not a['name'].startswith('q_')))+'\n');print([a['key'] for a in r if not a['proof']]);print(set(a['key'] for a in r if a['name'].startswith('q_')))
