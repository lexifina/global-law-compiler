"""Check small integer witnesses and all workload uses."""
import sys,operator,re,json,collections
from pathlib import Path as P
sys.path.insert(0,'../../tools')
from bench_steps1 import rules,verify
assert __debug__
# Examples chosen manually, not Z3 models. Unmentioned variables default to zero.
examples={
 'strict':({},'A loop would allow the same rank on both ends.'),
 'walk':({},'A weak last step from rank zero fails to advance even once.'),
 'reinsert':(dict(n=1),'If the old first rank stays zero, the reinserted source ties it.'),
 'indegree':(dict(d=1,b=1),'Subtracting two for the sole arc takes the counter past zero.'),
 'between':(dict(b=1),'The unsorted sequence 0,1,0 hides a duplicate from an adjacency check.'),
 'append':(dict(k=1,n=1,p=True),'Appending the one value already present keeps the distinct count at one, not two.'),
 'division':(dict(n=1,x=99),'Point 99 belongs to band zero. Division by 99 incorrectly returns one.'),
 'index':(dict(n=2,x=100),'Point 100 is in band one, not also in band zero.'),
 'merge':(dict(f=2,a=0,b=1,x=1),'Nested [0,1) cannot erase point 1 already covered by [0,2).'),
 'break':(dict(f=0,n=1,c=1),'The next band [0,1) starts at the frontier. Stopping here invents a hole at zero.'),
 'compress':(dict(k=2,a=1),'After removing slot zero, remaining slot one needs a new index zero.'),
 'distinct':(dict(k=3,a=2,b=1),'Removing zero but renumbering only slot two gives two rows index one.'),
 'step':(dict(d=2,k=1),'After placing one of two rows in the only slot, none remain free.'),
 'construct':(dict(d=1,k=1),'One row fits at index zero; starting at one skips its only slot.'),
 'fold':(dict(p=True),'An empty final block cannot cancel an earlier overloaded block.')}
ops={'not':operator.not_,'and':lambda *xs:all(xs),'or':lambda *xs:any(xs),'xor':operator.xor,'ite':lambda b,x,y:x if b else y,
     '<':operator.lt,'<=':operator.le,'>':operator.gt,'>=':operator.ge,'=':operator.eq,'distinct':operator.ne,
     '+':lambda *xs:sum(xs),'-':lambda a,*bs:a-bs[0] if bs else -a,'*':operator.mul,'div':operator.floordiv}
def ev(s,e):
    tokens=iter(re.findall(r'\(|\)|[^\s()]+',s))
    def term(t):
        if t!='(':return int(t) if t.isdigit() else e[t]
        fn=ops[next(tokens)];args=[]
        for word in tokens:
            if word==')':return fn(*args)
            args.append(term(word))
        raise ValueError('unclosed')
    ans=term(next(tokens)); assert not list(tokens) and type(ans)==bool;return ans

def mutants(cache):
    assert set(examples)==set(cache['tests'])
    for family,label,bg,bad,mut in rules():
        entry,reason=examples[label]; e=dict.fromkeys('abcdjknxf',0);e.update(p=False,true=True);e.update(entry)
        assert [ev(s,e) for s in (bg,bad,mut)]==[True,False,True],label
        assert [cache['results'][i] for i,h in cache['tests'][label][1]]==['sat','unsat','sat']
        print(label,reason)

def cyclic(n,edges):
    # Iterative DFS with full path colors, not indegree peeling or SMT ranks.
    out=collections.defaultdict(list)
    for a,b in edges:out[a].append(b)
    color=bytearray(n)
    for i in range(n):
        if color[i]:continue
        stack=[(i,False)]
        while stack:
            v,done=stack.pop()
            if done:color[v]=2;continue
            if color[v]==1:return True
            if color[v]==2:continue
            color[v]=1;stack.append((v,True))
            stack.extend((j,False) for j in out.get(v,()))
    return False

def plain(w,tab):
    t,src,n=w['task'],w['source'],w['n']
    assert n>=1
    if t=='cycle':
        edges=((i,i+1) for i in range(n-1)) if src=='gen' else ((u,v) for u,v in tab[src]['edges'] if max(u,v)<n)
        return cyclic(n,edges)
    if t=='duplicate':
        a=range(n) if src=='gen' else tab[src]['numbers'][:n]; seen=set();assert len(a)==n
        for x in a:
            if x in seen:return True
            seen.add(x)
        return False
    assert src=='gen'
    if t=='gap':
        # No loop over points: validate actual contiguous endpoints and use division theorem.
        cursor=0
        for i in range(n):
            l=100*i;u=l+100
            if cursor!=l or u!=100*(i+1):raise ValueError('shape')
            cursor=u
        assert cursor==100*n
        return False
    assert t in ('inject','blocks')
    k,g=(n,1) if t=='inject' else (6,n)
    # d=k+1 mandatory applications in every block. Consume actual distinct slots.
    for _ in range(g):
        slots=list(range(k))
        for i in range(k+1):
            if not slots:return False
            slots.pop()
    return True

def profiles(cache):
    source=json.loads(P('../sources.json').read_bytes())
    man={m['original_id']:m for m in map(json.loads,P('../manifest.jsonl').read_bytes().splitlines())}
    calls=collections.Counter();done={}; measured=collections.Counter()
    for r in source['rows']:
        w=r['workload'];uid=r['id'];m=man[uid];t=w['task'];key=(t,w['source'],w['n'])
        assert uid in cache['users']['capacity' if t in ('inject','blocks') else t]
        if key not in done:done[key]=plain(w,source['tables'])
        predicted=done[key];assert predicted is m['plain_prediction']
        if m['measured'] is not None:assert m['measured'] is predicted
        measured[str(m['measured'])]+=1;calls[t]+=1
    assert calls==cache['tasks'] and len(done)==55 and measured=={'True':41,'False':34,'None':10}
    print('profiles',len(done),'alias uses',sum(calls.values())-len(done),'historical',dict(sorted(measured.items())))
if __name__=='__main__':
    c=verify();mutants(c);profiles(c)
