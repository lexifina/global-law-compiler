"""No topic or term selection claims; lock down the weaker lexical proposition."""
from blind_extract import fields
from groups16 import *
from fractions import Fraction
import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):import tally12 as t
load=lambda k:json.load(open(k+'.json'))
D=Path('/data/lint');H=lambda b:hashlib.sha256(b).hexdigest()
def wanted():
 mine={l.split()[0]for l in open('held20.locks')};g=groups()
 a={i for i in t.subset('L014')-t.acc['L014'] if t.d[i]['family'].startswith(('w06:','w01:','w07:','single:'))};assert len(a)==411 and mine=={g[i]for i in a};return a

def atom(p,l,h):
 b=(D/p['file']).read_bytes();assert len(b)==p['size'] and H(b)==p['sha'] and H(b[p['start']:p['end']])==p['span']and p['start']<=l<h<=p['end']
 return dict(file=p['file'],sha=p['sha'],start=l,end=h,hash=H(b[l:h])),b[l:h].decode()

def get(t):
 out=[]
 for f in fields(t):
  v=f['value'];a=len(t[:f['start']].encode());b=len(t[:f['end']].encode())
  if f['role']=='quantity':
   n,u=Fraction(v['value']),v['unit']
   if u=='percent':n/=100;u='share'
  elif f['role']=='number'and isinstance(v,dict)and 'fraction'in v and v['fraction'].split('/')[-1]!='0':n,u=Fraction(v['fraction']),'share'
  else:continue
  out.append((a,b,str(n),u))
 return out

def bind(r):
 i=r['id'];z=[];scope=''
 if 'spans'not in r or r.get('scenario')not in ('printed','point'):return
 if i.startswith('w06'):
  for p,(f,) in zip(r['refs'],r['spans'],strict=True):
   a,_=atom(p,f['start'],f['end']);assert a['hash']==f['sha'];_,s=atom(p,p['start'],p['end']);u,v=f['value'];assert (a['start']-p['start'],a['end']-p['start'],u,v)in get(s);z.append(dict(**a,n=u,unit=v))
  assert [x['n']for x in z]==r['args'][::3]and z[0]['unit']==z[1]['unit'];scope='Supplied locations, lexical quantities only; direction, topic, comparator and match of subjects not independently grounded.'
 elif i.startswith('w01'):
  d=i.split(':')[2];p,=r['refs'];F,=r['spans'];_,s=atom(p,p['start'],p['end']);f=F[0];a,w=atom(p,f['start'],f['end']);assert a['hash']==f['sha'] and w==f['value']
  if d in ['46','30']:
   n,m=r['args'];m=[m]if isinstance(n,list)else m
   for x in fields(s):
    if x['role']!='number':continue
    l=p['start']+len(s[:x['start']].encode());h=p['start']+len(s[:x['end']].encode());v=x['value']
    if l==a['start']and isinstance(v,dict)and 'word'in v:k=v['word']
    elif a['start']<l<h<a['end']and isinstance(v,str):k=int(v)
    else:continue
    loc,u=atom(p,l,h);z.append(dict(**loc,n=k))
   z.sort(key=lambda x:x['start']);assert [x['n']for x in z[:2]]==[3,5]if d=='46'else[x['n']for x in z[:2]]==[4,14]
   assert r['args']in ([[z[0]['n']],z[1]['n']],[z[1]['n'],z[0]['n']]);z=z[:2];scope='First word and first parenthesis, ignoring second duration; no claimed choice of authoritative token.'
  elif i.startswith('w01:sum:')and d in ('25','49'):
   # all parenthesized integers; keep selected positions once exact lexical scan agrees
   first=f['start']+w.encode().index(b'(')+1;l0=first;h0=f['start']+w.encode().index(b')');v0=r['args'][1]
   for x in [dict(start=l0,end=h0,value=v0)]+F[1:]:
    loc,u=atom(p,x['start'],x['end']);n=int(u);assert n==x['value']
    assert any(q['role']=='number' and q['value']==u and loc['start']==p['start']+len(s[:q['start']].encode())for q in fields(s));z.append(dict(**loc,n=n))
   assert [q['n']for q in z[1:]]==r['args'][0];scope='Digit slots conditional on selected leaves and hierarchy; no independent word or hierarchy claim.'
  else:return
 else:return
 return dict(id=i,atoms=z,args=r['args'],scope=scope)

def main():
 a=wanted();w={r['id']:r for r in load('wave5')};out=[];ledger={}
 for i in sorted(a):
  if i.startswith('single:'):ledger[i]='non-law fixture/controls, plain direct6'
  elif (v:=bind(w[i])):out.append(v);ledger[i]='conditional literal proposal'
  elif i.startswith('w07'):ledger[i]='generated control' if 'spans'in w[i] else 'source scope'
  elif i.startswith('w06'):ledger[i]='manual post exposure'if i in load('locations15')else'source scope'
  elif 'spans'not in w[i]:ledger[i]='source scope'
  elif w[i]['scenario']=='printed':ledger[i]='other channel not independently recovered (date or words)'
  else:ledger[i]='generated control'
 print(collections.Counter(ledger.values()),'links',sum(len(x['atoms'])for x in out));ov=[dict(id=x['id'],clear=['L014','L008'],two_readings=True,used=False,search=False,reason=x['scope'],evidence=['READ20.md','wave5.sha','bind20.json'])for x in out]
 for k,obj in [('ledger20',ledger),('bind20',out),('overlay20',ov)]:
  if 'emit'in sys.argv:json.dump(obj,open(k+'.json','x'),sort_keys=True)
  else:assert obj==load(k)
if __name__=='__main__':main()
