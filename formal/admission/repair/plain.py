"""L017 dispatcher. Direct calculation from STATEMENT ONLY. sat is the
truth of the feasibility query, not necessarily the reported hit.
Comparison with the two stored replays is deliberately after evaluation.
"""
from tiers import *
def ints(v):need(all(type(a)is int for a in v),'not integer');return v
def point(z):
 need(len(z)==2 and ints(z)[0]==z[1],'not a singleton');return z[0]
def parsed(p,s):
 m=re.fullmatch(p,s);need(m,'syntax');return list(map(int,m.groups()))
def calc(f,s):
 if f in ['kit:limits','kit:impossible']:
  d,r=json.loads(s);lo,hi=ints(d);need(lo<=hi,'empty')
  if f=='kit:limits':
   need(set(r)=={'a','b','mode'}and r['mode']=='either' and len(r['a'])==len(r['b'])==1,'mode')
   a,b=point(r['a'][0]),point(r['b'][0]);sym={a}^{b}
   sat=any(lo<=i<=hi for i in sym);return sat,sat,[lo,hi,a,b]
  need(set(r)=={'rows'}and len(r['rows'])==2,'shape');a,b=map(point,r['rows']);sat=lo<=a==b<=hi
  return sat,not sat,[lo,hi,a,b]
 if f in ('detect:same','detect:unique'):
  a,b,op=json.loads(s);ints([a,b]);need(f=='detect:'+op,'operation')
  sat=(a==b)==(op=='same');return sat,not sat,[a,b]
 if f=='single:ne':
  s,=json.loads(s);a,b=parsed(r'\(and \(distinct (\d+) (\d+)\)\)',' '.join(s.split()));return a!=b,a!=b,[a,b]
 t=' '.join(s.split())
 if f=='w01:equal':
  a,b=parsed(r'\(and \(= n (\d+)\) \(= n (\d+)\)\)',t);return a==b,a==b,[a,b]
 if f=='w07:distinct':
  ix=re.findall(r'\(= (p__\d+) (\d+)\)',t);vals=[];names=[];expected='(and'
  for j,(name,v) in enumerate(ix):
   need(name=='p__'+str(j),'variable');expected+=f' (= {name} {v})';names.append(name);vals.append(int(v))
  need(len(vals)>1 and t==expected+' (distinct '+' '.join(names)+'))','distinct')
  ok=len(set(vals))==len(vals);return ok,ok,vals
 if re.fullmatch('nation:N[1-4]',f):
  a,b=parsed(r'\(declare-const x Int\) \(assert \(xor \(>= x (\d+)\) \(>= x (\d+)\)\)\)',t)
  # When unequal, min(a,b) is a witness over Int; otherwise identical half-lines.
  return a!=b,a!=b,[a,b]
 raise Reject('not a fixed profile')
def check(r):
 f=r['family'];s=r['statement'];sat,answer,x=calc(f,s);status='sat'if sat else'unsat';e=json.loads(r['evidence'])
 if f.startswith('kit:'):
  a=e['attack'];q=e['record']['question'];y=e['lift']
  need([q['domain'],q['rules']]==json.loads(s)and q['template']==f[4:] and a['trivial'],'join')
  need(a['global_hit'] is answer and status==a['both']==y['second']==y['fixed'],'answer')
 else:
  t,=e['double'];need(t['status']==t['second']==status,'stored replay')
  if f.startswith('detect:'):need(e['answer']==status and e['b']is answer,'flag')
  elif f=='single:ne':need(e['answer']is answer and e['attacks'][0]['status']==status,'ne')
  else:need(e['r']==status,'status')
 return dict(id=r['id'],family=f,query=status,reported=answer,args=x,statement_sha=H(s.encode()),count='withheld'if f.startswith('detect:')else'plain')
def rows():
 import pyarrow as pa,pyarrow.parquet as pq
 pa.set_cpu_count(1);pa.set_io_thread_count(1)
 need(H(Path('base.parquet').read_bytes())=='366c25f91bb490fd7a4708a920ddcd52c443080a935e29ba0527bfa805e1b541','base')
 for r in pq.read_table('base.parquet',columns=['kind','statement','id','evidence','codes','family'],use_threads=False).to_pylist():
  if r['kind']=='Z3':yield r
if __name__=='__main__':
 rr=[check(r) for r in rows() if 'L017'in r['codes'].split()];need(len(rr)==len({x['id'] for x in rr})==4970,'count')
 if sys.argv[1:]==['write']:write('plain.gz',rr)
 need(rr==list(map(json.loads,gzip.open('plain.gz'))),'replay');print(collections.Counter(x['family'] for x in rr),collections.Counter((x['count'],x['reported'])for x in rr))
