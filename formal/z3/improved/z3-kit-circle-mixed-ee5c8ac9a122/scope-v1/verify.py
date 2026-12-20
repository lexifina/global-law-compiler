"""kit:circle retirement inventory and program evidence.
From scope-v1: nice -n12 python3 -B verify.py [--create]
"""
from collections import Counter
from pathlib import Path as P
import ast,hashlib,json,random,re,runpy,sys
assert __debug__ and sys.argv[1:] in ([],['--create'])
sha=lambda b:hashlib.sha256(b).hexdigest()
enc=lambda a:json.dumps(a,sort_keys=True,separators=(',',':'))
def pinned(f,h):
    data=P(f).read_bytes();assert sha(data)==h,f
    return data
base='../../z3-kit-circle-mixed-620aacac9972/validation-v1/'
pinned(base+'general.py','550afbb56e0238898182c0b234d05c990ec32482145f2176428922e71937989b')
pinned(base+'induction.smt2','14901d74035379a240e5dbe57fd598bfc16fa358f67864eb14647a23aafb679d')
raw=pinned(base+'induction.out','20dac4800106f0bea2b48c21773308ad38bf2c8a4e1dfa5e31015fc5aedbfc20').decode()
pinned('../../../../../kit/formal/.deps/bin/z3','1bfaf5bbe81fd0b7800500ee08eef426aaabe18f8b9c4c4c32adffcd72f86cd5')
p='../../tools/plain_circle_a1.py'
pinned(p,'62b36289b8c456a5a320377acb13c2630f687a87cac0a5c996e90ba1e01c99d6')
prog=runpy.run_path(p)
assert re.findall('^(?:un)?sat$',raw,re.M)==['sat','unsat','unsat','sat','sat']
models=re.findall(r'\(\(D #b(..)\)\s+\(O #b(..)\)\s+\(Y #b(..)\)\s+\(N #b(..)\)\s+\(invert (true|false)\)\)',raw)
witnesses={}
for fault,vals,x in zip(['no_first','ignore_flip'],models,[0,1],strict=True):
    d,o,y,n=[int(t,2) for t in vals[:4]]; inv=3*int(vals[4]=='true')
    step=prog['advance'];state=d,o
    clean=step(state,(y,n,inv))
    assert clean==step(state,(y,n & ~y,inv))
    bad=step(state,(y & ~n,n,inv) if fault=='no_first' else (y,n,0))
    mask=1<<x
    for bit in (0,1):
        value=lambda pair: int(bool(((pair[0]*bit)^pair[1])&mask))
        expected=1 if y&mask else 0 if n&mask else value(state)^int(bool(inv))
        assert expected==value(clean)==1 and value(bad)==0
    assert prog['points'](clean)[x]==(1,) and prog['points'](bad)[x]==(0,)
    witnesses[fault]=dict(x=x,state=state,yes=y,no=n,invert=bool(inv),correct=1,faulty=0)
# Load only the two previously pinned implementation definitions. No control rows in their globals.
script=pinned('../challenge.py','cd578b90d873867818f2d077eb96239b132ee42ce7530b509f08a78666a68928')
ns={'run':prog['run']}
for f in ast.parse(script).body:
    if isinstance(f,ast.FunctionDef) and f.name in ('packed','reverse'):
        exec(compile(ast.Module(body=[f],type_ignores=[]),'challenge.py','exec'),ns)
ids=pinned('../ids.txt','ee5c8ac9a12216a810a2de85cf9863caa3499085182e31f7789f1f2ef369963f').decode().splitlines()
M=list(map(json.loads,pinned('../manifest.jsonl','e5b68f721c0110378383c8844089be9c949f6290c74beaeb26fbfdeed4c1a431').splitlines()))
load=lambda f:json.loads(P('../'+f+'.json').read_bytes())
rows=lambda f:list(map(json.loads,P('../'+f+'.jsonl').read_bytes().splitlines()))
G=load('group');assert G['ids']==ids and len(set(ids))==len(ids)==G['items']==399
assert G['group']==P.cwd().parent.name and G['family']=='kit:circle'
header,*refs=rows('challenge');controls=header['controls']
labels=Counter();forms=Counter();tables=Counter();uses=Counter();hist=Counter()
scope=['original_id\tcc\tfamily\tcheck_id\tpoints\tcontrol_set\thistorical\taction\tstatus']
batch=[];peers={};programs={}
for i,m,s,a,r,c in zip(ids,M,load('sources')['rows'],rows('plain'),rows('reviews'),refs,strict=True):
    assert i==m['original_id']==s['id']==a['original_id']==r['id']==c['original_id']
    assert r['family']==G['family'] and r['status']==a['status']=='complete'
    assert r['decision']==m['action']==a['disposition']=='retire' and m['new_id'] is None
    assert sorted(r['review'])==['L%03d'%k for k in range(1,20)]
    assert m['before']==m['after']=={k:s['quality'][k] for k in m['before']}
    assert m['after']['q']==0 and m['after']['remaining']==['L014'] and not m['after']['excellent']
    assert prog['run'](s)==a and a['fixed_points']==m['fixed_points']
    cc=a['country'];assert cc==m['country']==s['cc']==r['cc']
    k=a['check_id'];assert k==m['check_id']=='plain:bool2:'+m['variants']['original']
    programs[i]=k;peers[i]=c['other_exact_id'];code=','.join(sorted(r['historical']))
    tag=c['control_set'];tests=controls[tag];assert sha(enc(tests).encode())==tag
    assert set(tests)=={'clean','front','drop0','drop1'}
    batch.extend((test['steps'],test['expected'],name) for name,test in tests.items())
    table=enc(a['fixed_points']);labels[cc]+=1;forms[k]+=1;tables[table]+=1;uses[tag]+=1;hist[code]+=1
    scope.append('\t'.join([i,cc,G['family'],k,table,tag,code,m['action'],r['status']]))
assert all(i!=j and programs[i]==programs[j] for i,j in peers.items())
assert len(labels)==42 and sorted(forms.values())==[2,5,5,5,141,241]
assert len(tables)==4 and len(uses)==len(controls)==3
random.Random(20261217).shuffle(batch)
inputs=[steps for steps,_,_ in batch]
pred={name:[ns[name](steps) for steps in inputs] for name in ('packed','reverse')}
scores={}
for name in ('packed','reverse','uniqueness_only'):
    counts=Counter(dict(tp=0,fp=0,tn=0,fn=0));misses=Counter()
    for result,(_,expected,kind) in zip(pred.get(name,pred['packed']),batch,strict=True):
        assert expected==result
        flagged=(result!=[[1],[0]]) if name!='uniqueness_only' else any(len(bits)!=1 for bits in result)
        counts[('t' if flagged==(kind!='clean') else 'f')+('p' if flagged else 'n')]+=1
        if not flagged and kind!='clean':misses[kind]+=1
    assert counts==dict(tp=1197,fp=0,tn=399,fn=0) if name!='uniqueness_only' else counts==dict(tp=798,fp=0,tn=399,fn=399)
    scores[name]=dict(counts=counts,missed=misses)
summary=dict(group=G['group'],n=len(ids),status='complete',retired=len(ids),cc=labels,per_encoding=forms,
             per_table=tables,control_set_uses=uses,diagnostics=hist,software_review=scores,
             distinct_test_programs=len({enc(s) for s in inputs}),induction_fault_replay=witnesses)
for f,text in [('scope.tsv','\n'.join(scope)),('counts.json',json.dumps(summary,sort_keys=True,indent=2))]:
    if sys.argv[1:]:
        with open(f,'x') as stream:print(text,file=stream)
    assert P(f).read_bytes()==(text+'\n').encode()
print(enc(summary))
