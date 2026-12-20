"""Binary presence against the frozen first reading, not correctness of a value."""
from pathlib import Path
from collections import Counter,defaultdict
import csv,hashlib
import pyarrow.parquet as pq
from .engine import extract

DIR=Path(__file__).parent/'audit'
G={'germanic':'en de nl','romance':'fr es pt it ro','slavic':'ru uk pl cs','turkic':'tr','uralic':'hu','semitic':'ar','sinitic':'zh','japonic':'ja','koreanic':'ko','austronesian':'id','austroasiatic':'vi','hellenic':'el'}
KEY=dict(zip('NPLDWTRFXAQM','number pair limit date weekday deadline reference definition repeal amendment quote duty'.split()))
SHA=['70498c2b976d09ca037088a04631e6a10c4988863bf0a0c1db1b2e75053c3e89','da03227ae6ca9aab7b1ae2832c44ba7857515c26f8e9312afbd4f8b7bdf041f8','b962560f9afb8beb880834b09af56d7b2d523dc9845fa340f4e8030ac475377a']


def sample():
    for i,h in enumerate(SHA,1):
        f=DIR/f'draw{i}.parquet';assert hashlib.sha256(f.read_bytes()).hexdigest()==h
        labels={}
        for ln in (DIR/f'readings{i}.txt').read_text().splitlines():
            l,*obs=ln.split();assert len(obs)==50,(l,len(obs))
            for j,codes in enumerate(obs):
                assert all(x in KEY or x=='-' for x in codes)
                labels[f'{l}{j:02d}']=set(codes)-{'-'}
        for r in pq.read_table(f).to_pylist():yield r,labels.pop(r['id'])
        assert not labels


def score(guarded=False):
    from .review import reviewed
    predict=reviewed if guarded else extract
    prefix='guarded_' if guarded else ''
    n=Counter();cm=defaultdict(Counter);errors=[]
    for r,truth in sample():
        l=r['id'][:2];fam=next(f for f in G if l in G[f].split())
        rows=predict(r['text'],doc=r['doc']);pred={x for x,k in KEY.items() if any(a['kind']==k for a in rows)}
        if pred!=truth:errors.append((r['id'],''.join(sorted(pred-truth)),''.join(sorted(truth-pred))))
        for g in (l,fam,'ALL'):
            n[g]+=1
            for x in KEY:
                res=('t' if (x in truth)==(x in pred) else 'f')+('p' if x in pred else 'n')
                cm[g,KEY[x]][res]+=1;cm[g,'ALL'][res]+=1
    assert n['ALL']==1050
    with open(DIR/(prefix+'scores.csv'),'w') as f:
        w=csv.writer(f);w.writerow(['language_or_group','n','type','tp','fp','fn','tn','precision','recall'])
        for g in list(G)+sorted(x for x in n if x not in G):
            for k in ['ALL',*KEY.values()]:
                c=cm[g,k];a,b,d,t=map(c.__getitem__,('tp','fp','fn','tn'))
                m=[g,n[g],k,a,b,d,t,f'{a/(a+b):.3f}' if a+b else '-',f'{a/(a+d):.3f}' if a+d else '-'];w.writerow(m)
                if g=='ALL' or k=='ALL' and g in G:print(*m)
    with open(DIR/(prefix+'disagreements.csv'),'w') as f:
        w=csv.writer(f);w.writerow(['id','extra','missed']);w.writerows(errors)
    print(len(errors),'provisions with presence disagreements')
if __name__=='__main__':
    import sys
    score('--guarded' in sys.argv)
