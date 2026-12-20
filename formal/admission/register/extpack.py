import re,json,sys,hashlib
from pathlib import Path as P
sys.path.insert(0,'compose');from run import solve,Linear,Var,Engine,NOT,cvc_check
D=P('compose');R=P('proofs/register');sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest();rows={};pkt=[]
for f in ('Compose.lean','Priority.leanpart','Lia.leanpart'):
 x=re.sub('(?s)/-.*?-/|--[^\n]*','',(D/f).read_text());pkt.append('\n'+f)
 for m in re.finditer(r'^(?:namespace|variable|inductive|abbrev|structure|def|theorem) [^\n]*(?:\n  [^\n]*)*',x,re.M):
  v=m[0].split(' := by')[0].strip();k=v.split(' ')[1]
  if v.startswith('theorem'):
   if f=='Compose.lean':continue
   rows[k]=dict(stmt=v,file=f,sha=sha(D/f));assert v.endswith(tuple('abcdefghijklmnopqrstuvwxyz0123456789)')) or v.endswith(('c','r')),(k,v)
  if not f=='Compose.lean' or not v.startswith(('variable','theorem','def '))or k in 'Term.eval Guard.holds Formula.sat Guard.compile Term.lin total Signed'.split():pkt.append(v)
for i,(name,prefix) in enumerate([('review5/ie.json','voyage:'),('review6/fm.json','special:')]):
 src=D/name;p,zs,bg,_=solve(json.loads(src.read_bytes()));assert bg['result']=='sat';files={f.name:sha(f) for f in D.glob('*.py') if f.stem in sys.modules}
 for j,z in enumerate([z for z in zs if z['question'].kind.startswith(prefix)]):
  q=z['question'];key='Q'+str(len(rows)-11);sl=[p.bg[k][1]for k in z['background_indices']];domain=set().union(*(p.vars(f)for f in sl+[q.f]));ids={v:f'x{k}' for k,v in enumerate(sorted(domain,key=lambda v:v.key()))};names={i:v.key() for v,i in ids.items()}
  def fmt(f):
   if isinstance(f,(list,tuple)):return '('+' '.join([f[0]]+[fmt(y)for y in f[1:]])+')'
   if type(f)==bool:return str(f)
   a=p.atoms[f];v=a.var;w=a.value;assert v
   if isinstance(w,Linear):rhs='('+' + '.join([str(w.constant)]+[str(n)+'*'+ids[b] for n,b in w.terms])+')'
   elif isinstance(w,Var):rhs=ids[w]
   else:rhs=str(w)
   return '('+ids[v]+' '+a.op+' '+rhs+')'
  tests=[fmt(f)for f in sl];stmt='\n'.join([key]+[i+' '+v for i,v in names.items()]+['Facts: '+(' AND '.join(tests) or 'True'),'Ask: '+fmt(q.f)]);pkt.append(stmt)
  pair=[cvc_check(p,sl+[f])for f in [q.f,NOT(q.f)]];vals=[z[u]['result']for u in ['positive','negative']];assert pair==vals and 'unknown'not in vals and z['verdict']=='UNKNOWN'and not z['hit'];print(key,q.kind,q.target,vals,z['signal'],flush=True)
  rows[key]=dict(stmt=stmt,file=name,sha=sha(src),files=files,kind=q.kind,labels=[k for k,f in q.test],target=q.target,primary=z['positive'],inverse=z['negative'],other_solver=pair,controls={k:v['result']for k,v in z.items() if k.startswith(('live','without','slice'))},signal=z['signal'],verdict=z['verdict'],issues=q.issues)
assert len(rows)==27,len(rows)
(R/'extpack.json').write_text(json.dumps(rows));(R/'extpack.txt').write_text('\n'.join(pkt)+'\n')
