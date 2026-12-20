# released lock audit of register lift, no promotion
import csv,io,json,gzip,sys,collections,hashlib
from pathlib import Path as P
sys.path.insert(0,str(P('../../tools').resolve()))
from clipcount1 import profile
from union_limits1 import slots,find,challenge
assert __debug__
source=json.load(gzip.open('../sources.json.gz')); states=json.load(gzip.open('../necessity.json.gz'))
assert hashlib.sha256(P('../../../../register/lift.py').read_bytes()).hexdigest()==source['pins']['register/lift.py']
ids=P('../ids').read_text().splitlines(); stats=collections.Counter(); cert={}; lines=[]

def verify(z,m,x,U,V):
    pair=(*U[0],*V[0]);assert all(not (m>>j)&1 or pair[j]==z[j] for j in range(4))
    a,b,c,d=pair;assert a<=b and c<=d
    return ((a<=x<=b),(c<=x<=d))

def evaluate(s,r):
    l,h,a,b,c,d=r['args']; z=(a,b,c,d); assert l<a==b<h and l<c==d<h
    A=((a,b),); B=((c,d),); params=(l,h,'either',A,B); fixed=slots(A,B);names=tuple(fixed)
    lift=s['lift']; core=tuple(sorted(lift['core'])); k=r['key']; hist=states[k]; goal=a!=c
    assert s['domain']==[l,h] and s['rules']==dict(mode='either',a=[[a,b]],b=[[c,d]])
    assert lift['facts']=={u:f'v_{u} == {v}' for u,v in fixed.items()}
    assert core==(() if goal else tuple(sorted(fixed))) and lift['box']=='sat'
    assert lift['fixed']==('sat' if goal else 'unsat')
    attack=challenge(*params,core); assert all(attack['drops'].values())
    if not goal: assert set(attack['minimum_by_deletion'])==set(core)
    masks={}; stable=set(); clipped=0; changed_bits=0
    for m in range(16):
        no,yes,en,ey=profile(l,h,z,m);kept={n for j,n in enumerate(names) if m>>j&1}
        old=hist['tests'][str(m)];bits={j for j,n in enumerate((no,yes)) if n}
        assert bits==set(map(int,old['outcomes'])) and int(goal) in bits
        assert bits=={j for j,n in enumerate((no-en,yes-ey)) if n}
        if len(bits)==1: stable.add(m)
        win=find(*params,kept,());assert bool(win)==bool(yes)
        if win:
            x,U,V=win;assert l<=x<=h and sum(verify(z,m,x,U,V))==1
        assert (old['changed_table'] is not None)==(m!=15)
        if m!=15:
            # Explicitly extend any unlocked endpoint by 1. Marks strictly
            # interior ensure the moved point is in the domain. This toggles
            # one side, hence XOR and the directed table at that point.
            j=next(i for i in range(4) if not m>>i&1); values=list(z)
            x=values[j]+(-1 if j%2==0 else 1); values[j]=x
            new=verify(z,m,x,[values[:2]],[values[2:]])
            assert l<=x<=h and (sum(new)%2)!=((x==a)^(x==c))
        if m.bit_count()==3:
            j=next(i for i in range(4) if not m>>i&1)
            assert lift['drop'][names[j]]==('sat' if yes else 'unsat')
            changed_bits+=len(bits)-1
        clipped+=en+ey
        masks[str(m)]=[no,yes,en,ey]
    minima=sorted(m for m in stable if all(n==m or n&m!=n for n in stable))
    assert minima==hist['minimal_hit_masks']==r['minimal_hit_masks'] and hist['minimal_table_masks']==[15]
    assert (masks['0'][2],masks['0'][3])==(1,(h-l+1)*(h-l+2))
    stats.update(dict(single_change=changed_bits,extra_classes=clipped,profile_count=16,affected_masks=sum(bool(c or d) for _,_,c,d in masks.values()),minimal_core=int(not goal)))
    record=dict(args=r['args'],masks=masks,minimum=minima)
    assert cert.setdefault(k,record)==record
    return [r['id'],k,','.join(map(str,minima)),15,changed_bits,clipped,'retired']
for i,s,r in zip(ids,source['rows'],map(json.loads,open('../plain.jsonl')),strict=True):
    assert i==s['id']==r['id']; lines.append(evaluate(s,r))
assert len(lines)==258 and len(cert)==184 and set(cert)==set(states)
assert stats['minimal_core']==250 and stats['single_change']==1000
out=io.StringIO();w=csv.writer(out,delimiter='\t',lineterminator='\n');w.writerow('id key minimal_hit_masks minimal_directed_mask single_changes extra_classes disposition'.split());w.writerows(lines)
files={'range.tsv':out.getvalue().encode(),'classes.json.gz':gzip.compress((json.dumps(cert,sort_keys=True,separators=(',',':'))+'\n').encode(),mtime=0)}
for name,v in files.items():
    if sys.argv[1:]==['stage']:
        with open(name+'.new','xb') as f:f.write(v)
    else: assert sys.argv[1:]==['check'] and P(name).read_bytes()==v
print('All integer endpoint profiles',len(lines),'items',len(cert),'states',dict(stats),'changed outcomes 0')
