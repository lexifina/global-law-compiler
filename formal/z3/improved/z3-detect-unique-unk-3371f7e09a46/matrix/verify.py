"""proofimp-z3-20261217-1105
Group root cwd. Per-row operational diagnostics, not admissions or a substitute for official scoring.
"""
from collections import Counter
from pathlib import Path
import gzip,hashlib,json,csv,sys
assert __debug__
H=lambda data:hashlib.sha256(data).hexdigest()
assert H(Path('manifest.jsonl').read_bytes())=='959c707cca860e33c1777434fe10e2b1fe871b29bc2bed9991f4c34e07c80fc5'
load=lambda p:list(map(json.loads,open(p)))
rows=list(map(json.loads,gzip.open('sources.jsonl.gz')));ids=Path('ids').read_text().splitlines()
assert len(ids)==len(set(ids))==78
D=json.load(open('consumers.json'));pool=D['dev']+D['test']
assert len(pool)==343 and sum(len(r['args']) for r in pool)==591
assert all(r['decision']==any(u==v for u,v in r['args']) for r in pool)
assert {tuple(json.loads(a['statement'])) for _,a in rows}=={(x,y,'unique') for r in pool for x,y in r['args']}
first={};raws={};counts=Counter();codes=['L%03d'%j for j in range(1,20)]
page=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n');page.writerow(['id','status','action','q_before','q_after','official_remaining','official_verified',*codes])
for i,(q,a),m,e,t in zip(ids,rows,load('manifest.jsonl'),load('evidence.jsonl'),csv.DictReader(open('reduction/status.tsv'),delimiter='\t'),strict=True):
    assert i==m['original_id']==a['id']==e['id']==q['id']==t['id']
    assert m['action']==t['action']=='retire' and t['status']=='complete' and not m['new_id']
    assert q==m['before']==m['after'] and q['q']==0 and q['version']=='v3' and not q['excellent'] and not any(q['points'].values())
    assert q['remaining']==q['original']==a['codes'].split()==['L004','L008','L014','L017'] and q['verified']==['L012']
    assert set(q['failed'])==set('L001 L002 L004 L005 L006 L015 L016 L017 audit fault search strength unique witness'.split())
    assert {k:v['verdict'] for k,v in m['angles'].items()}==dict(robustness='changes needed',scope='block',generality='block',reuse='block',faithfulness='block')
    z=json.loads(a['evidence']); c=json.loads(a['composition']); x,y,op=json.loads(a['statement']); flag=x==y; sign='unsat' if flag else 'sat'
    assert (x,y,op)==(z['x'],z['y'],'unique') and [x,y]==e['background'] and z['op']==op
    assert e['flag'] is z['b'] is flag and z['answer']==c['result']==t['answer']==sign
    assert c['subject']=='Two fixed natural numbers' and c['direction']=='flag if unsat' and not c['countable']
    assert 'Z3 → expected Lean example' in c['graph'] and 'same pair' in c['graph'] and c['reading']=='Supplied'
    assert c['guard'].startswith('Open:') and q['receipt'] is None and q['strength']=='plain' and e['words']
    assert c['box']==z['box']==z['erased']==c['erased']=='sat' and c['both_signs_if_all_values_freed']
    assert set(z['core'])==({f'a == {x}',f'b == {y}','a != b'} if flag else set())
    assert [set(r) for r in c['core']]==[{'bound1','bound0'} if flag else set()]
    assert z['drops']==['sat']*3 and len(e['drops'])==3
    for j,d in enumerate(e['drops']):
        u,v=d['witness'];assert d['remove']==['a=x','b=y','a!=b'][j]
        assert [u==x,v==y,u!=v]==[not(flag and j==k) for k in range(3)]
    for part in ['left','right','both']:
        ps=e['free'][part];assert {u==v for u,v in ps}=={True,False}
        assert all((part!='left' or v==y) and (part!='right' or u==x) for u,v in ps)
    assert len(e['twins'])==4 and {r['decision'] for r in e['twins']}=={True,False}
    for r in e['twins']:
        (u,v),=r['arg'];assert r['decision']==r['predicted']==(u==v) and r['reject_swapped']
    assert 'wrong op' in e['rejected'] and 'wrong sign' in e['rejected'] and len(e['peer_change_no_pair'])==2
    fixture=e['fixture'];assert fixture['kind']=='generated fixture only'
    path=fixture['path']
    if path not in raws:raws[path]=Path(path).read_bytes()
    data=raws[path]
    assert H(data)==fixture['sha256']
    for k,val in [('operation','1'),('x',str(x)),('y',str(y)),('expected',str(flag).lower()),('example',f'example : check 1 {x} {y} = {str(flag).lower()}')]:
        span=fixture[k];b=data[span['start']:span['end']];assert H(b)==span['sha256'] and b.decode()==val==span['token']
    assert data[:fixture['example']['start']].endswith(f'#eval check 1 {x} {y}\n'.encode())
    rep=first.setdefault(a['statement'],i)
    # A consumer is an OR of keys. Recompute with a single flipped ordered key; also check existence of ANY compatible table with that key reversed.
    def changes(R):
        uses=[r for r in R if [x,y] in r['args']];assert uses
        return sum(any((u==v)!=([u,v]==[x,y]) for u,v in r['args'])!=r['decision'] for r in uses)
    phase='dev' if 'Check_dev:' in i else 'test';flips=changes(pool);local=changes(D[phase]);assert local==e['consumer'][phase]['single_flip_detected'] and flips==e['consumer']['joint']['single_flip_detected']
    forbidden={tuple(k) for r in pool if not r['decision'] for k in r['args']}
    # Greatest possible true-set respecting negatives and the reversed pin. If it fails a positive row, every subset fails.
    def possible(k):return tuple(k) not in forbidden and not (flag and k==[x,y])
    compatible=(flag or (x,y) not in forbidden) and all(any(map(possible,r['args']))==r['decision'] for r in pool)
    assert compatible==e['consumer']['joint']['max_fault_flips']
    scope='solo-hidden' if flips==0 else 'joint-only' if compatible else 'forced'
    status=['pair-only','both-controls','producer-linked','sign-from-Z3','pins-feasible','pins-decide','op-swap-rejected','supplied-pair',('first' if i==rep else 'repeat:'+rep),'unnamed-example',f'{scope}:local={local}:pool={flips}','background-sat','both-in-core' if flag else 'SAT-no-core','shared-pair','no-law-guard','all-needed' if flag else 'SAT-survives-all-drops','plain-equality','fixture-only','freed-both-signs']
    assert len(status)==len(codes) and all(type(n)==int and 1<=n<=999 for n in (x,y))
    counts.update(zip(codes,(s.split(':')[0] for s in status)))
    page.writerow([i,'complete','retire',q['q'],m['after']['q'],','.join(q['remaining']),','.join(q['verified']),*status])
assert len(first)==54 and sum(counts.values())==78*19
for code in codes:print(code,' '.join(f'{tag}={n}' for (k,tag),n in counts.items() if k==code),file=sys.stderr)
