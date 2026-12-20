"""proofimp-z3-20261217-1925 | cycle 2 supplement."""
from pathlib import Path as P
import sys,collections,json
sys.path.insert(0,'../../tools')
import circle_domain1 as m
from circle_domain1 import wire,H,stamped,hit,C
assert __debug__
mode,=sys.argv[1:];assert mode in ('build','check')
def emit(name,b):
 p=P(name)
 if mode=='check':assert p.read_bytes()==b,name
 else:
  with p.open('xb') as f:f.write(b)

cache=P('../../z3-kit-circle-mixed-620aacac9972/domain-v1')
db=m.projection(); inp=db.data.encode()
assert (cache/'rank.smt2').read_bytes()==inp
out=(cache/'rank.out').read_bytes();assert out==db.answers()
answers=out.decode().splitlines()
for row in db.db.values():row['actual']=answers[row['ordinal']]
assert (cache/'cache.json').read_bytes()==wire(dict(bundle=H(inp),result=H(out),queries=db.db))+b'\n'

def lines(p):return list(map(json.loads,P(p).read_bytes().splitlines()))
g=json.loads(P('../group.json').read_bytes());ids=g['ids'];assert len(set(ids))==len(ids)==399
assert H(('\n'.join(ids)+'\n').encode())[:12]=='ee5c8ac9a122'
src=json.loads(P('../sources.json').read_bytes())['rows'];parent=lines('../manifest.jsonl');audits=lines('../reviews.jsonl')
forms={};uses=C();counts=C();cards=[];manifest=[]
plain=lines('../plain.jsonl');peers=lines('../challenge.jsonl')[1:];by={o['original_id']:o for o in parent}
for i,s,a,v,b,e in zip(ids,src,parent,audits,plain,peers,strict=True):
 assert b['original_id']==i==e['original_id']!=e['other_exact_id']
 assert b['check_id']==a['check_id']==by[e['other_exact_id']]['check_id']
 assert b['fixed_points']==a['fixed_points'] and b['country']==s['cc'] and b['disposition']=='retire'
 assert v['historical']==a['original_codes'] and all(v['review'].values())
 q=s['quality'];assert i==a['original_id']==s['id']==v['id']==q['id'] and s['cc']==v['cc']==a['country']
 assert sorted(v['review'])==['L%03d'%j for j in range(1,20)] and v['status']=='complete'
 assert a['action']==v['decision']=='retire' and a['new_id']==None
 assert q['remaining']==['L014'] and q['q']==0 and q['version']=='v3' and not q['excellent'] and q['diagnostic']=='plain'
 assert a['before']==a['after']=={k:q[k] for k in a['before']}
 assert q['failed'] and q['strength']=='unverified'
 axis,r=s['statement'];key=stamped(r);assert axis==[0,1] and a['check_id']=='plain:bool2:'+key
 if key not in forms:forms[key]=m.compare(r)
 f=forms[key];p=f['base'];assert r==f['rules'] and wire(p)==wire(a['fixed_points'])
 assert m.packed(r)==m.scalar(r)==p;uses[key]+=1;counts.update(f['stats'])
 tr=s['twin']['rules'];x=s['twin']['x'];tp=m.packed(tr)
 assert tp==m.scalar(tr) and hit(p)!=hit(tp) and p[x]!=tp[x]
 assert (a['global_results']['original']=='sat')==hit(p)
 # Legacy query: after release, can H still be true? A SAT original remains possible.
 check={}
 for k,w in f['relaxed']['hit']['release'].items():
  name='free-pair:'+k.split(',')[0][:-5] if ',' in k else k
  check[name]='sat' if hit(p) or w else 'unsat'
 assert check=={k:v for k,v in (a['free']|a['paired']).items() if k not in ('lower','upper')}
 flags={k:[z for z,w in f['relaxed'][k]['release'].items() if w and not f['schema'][k]['release'][z]] for k in ('table','hit')}
 row={k:a[k] for k in ['original_id','new_id','country','action','before','after','source','check_id','why','original_codes']}
 row.update(cycle=2,delta_retired=0,form=key,review='../reviews.jsonl#'+i,peer=e['other_exact_id'],review_hash=stamped(v),parent_hash=stamped(a),
    change='Reaffirm plain check. Test schema-valid alternatives to the exact fixed sets as well as H; see forms.json by form hash.',
    relaxed_only=flags,uses='schema restrictions, not legal premises',twin_hash=stamped(tr),strength=q['strength'])
 manifest.append(row)
assert len(forms)==6
for k,f in forms.items():f['applications']=uses[k]
summary=dict(items=len(ids),labels=len({s['cc'] for s in src}),reaffirmed=399,new_retirements=0,excellent=0,mean_q=0,
 solver=C(answers),stats=counts,distinct=sum((f['stats'] for f in forms.values()),C()),uses=uses,rank_cache_hits=len(answers),
 representatives=[sum(f['representatives'][j] for f in forms.values()) for j in range(2)])
emit('forms.json',wire(forms)+b'\n')
emit('manifest.jsonl',b''.join(wire(o)+b'\n' for o in manifest))
emit('summary.json',wire(summary)+b'\n');print(wire(summary).decode())
