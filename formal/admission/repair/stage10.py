"""Raw held addresses from pointers; isolate reader from historical questions."""
from receipts import *
from first7 import save
C=dict(zip('dk es hr hu it lu si sk'.split(),'denmark spain croatia hungary italy luxembourg slovenia slovakia'.split()))
def cases():
 path=['waves/w11/formal/discover.locks.gz']
 return [dict(id=i,doc=q['doc'],second=q['second'])for ps,i,q,m in targets()if ps==path and m]
def raw(d):return 'corpora/'+C[d['cc']]+'-law/'+d['file']
META='intl/corpora/eu-legislation/metadata.jsonl'

def local(d):
 f=raw(d);b=held(f);n=d['end'];need(d['start']==0 and len(b)-n<=400,'normalization length')
 j,=[i for i in range(len(b)-n+1)if H(b[i:i+n])==d['sha']]
 return dict(file=f,**anchor(dict(sha=H(b),start=j,end=j+n),b),cc=d['cc'],content=b[j:j+n].decode())

def register(wanted):
 b=register_bytes();h=H(b);out={}
 # Restrict to lines beginning with the instrument identifier.
 for m in re.finditer(rb'(?m)^\{"celex":"(3\d{4}L\d{4})",',b):
  k=m[1].decode();
  if k not in wanted:continue
  need(k not in out,'multiple lines')
  a=m.start();e=b.index(b'\n',a);s=b[a:e];d=json.loads(s)
  need(k==d['celex'] and not blocked(d['title']),'edition')
  out[k]=dict(file=META,sha=h,size=len(b),start=a,end=e,span=H(s),content=s.decode())
 need(set(out)==wanted,'register incomplete');return out

def prepare():
 docs={};wanted=set();skip=[]
 for q in cases():
  d=q['doc'];f=raw(d)
  try:docs[f]=local(d)
  except Reject as e:
   need(str(e)=='heading','not in scope');skip.append(q['id']);continue
  wanted.add(q['second']['act_id'])
 need(len(skip)==1,'scope exclusion')
 return dict(local=docs,eu=register(wanted))
if __name__=='__main__':save('source10.json',prepare())
