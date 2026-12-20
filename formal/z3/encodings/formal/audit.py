"""Read-only replay of the locked Z3 development set. From kit: python -m formal.audit"""
import json,sys,collections,time
from .schema import ROOT,loads,canonical,verify,check,require
from .solver import solve
from .replay import point


def audit_row(row,source,rerun=True):
    lock=loads(row['locked']); saved=loads(row['answer'])
    q=verify(lock,'z3',saved['receipt']); check(q)
    require(saved['id']==lock['id'] and row['template']==q['template'],'identity mismatch')
    for k in ('doc','second'):
        require(row[k]==q[k]==saved[k],k+' mismatch')
        if q[k]:require(bool(source(q[k]).strip()),'blank source')
    x0,x1=q['domain']; t=q['template']; expected=loads(row['point_gold'])
    def replay(side,r):
        data=saved[side]; ranges=data['ranges']; witness=data['witness']
        require(set(witness)==set(ranges),'witness keys')
        for k,w in witness.items():
            if k.startswith('branch:'):require(w is not None,'unreached '+k)
            if w is not None:require(x0<=w<=x1 and point(t,r,w)[k],'bad witness '+k)
            else:require(not ranges[k],'missing witness '+k)
        any_hit=False; all_hit=True
        # Deliberately no cut generation: visit each tick (development fixtures only).
        for x in range(x0,x1+1):
            p=point(t,r,x)
            if p!={k:any(a<=x<=b for a,b in cells) for k,cells in ranges.items()}:
                raise ValueError(f'{side} {x} differs')
            if side=='original' and p['hit']!=any(a<=x<=b for a,b in expected):
                raise ValueError(f'point oracle mismatch at {x}')
            any_hit |= p['hit']; all_hit &= p['hit']
        global_hit=all_hit if t=='impossible' else any_hit
        require(global_hit is data['global_hit'],'global replay mismatch')
        return global_hit
    answer=replay('original',q['rules']); replay('twin',q['twin']['rules'])
    require(answer is row['expected'] and saved['status']==row['status']==('hit' if answer else 'clear'), 'global oracle')
    for c in q['decided']:require(point(t,q['rules'],c['x'])['hit']==c['hit'],'control')
    x=q['twin']['x']
    require(saved['twin_caught'] and point(t,q['rules'],x)['hit']!=point(t,q['twin']['rules'],x)['hit'],'twin')
    if rerun:
        fresh=solve(lock,pin=saved['receipt'])
        if (not fresh['usable'] or any(saved[k]!=fresh[k] for k in ('id','status','twin_caught','readback'))
                or any(fresh[k]['ranges']!=saved[k]['ranges'] for k in ('original','twin'))):
            raise ValueError('fresh run mismatch: '+canonical(fresh))
    return (lock['id'],2*(x1-x0+1))


def audit(rerun=True):
    import pyarrow.parquet as pq
    from links import source
    now=time.monotonic()
    rows=pq.read_table(ROOT/'study.parquet',use_threads=False).to_pylist()
    ids=set(); references=set(); ticks=0; errors=[]
    families=collections.Counter()
    for row in rows:
        try:
            ident,n=audit_row(row,source,rerun)
            require(ident not in ids,'duplicate id')
            ids.add(ident); ticks+=n
            references.update(canonical(row[k]) for k in ('doc','second') if row[k])
            families[(row['family'],row['split'],row['expected'])]+=1
        except Exception as e:
            errors.append(dict(regression=row['locked'],reason=str(e)))
    return dict(ids=len(ids),ticks=ticks,refs=len(references),fresh_z3=rerun,seconds=round(time.monotonic()-now,3),
        counts=[list(k)+[n] for k,n in sorted(families.items())],errors=errors)


if __name__=='__main__':
    import argparse
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('--saved-only',action='store_true',help='omit fresh solver run; still check pins, point replay and controls')
    out=audit(not a.parse_args().saved_only)
    print(json.dumps(out,ensure_ascii=False)); sys.exit(2 if out['errors'] or not out['ids'] else 0)
