"""proofimp-z3-20261217-1140
Finite arithmetic comparison only. The 104 omissions are in-design calibration,
not held-out performance. Other error classes do not enter panel construction.
"""
import sys,json,hashlib,collections,itertools
from pathlib import Path as P
from methods import original,extended
sys.path.insert(0,'../../tools')
from sequence_equiv1 import enc,H
from sequence_panel1 import failures
assert __debug__

def variations(f,n):
    def full(x,s):
        N,D=failures([z-s for z in x]);return N if f=='next' else D
    def positive(x,s):return not full(x,s)
    yield 'clean','reference',positive
    if f=='next':
        yield 'clean','reversed traversal',lambda x,s:all(a==b for a,b in zip(reversed(x),range(s+n-1,s-1,-1)))
        yield 'clean','translated',lambda x,s:positive([a+5 for a in x],s+5)
        for j in range(n):
            yield 'omission','N'+str(j),lambda x,s,j=j:not (full(x,s)-{'N'+str(j)})
        yield 'other','starts at one',lambda x,s:positive(x,1)
        yield 'other','distinct instead',lambda x,s:len(set(x))==n
        yield 'other','adjacent inequality',lambda x,s:all(a!=b for a,b in zip(x,x[1:]))
        yield 'other','increasing gaps',lambda x,s:x[0]==s and all(a<b for a,b in zip(x,x[1:]))
        yield 'other','correct endpoints only',lambda x,s:x[0]==s and x[-1]==s+n-1
        yield 'other','wrong step',lambda x,s:x[0]==s and all(b==a-1 for a,b in zip(x,x[1:]))
    else:
        yield 'clean','reversed traversal',lambda x,s:positive(x[::-1],s)
        yield 'clean','translated',lambda x,s:positive([a-7 for a in x],s)
        for j,k in itertools.combinations(range(n),2):
            g='D%d:%d'%(j,k)
            yield 'omission',g,lambda x,s,g=g:not(full(x,s)-{g})
        yield 'other','consecutive instead',lambda x,s:x==tuple(range(s,s+n))
        yield 'other','adjacent inequality',lambda x,s:all(a!=b for a,b in zip(x,x[1:]))
        yield 'other','sorted required',lambda x,s:all(a<b for a,b in zip(x,x[1:]))
        yield 'other','first against rest',lambda x,s:x[0] not in x[1:]
        yield 'other','equal triples only',lambda x,s:all(x.count(a)<=2 for a in x)
        yield 'other','modulo length',lambda x,s:len({a%n for a in x})==n

def score(matrix,labels):
    # No method names, probe counts or contents available to the judge.
    results={}
    for anon,answers in matrix.items():
        assert set(answers)==set(labels) and all(type(a)==bool for a in answers.values())
        c=collections.Counter()
        for key,flag in answers.items():
            kind=labels[key]
            c[kind+('/flagged' if flag else '/clear')]+=1
        results[anon]=dict(c)
    def rank(a):
        d=results[a];return d.get('clean/flagged',0),d.get('other/clear',0),d.get('omission/clear',0)
    order=sorted(matrix,key=rank)
    return {'counts':results,'preferred':[m for m in order if rank(m)==rank(order[0])]}

# Verify the label by exhibiting a distinguishing example for every planted fault,
# including those missed by both. No reviewer sees this witness bank.
def distinguish(fn,f,n):
    r=tuple(range(2,2+n));xs=[r,r[::-1],(2,)*n]
    for j in range(n):
        xs.append(r[:j]+tuple(y+1 for y in r[j:]))
        for k in range(j+1,n):xs.append(r[:k]+(r[j],)+r[k+1:])
    for x in xs:
        expected= x==r if f=='next' else len(set(x))==len(x)
        if expected!=fn(x,2):return [x,2,not expected,expected]
    return None

def views(fn,probes):return [(x,s,fn(x,s)) for x,s in probes]
def key(a):return H(enc(['W07 comparison 1',a]))[:16]
def run():
    source={r['id']:r for r in map(json.loads,P('../plain.jsonl').read_bytes().splitlines())}
    ids=P('../ids').read_text().splitlines();assert list(source)==ids and len(ids)==78
    allkeys={};records=[];covered=[];labels={}
    methods={key(fn.__name__):fn for fn in [original,extended]}
    matrix={k:{} for k in sorted(methods)}
    for panel in json.loads(P('../panel.json').read_bytes()):
        n=panel['n']
        for f in ['distinct','next']:
            subset=[i for i in ids if i.split(':')[1]==f and len(source[i]['values'])==n]
            assert len(subset)==panel['paired'];covered.extend(subset)
            obs=[(tuple(source[i]['values']),source[i.replace(':distinct:',':next:')]['anchor']) for i in subset]
            assert all(source[i]['values']==source[i.replace(':distinct:',':next:')]['values'] for i in subset)
            extra=[(tuple(z+n+1 for z in t['values']),n+1) for t in panel['tests']]
            deck={key([n,f,name]):(kind,name,fn) for kind,name,fn in variations(f,n)}
            assert not set(deck)&set(labels)
            calls={}
            for method,fn in methods.items():
                blinded={k:views(deck[k][2],obs+([] if fn==original else extra)) for k in sorted(deck)}
                calls[method]=fn(f,blinded)
                assert set(calls[method])<=set(deck)
                # Exchange both reviewers on the same probes; disagreements on shared probes invalidate the trial.
                assert calls[method]==(original if fn==extended else extended)(f,blinded)
                matrix[method].update({k:k in calls[method] for k in blinded})
            for k,(kind,name,fn) in sorted(deck.items()):
                witness=distinguish(fn,f,n);assert (witness is None)==(kind=='clean'),(n,f,name)
                labels[k]=kind
                flags={m:calls[m].get(k) for m in matrix}
                for m,flag in flags.items():
                    if flag:
                        x,s,b,t=flag;assert b!=t and fn(x,s)==b and b!=deck[key([n,f,'reference'])][2](x,s)
                records.append(dict(key=k,arity=n,family=f,ids=subset,class_name=kind,case=name,independent_example=witness,flags=flags))
    assert sorted(covered)==ids and collections.Counter(labels.values())=={'clean':30,'omission':104,'other':60}
    verdict=score(matrix,labels)
    swapped=dict(zip(matrix,reversed(list(matrix.values()))));mirror=score(swapped,labels)
    a,b=list(matrix);assert mirror['counts'][a]==verdict['counts'][b] and mirror['counts'][b]==verdict['counts'][a]
    assert len(verdict['preferred'])==len(mirror['preferred'])==1 and verdict['preferred']!=mirror['preferred']
    # Test the judge on a false alarm; zero false alarms takes precedence over recall.
    chosen,=verdict['preferred'];fault={k:t.copy() for k,t in matrix.items()}
    fault[chosen][next(k for k in labels if labels[k]=='clean')]=True
    assert chosen not in score(fault,labels)['preferred']
    verdict.update(methods={m:fn.__name__ for m,fn in methods.items()},items=len(covered),trials=len(records))
    return {'trial.jsonl':b''.join(map(enc,records)),'verdict.json':enc(verdict)}

if __name__=='__main__':
    mode,=sys.argv[1:];assert mode in ['record','check']
    out=run()
    for fn,data in out.items():
        if mode=='record':
            with open(fn,'xb') as dst:dst.write(data)
        assert P(fn).read_bytes()==data
    print(out['verdict.json'].decode().strip())
