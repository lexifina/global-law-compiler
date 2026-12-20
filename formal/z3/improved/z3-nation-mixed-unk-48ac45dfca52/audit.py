"""Read-only supplement for this retirement profile; adapted first_retirement_gate1.
Not an independent receipt. Standard library only, /data/lint/venv/bin/python -I -B.
"""
import collections,copy,hashlib,json,subprocess,sys
from pathlib import Path as P
if not __debug__:raise RuntimeError('assertions required')
g=P.cwd();std=g.parents[2]/'standard';H=lambda b:hashlib.sha256(b).hexdigest()
def read(f):return list(map(json.loads,(g/(f+'.jsonl')).read_bytes().splitlines()))

def match(i,m,q):
 assert q['kind']=='z3' and q['version']=='v3' and q['family']==':'.join(i.split(':')[:2])
 assert q['id']==m['original_id']==i and m['new_id'] is None and m['action']=='retire'
 assert q['q']==m['q_before']==m['q_after']==0 and not q['excellent']
 assert q['diagnostic']=='plain' and q['remaining']==m['original_codes']==q['original']
 assert {'L014','L018'}<=set(q['remaining']) and q['failed'] and q['verified'] in (['L012','unique'],['L012'])
 assert m['before']==q==m['after'] and m['points']==q['points']
 assert m['gates']=={k:q[k]for k in ('verified','failed')}
 assert m['destination']=='plain regression only' and m['why'] and m['change']
 assert m['source']=='sources.jsonl#'+i and m['evidence']=='evidence.jsonl#'+i
 assert set(m['diagnostic_only'])=={f'L{j:03}'for j in range(1,20)} and all(m['diagnostic_only'].values())
 assert set(m['angles'])=={'scope','reuse','faithfulness','robustness','generality'}
 for role,a in m['angles'].items():
  assert a['scope']==i and a['evidence']==m['evidence'] and a['attempt'] and a['result']
  assert a['verdict']==('changes needed' if role in ('generality','robustness') else 'block')

def official():
 data=(g/'ids').read_bytes();assert H(data)=='48ac45dfca52a6ebf427057e1ed5210839eaf7a5512d7a11bdd275d58505cda3'
 ids=data.decode().splitlines();assert len(ids)==len(set(ids))==52
 q=subprocess.check_output([sys.executable,'-I','-B',str(std/'lookup.py')],input=data,timeout=30)
 attacks=collections.Counter()
 for n,(i,m,row) in enumerate(zip(ids,read('manifest'),map(json.loads,q.splitlines()),strict=True)):
  match(i,m,row)
  for path,v in [('after.failed',[]),('after.points.binding',1),('after.excellent',True),('new_id','mutant'),
   ('original_id',ids[n-1]),('gates.failed',[]),('points.search',1),('evidence','evidence.jsonl#'+ids[n-1]),
   ('angles.scope.verdict','approve'),('action','retain'),('q_after',80),('diagnostic_only.L018',''),('original_codes',[])]:
   t=copy.deepcopy(m); a=t;*parts,key=path.split('.')
   for j in parts:a=a[j]
   a[key]=v
   try:match(i,t,row)
   except AssertionError:attacks[path]+=1
   else:raise RuntimeError((path,i))
 assert len(attacks)==13 and set(attacks.values())=={52}
 return dict(live=len(ids),rejected=sum(attacks.values()),lookup_sha256=H(q))

def archive():
 base=std.parents[1]/'formal-wave/wlform-nation/ev';prefix='formal-wave/wlform-nation/ev/'
 S=read('sources');files=set()
 for s in S:
  _,deck,stem,n=s['id'].split(':');name=stem+'.smt2';files.add(name)
  assert s['file']==prefix+name and s['stem']==stem
  b=(base/name).read_bytes();assert H(b)==s['sha']
  if deck=='hours':
   l=b.splitlines(True);assert len(l)==105 and l[0]==s['header'].encode()==b'(declare-const x Int)\n'
   a=int(n)*4+1;push,line,test,pop=l[a:a+4]
   assert (push,test,pop)==(b'(push)\n',b'(check-sat)\n',b'(pop)\n') and int(n)%2==int(s['changed'])
   assert s['line']==a+2 and s['start']==sum(map(len,l[:a+1])) and s['smt'].encode()+b'\n'==line
  else:
   assert stem==deck+str(int(s['changed'])) and n=='0' and not s['header']
   assert s['start']==0 and s['line']==1 and s['smt'].encode()+b'\n(check-sat)\n'==b
  assert H(b[s['start']:s['end']])==H(s['smt'].encode())==s['formula_sha']
 assert len(files)==27
 return dict(files=len(files))

def stream():
 L=iter((g/'grid.smt2').read_text().splitlines(True));assert next(L)=='(set-logic QF_LIRA)\n'
 sizes=[];keys=[]
 for push in L:
  assert push=='(push 1)\n';decl=[];base=[];size=0
  for row in L:
   if row=='(pop 1)\n':break
   if row=='(push 1)\n':
    claims=set(base)
    for x in L:
     if x=='(check-sat)\n':break
     assert x.startswith('(assert ');claims.add(x)
    assert next(L)=='(pop 1)\n'
    keys.append(H(('QF_LIRA\n'+''.join(decl+sorted(claims))).encode()));size+=1
   else:
    assert not size and row.startswith(('(declare-const ','(assert '))
    (base if row.startswith('(assert ') else decl).append(row)
  else:raise RuntimeError('unclosed scope')
  sizes.append(size)
 assert sizes==[7,7,14] and len(set(keys))==28
 a=json.load(open('grid.json'))['questions'];assert set(a)==set(keys)
 outs=(g/'grid.out').read_text().splitlines()
 for n,(k,x) in enumerate(zip(keys,outs,strict=True)):
  assert a[k]['expected']==x and x in ['sat','unsat'] and a[k]['ordinal']==n and a[k]['users']
 return dict(queries=sizes,sat=outs.count('sat'),unsat=outs.count('unsat'))

if __name__=='__main__':
 print(json.dumps({**official(),**archive(),**stream()},sort_keys=True))
