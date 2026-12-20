# proof-id: pf-9db98be2c05b
# From w07: PYTHONPATH=../../kit/formal/.deps:$PYTHONPATH nice python replay.py
# Windows transcribed and bounded by a reader. Check against original bytes.
from ledger import *
import z3
import importlib.util
s=importlib.util.spec_from_file_location('arith','formal/run.py'); arith=importlib.util.module_from_spec(s);s.loader.exec_module(arith)
# id, local labels including successors if applicable, number of first label, duplicated token
windows={15:('i i iii iv',1,'i'),30:('a b c c d e f',1,'c'),38:('a b c c d e f g h',1,'c'),56:('1 2 3 3 4',1,'3'),98:('i ii iii iv v vi vi',1,'vi'),105:('i ii ii',1,'ii'),371:('i ii iii v v vi vii viii ix',1,'v'),1706:('48 49 50 50 51 52 53',48,'50'),3:('h i j k k m n',8,'k'),16:('i i iii iv',1,'i'),39:('1 2 3 3 4',1,'3'),108:('3 4 4',3,'4'),282:('3 4 4',3,'4')}
def check(v,first,unique=False):
 z=z3.IntVector('p',len(v));s=z3.Solver();s.add(*[x==y for x,y in zip(z,v)])
 if unique:s.add(z3.Distinct(z)); direct=len(set(v))==len(v)
 else:s.add(z[0]==first,*[y-x==1 for x,y in zip(z,z[1:])]);direct=arith.check(first,v)
 r=s.check();assert r!=z3.unknown and (r==z3.sat)==direct
 return str(r)
def audit(i):
 labels,first,tok=windows[i];w=labels.split();a,d,t=pick(i);seq=parse(t)
 offset=lambda x:len(t[:x.a].encode())+d['start']
 e=next(x for x in seq if offset(x)==a['x']);g=[x for x in seq if x.style==e.style];p=g.index(e);b=p-w.index(tok);assert b>=0
 assert [x.token for x in g[b:b+len(w)]]==w and offset(g[p+1])==a['y']
 assert all((r['x'],r['y'])==(a['x'],a['y']) for r in A[i]);v=[x.n for x in g[b:b+len(w)]]
 assert check(v,first)==check(v,first,True)=='unsat'
 clean=list(range(first,first+len(w))); j=next(k for k,x in enumerate(v) if x!=clean[k]);plant=clean.copy();plant[j]=v[j]
 assert sum(x!=y for x,y in zip(plant,clean))==1 and check(clean,first)==check(clean,first,True)=='sat' and check(plant,first)==check(plant,first,True)=='unsat'
 return dict(id=i,tokens=labels,held=v,sha=d['sha'],offsets=[a['x'],a['y']],clean=clean,one_change=plant,position=j+1,equals_observed=v==plant,results='both successor and distinct: observed unsat, clean sat, one_change unsat')
if __name__=='__main__':
 assert check([1,1],1)==check([1,1],1,True)=="unsat" and check([1,2],1,True)=="sat"
 rows=[audit(i)for i in windows];print('Z3',z3.get_version_string(),len(rows),'windows; identical to single change', [x['id'] for x in rows if x['equals_observed']]);print('separate parents control',check([1,2],1),check([1,2],1),check([1,2,1,2],1));print('gap: consecutive then distinct',check([1,3],1),check([1,3],1,True));Path('controls.jsonl').write_text(''.join(json.dumps(x)+'\n'for x in rows))
