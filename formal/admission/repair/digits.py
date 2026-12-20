"""Reconcile an already sealed two-slot transcription. Restrict claim
strictly to digit runs at the specified character positions, no assertion
about correspondence of slots, quantities, roles or the law.
"""
from plain import *
import ast,dataclasses
from blind_extract import literal
if not __debug__:raise RuntimeError('assertions required')
W=Path('../../waves/w05') if Path('../../waves/w05').exists()else Path('.')
B=W/'formal' if W!=Path('.')else W
def pin(p,h):
 need(H(p.read_bytes())==h,str(p));return p
def load(f,h):return list(map(json.loads,gzip.open(pin(Path(f),h))))
def original():
 # Extract just the class, tokenizer, and chooser; capture the arguments
 # *before* q or the solver exists. Never import the solver.
 g=dict(dataclass=dataclasses.dataclass,re=re);out=[]
 for p,h,n in [(W/'base.py','5297bd1df5797f13d13de7772d59f59c18edeb9a37c216d731c92398287ef1e6',{'N','tokens'}),
   (B/'zcheck.py','00c6343b59f585b475f1696e67fac8cda5c4c93c109eb55b750a45a53fe32437',{'find'})]:
  script=ast.parse(pin(p,h).read_text());script.body=[a for a in script.body if getattr(a,'name',None)in n]
  exec(compile(script,str(p),'exec'),g)
 def choose(a,b):
  out.clear();g['check']=lambda x,y,p:out.append((x,y));g['find'](a,b,None,None);need(len(out)==1,'chooser abstained');return out[0]
 return g['tokens'],choose
tokens,choose=original()
def digest(o):return H(json.dumps(o,sort_keys=True,ensure_ascii=False,separators=(',',':'),allow_nan=False).encode())
def validate_record(v,i,locks):
 need(v==locks[i],'producer lock');r={k:v[k] for k in ('version','kind','engine','question')}
 need(digest(r)==v['id'] and digest([v['locked_at'],r])==v['receipt']and i=='kit:'+v['receipt'],'digest')
 return v['question']
def stream(u,doc):
 t=u['text'];s=u['source'];ref=s['locator'];b=t.encode();need(s['origin']=='reader' and s['reader']=='enumerate-v1','origin')
 need(ref['start']==0 and len(b)==ref['size']==ref['end']and H(b)==s['sha256']==ref['sha']==ref['span'],'whole')
 need(all(ref[k]==doc[k]for k in ('file','sha','start','end')),'wrong side')
 a=tokens(t);fs=[f for f in u['fields']if f['role']=='number'and type(f['value'])is str]
 need(len(a)==len(fs),'stream length')
 for z,f in zip(a,fs):
  m,n=f['start_byte'],f['end_byte'];v=f['value'];need((z.a,z.b)==(f['start'],f['end']),'offsets')
  need(m==len(t[:z.a].encode())and n==len(t[:z.b].encode())and b[m:n]==v.encode(),'bytes')
  need(t[z.a:z.b]==v and v.isdecimal() and int(v)==z.v,'reading')
 return a,fs
def side(u,z,f):
 a=u['source']['locator'];p=f['start_byte'];n=f['end_byte'];b=u['text'].encode()[p:n]
 return dict(file=a['file'],sha=a['sha'],start=p,end=n,span=H(b),key=u['source']['source_key'],char=z.a,index=z.idx,printed=b.decode(),original=z.v,second=int(f['value']))
def reconcile(x,q,u,v):
 a,fa=stream(u,q['doc']);b,fb=stream(v,q['second']);i,j=choose(a,b)
 l=side(u,i,fa[i.idx]);r=side(v,j,fb[j.idx]);A,B=l['second'],r['second']
 need(q['scope']==f'Candidate integer transcription for {i.role()} at character {i.a} against character {j.a}, if homologous. Accept exactly {A} and {B} respectively. Not legal eligibility.','scope')
 need(q['hit']=='One candidate integer fits only one rendition' and q['unit']=='printed integer','claim')
 need(q['domain']==[0,max(A,B)+2+int(A==B)] and q['rules']==dict(mode='either',a=[[A,A]],b=[[B,B]]),'operands')
 t=check(x);need(t['reported']==(A!=B),'plain result')
 return dict(id=x['id'],sides=[l,r],different=t['reported'],domain=q['domain'],domain_basis='test range [0,max(A,B)+2+[A=B]]; all operands inside; not law')
def sources():
 fs=load('literals.gz','4b7d37be50228831188eee4e4c05239b081ff526a081c88f66f06563f7fd3d08')
 return {x['source']['source_key']:x for x in fs}
def batch():
 links={x['id']:x['keys'] for x in load('link.gz','e3a7c6eaf4f3322cac2cb3222a8f8a6d962786ebc26a17ef793e484964a2971c') if x['channel']=='whole' and 'keys'in x}
 refs=sources();locks={'kit:'+x['receipt']:x for x in load(B/'discovery.lock.gz','88aee8bfa9b135345c6e1f4f16fba2b708ccc1e8c1a569ef5e4a592763f712ed')}
 for x in rows():
  i=x['id']
  if i not in links or i not in locks:continue
  need(x['codes']=='L014 L017','codes');q=validate_record(json.loads(x['evidence'])['record'],i,locks)
  try:yield reconcile(x,q,*[refs[k] for k in links[i]])
  except Reject as e:yield dict(id=i,reason=str(e))
def propose(d,line):return dict(id=d['id'],clear=['L014'],two_readings=True,used=False,search=False,reason=f'Digits row {line}: agree on full decimal streams, two stated positions only. Roles, slot match and legal significance NOT tested. Plain inequality.',evidence=['digits.gz','freeze.sha','digits.py','plain.gz'])
def replay(f,rs):
 if sys.argv[1:]==['write']:write(f,rs)
 need(rs==list(map(json.loads,gzip.open(f))),'drift '+f)
if __name__=='__main__':
 d=list(batch());print(len(d),collections.Counter(v.get('reason',v.get('different'))for v in d))
 p=[propose(x,n) for n,x in enumerate(d,1)if 'sides'in x]
 replay('digits.gz',d)
 if sys.argv[1:]==['write']:dump('overlay2.json',p)
 need(p==json.loads(Path('overlay2.json').read_text()),'overlay mismatch')
