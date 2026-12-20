from plan import jobs,rp,many
from pathlib import Path as P
import re,json
import reach_check1 as ck
from collections import Counter

def dec(model,h,p):
    assert re.fullmatch(r'\s*\((?:\s*\(x\d+ (?:true|false)\))+\)\s*',model)
    vals=re.findall(r'\(x(\d+) (true|false)\)',model)
    assert [int(i) for i,y in vals]==list(range(len(h)))
    chosen=[q for q,(i,y) in zip(h,vals) if y=='true']
    packed=set(p); hits=Counter(k for q in chosen for k in h[q]);assert hits.keys()==set().union(*h.values())
    assert all(h[q]&packed for q in chosen) and all(hits[k]==1 for k in packed&hits.keys())
    return chosen

def run():
    data=list(jobs());out={};certs=[];ctrl=Counter();total=Counter();profiles=[]
    assert rp.bundle([(h,p) for *_,p,h in data])==P('panel.smt2').read_text()
    empty,*mods=P('panel.out').read_text().split('sat\n');assert not empty
    ctrl['tiny']=ck.small()
    for a,n,e,q,r,v,b,x,f,p,h in data:
        ext=f+(dec(mods.pop(0),h,p) if h else [])
        tree=a in ('chain','fork'); killed=ck.certify(n,e,tree,r,v,b,ext,p)
        assert all(set(ks)==x[t] for t,ks in zip(ext,killed))
        # Test labels and direct replacement only after certificate checking.
        off=list(reversed([(n-1-u,n-1-w) for u,w in e]))
        assignments=[frozenset(),frozenset(range(n))]
        for A in assignments: assert all(i not in A or j in A for i,j in e)
        for s,t in q:
            path,needed,cut=r[s,t];y=path is not None
            assert many.walk(e,s,t)==many.walk(off,n-1-s,n-1-t)==y
            assert many.walk([],s,t)==(s==t)
            # Removing either endpoint demand permits constant assignments.
            assert t not in assignments[0] and s in assignments[1]
            if y:
                assert not many.walk([],s,t)
                if needed:
                    k=needed[0];assert not many.walk(e[:k]+e[k+1:],s,t);ctrl['hit_drop']+=1
                else:ctrl['no_single_cut']+=1
            else:
                assert many.walk(e+[(s,t)],s,t);ctrl['hit_insert']+=1
            ctrl['positive']+=int(y);ctrl['clean']+=1
            ctrl['direction_changes']+=many.walk(e,t,s)!=y
            certs.append(dict(graph=[a,n],query=[s,t],reachable=y,path=path,cut=cut,necessary=sorted(needed),
                words=(f'From {s}, the {len(path)} listed implications force {t}; it cannot be false.' if y else f'Mark exactly the {len(cut)} vertices in the closed set. This makes {s} true and {t} false without breaking any implication.')))
        if tree:root={v:i for i,(u,v) in enumerate(e)};root[0]=None
        for pair,ks in zip(ext,killed):
            k=next(iter(set(ks)&set(p)));s,t=pair
            if tree:
                path=rp.route(e,root,t)
                assert s==0 and k in path
                # Unique incoming edge per non-root; no path can skip that parent.
                assert [e[j][0] for j in path]+[t]==[0]+[e[j][1] for j in path]
            else:assert many.walk(e,s,t) and not many.walk(e[:k]+e[k+1:],s,t)
            ctrl['added_pairs_tested']+=1
        info=dict(edges=len(e),visible=len(v),blind=len(b),masked=len(e)-len(v)-len(b),add=len(ext),residual=len(ext)-len(f))
        profiles.append(dict(graph=[a,n],**info,packing=p,probes=ext,detects=killed,unobservable=sorted(set(range(len(e)))-v-b)))
        total.update(info);out[a,n]=(e,q,r)
    assert not mods
    return out,certs,profiles,dict(controls=dict(ctrl),graphs=dict(total))
if __name__=='__main__': print(run()[-1])
