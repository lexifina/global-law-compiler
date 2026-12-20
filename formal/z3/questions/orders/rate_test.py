from follow import *
from regress import small, families, time, json, resource, random
from collections import Counter

def brute(g,sign):
    ok=[False,False]
    for x in product([True,False],repeat=len(g)):
        if any(x[v]==any(x[u] for u in g[v]) for v in range(len(x))):continue
        ok[any(x[v] and x[u] and sign[v]!=sign[u] for v in range(len(x)) for u in range(v))]=True
    return rate(ok)

def run():
    start=time.process_time();R=random.Random(352150)
    def bits(n):return [bool(R.getrandbits(1)) for _ in range(n)]
    results=Counter()
    for g in small():
        n=len(g);s=bits(n);d=[R.randrange(5) for _ in g]
        k=brute(g,s);m,c=compare(g,s,'winners');assert c==k,(s,g,c,k)
        j,h=compare(g,s,'all');m2,f=compare(g,s,'either')
        assert h in ('all','none')
        assert (h=='all')==any(not g[i] and not g[j] and s[i]!=s[j] for i in range(n) for j in range(n))
        assert f==(k if k==h else 'unknown')
        full=[[u for u in range(n) if d[u]>i] for i in d]
        assert compare(full,s,'either')[1]==dense(d,s)==brute(full,s)
        results[m+' '+c]+=1
    # Empty support, forced mixed despite alternate winners; unknown if the law
    # has no settled convention; opposite low ranks may be inoperative.
    assert compare([[1],[0],[],[]],[True,False,True,False],'winners')[1]=='all'
    assert compare([[],[0],[1]],[True,False,False],'either')[1]=='unknown'
    assert compare([[],[0],[1]],[True,False,True],'either')[1]=='none'
    assert compare([[0]],[True],'winners')[1]=='no assignment'
    assert compare([[]],[1],'all')[1]=='unknown'
    print(json.dumps(dict(test=results,cpu=time.process_time()-start)))
    for n in [16,1024,4096,8192,16384,262144]:
        for name,g in families(n):
            s=bits(n);t=time.process_time();m,c=compare(g,s,'winners');sec=time.process_time()-t
            print(json.dumps(dict(shape=name,n=n,route=m,verdict=c,cpu=sec,rss=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)),flush=True)
            if m=='project':
                assert name not in ('pairs-empty',) or c=='no assignment'
                if name=='cycle':
                    a=[len(set(s[k::2]))==2 for k in (0,1)]
                    assert c==rate([not all(a),any(a)])
        d=[R.randrange(500) for _ in range(n)];s=bits(n);t=time.process_time();z=dense(d,s)
        print(json.dumps(dict(shape='all higher',n=n,verdict=z,cpu=time.process_time()-t,rss=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)))
if __name__=='__main__':run()
