import jp_reconcile as jp
from kit import *
from second import cross
from population import enum

def cases():
    for i,r in jp.records():
        if not (jp.A.read(r['text']) and jp.adapt(r['text'])):continue
        f=jp.align(r);g=f['quorum'];e=f['opener']['end']
        yield i,r,(g['start'],g['end'],'過半数','三分の二以上'),(e,e,'','\n')

def main():
    local={};cache={};texts=set();seen={};short=[];examples=[]
    for i,r,b,s in cases():
        bundle=trial(r,'optimisation',(jp.A.read,jp.adapt),b,s,[[True,5],[True,7]],lambda x:cross(x,cache),local)
        texts.add(sha(r['text']));h=[];summary=[]
        for j,o in enumerate(bundle['trials']):
            a=o['review'];require(a['bound']==enum(j==1)[0],'enum')
            summary.append(dict(role=o['role'],bound=a['bound'],fields_sha=sha(js(o['fields'])),core=a['core'],
                                failed_deletions=[k for k,v in a['deletion'].items()if not v],
                                trace=sha(js(o))))
            h.append(a['runs']['adverse']['sha256'])
        seen.setdefault(h[0],[]).append(i);short.append(dict(i=i,sha256=sha(r['text']),forms=h,summary=summary))
        if i==27:examples.append(bundle)
    print(len(short),'rows',len(texts),'texts',len(seen),'questions',len(cache),'SMTs')
    print(summary[0]);print('one full trace',sha(js(examples)))
    import gzip
    with gzip.open('jp-review.gz','wt') as out:out.write(js(dict(examples=examples,cases=short,cvc5=cache)))
if __name__=='__main__':main()
