"""Optional diagnostic only; never change queue, labels or totals."""
from trial import *
import sys

def draw(a):
    # All YY plus 120 negatives/unclears; independent randomized order within kind.
    key=lambda x:digest('cp.audit.20261216|'+x['group'])
    decoy=sorted([x for x in a if not x['errors']],key=key)[:120]
    return sorted([x for x in a if x['errors']]+decoy,key=lambda x:(x['k'],digest('shuffle|'+key(x))))

def ratings(a):
    d=draw(a);votes=''.join(Path('audit.txt').read_text().split())
    assert set(votes)<=set('YNU') and len(votes)==len(d)
    for x,v in zip(d,votes):x['review']=v

def show(start,n):
    a=inputs();outcomes(a);d=draw(a)
    print('N',len(d),'from',start,'to',min(start+n-1,len(d)))
    for i,x in enumerate(d[start-1:start+n-1],start):
        print(i,x['k'],x['lang'],x['clip'])
if __name__=='__main__':show(*map(int,sys.argv[1:]))
