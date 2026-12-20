"""Direct evaluator on frozen register syntax only. No legal or score claims."""
from reduce_kit import verify
from plain import *
from fractions import Fraction

Q=lambda b:'sat'if b else'unsat'
def fixed(f,s):
 if f in ('w01:equal','w07:distinct','detect:same','detect:unique'):return calc(f,s)
 if f.startswith('detect:'):
  a,b,op=json.loads(s);ints([a,b]);need(f=='detect:'+op,'operation')
  sat={'bounded':1<=a<=b,'future':a>=b}[op];return sat,not sat,[a,b]
 t=' '.join(s.split())
 if f=='w01:replay':
  v,n=parsed(r'\(and \(= n (\d+)\) \(>= n 1\) \(<= n (\d+)\)\)',t)
  return 1<=v<=n,1<=v<=n,[v,n]
 if f in ('w07:next','w01:sum'):
  vals=re.findall(r'\(= p__\d+ (\d+)\)',t)
  # Next formula's final direct equality binds p__0 again (required first label).
  if f=='w07:next':target=vals.pop()
  else:target=re.search(r' (\d+)\)\)$',t)[1]
  need(len(vals)>=(1 if f=='w01:sum'else 2),'arity');names=['p__'+str(i)for i in range(len(vals))]
  expected='(and'+''.join(f' (= {name} {v})'for name,v in zip(names,vals,strict=True))
  vv=list(map(int,vals));x=int(target)
  if f=='w07:next':
   expected+=f' (= p__0 {target})'+''.join(f' (= (- {b} {a}) 1)'for a,b in zip(names,names[1:]))
   sat=vv==list(range(x,x+len(vv)))
  else:
   expected+=' (= (+ '+' '.join(names)+') '+target+')';sat=sum(vv)==x
  need(t==expected+')','bindings');return sat,sat,[vv,x]
 need(f=='w06:real','family')
 num=r'(\d+\.0|\(/ \d+\.0 \d+\.0\))'
 m=re.fullmatch(r'\(and \(= '+num+r' x\) \(([<>]=) \1 x\) \(([<>]) '+num+r' x\)\)',t)
 need(m,'rational syntax');v,a,b,w=m.groups();need((a,b) in [('<=','>'),('>=','<')],'direction')
 def rat(u):
  parts=re.findall(r'(\d+)\.0',u);need(len(parts)in (1,2),'fraction');return Fraction(*map(int,parts))
 x,y=map(rat,(v,w));sat=x<y if a=='<='else x>y;return sat,sat,[str(x),a,b,str(y)]

def wave(r):
 f,s=r['family'],r['statement'];sat,answer,args=fixed(f,s);status=Q(sat)
 e=json.loads(r['evidence']);d,=e['double'];need(d['status']==d['second']==status,'replays')
 if f.startswith('detect:'):
  need([e['x'],e['y'],e['op']]==json.loads(s)and e['answer']==status and e['b']is answer,'label');route='withheld'
 else:
  need(e['formula']==s and e['r']==status and e['opp']==Q(not sat)and e['box']=='sat','wave');route='plain'
 return dict(id=r['id'],family=f,statement_sha=H(s.encode()),args=args,query=status,reported=answer,count=route)

def routed():
 old={r['id']:r for r in map(json.loads,gzip.open('plain.gz'))};cells=iter(map(json.loads,gzip.open('cells.gz')))
 for r in rows():
  f,i=r['family'],r['id'];before='L017'in r['codes'].split();prev=old.pop(i,None);need(before==(prev is not None),'historical')
  if f.startswith('kit:'):
   d,z=json.loads(r['statement'])
   if f=='kit:outcomes':need(all(len(a['rank'])==len(z['order'])for a in z['rows']),'rank widths')
   if f=='kit:chain':need(not set(z['nodes'])&{'live','dead','unknown'},'terminal nodes')
   entry=verify(r);need(entry==next(cells)and entry['prior_L017']is before,'cells')
   entry.pop('cells');entry['count']='plain'
  elif f.startswith(('w01:','w06:','w07:','detect:')):entry=wave(r)
  elif before:entry=check(r)
  else:continue
  if prev:need(all(entry[k]==prev[k]for k in ['family','query','reported','statement_sha','count']),'v2 disagreement')
  entry['prior_L017']=before
  yield entry
 need(not old and next(cells,None)is None,'orphans')
if __name__=='__main__':
 rr=list(routed());need(len(rr)==len({e['id']for e in rr})==9239,'count')
 if sys.argv[1:]==['write']:need(not Path('route4.gz').exists(),'immutable');write('route4.gz',rr)
 need(rr==list(map(json.loads,gzip.open('route4.gz'))),'route replay')
 print(collections.Counter((a['count'],a['prior_L017'],a['query']) for a in rr),collections.Counter(a['family']for a in rr if not a['prior_L017']))
