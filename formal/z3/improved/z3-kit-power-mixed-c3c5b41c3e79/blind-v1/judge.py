"""Anonymous two-bit prediction scoring; no imports of review or reference code."""
import json,sys
from collections import Counter,defaultdict
assert __debug__
data=json.load(sys.stdin)
gold,streams=data['reference'],data['predictions']
def bits(x):
    assert type(x)==list and len(x)==2 and all(type(i)==bool for i in x)
    return x

def score(pred):
    assert set(pred)==set(gold)
    by=defaultdict(Counter); total=Counter(TP=0,TN=0,FP=0,FN=0)
    for k,(expected,candidates) in gold.items():
        read=bits(pred[k]); want=bits(expected)
        assert len(candidates)==16 and candidates['clean']==want
        for name,value in candidates.items():
            faulty=bits(value)!=want
            flag=value!=read
            bucket=('T' if faulty==flag else 'F')+('P' if flag else 'N')
            by[name][bucket]+=1; total[bucket]+=1
    return dict(counts=total,by_challenge=by,disagree=sum(pred[k]!=gold[k][0] for k in gold))
assert len(streams)==3
sc={code:score(p) for code,p in streams.items()}
# No arbitrary weighting of missed errors versus false alarms.
def dominated(u):
    def loss(x):return [sc[x]['counts'][k] for k in ('FN','FP')]
    return any(loss(u)!=loss(v) and all(i>=j for i,j in zip(loss(u),loss(v))) for v in sc)
json.dump(dict(results=sc,keep=sorted(x for x in sc if not dominated(x))),sys.stdout,sort_keys=True)
