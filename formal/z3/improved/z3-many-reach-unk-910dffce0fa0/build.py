"""Retirement only. Run here under lint venv, -B."""
from pathlib import Path as P
import subprocess as sp,sys,json,hashlib,collections,copy,os
if not __debug__:raise RuntimeError("assertions required")
import pyarrow as pa,pyarrow.parquet as pq
pa.set_cpu_count(1);pa.set_io_thread_count(1)
from panels import run,many
S=P('../../../standard').resolve();R=S.parent/'register';sys.path.insert(0,str(S))
H=lambda b:hashlib.sha256(b).hexdigest()
J=lambda x:json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False)
L=lambda a:''.join(J(x)+'\n' for x in a)
ids=P('ids').read_text().splitlines(); assert len(set(ids))==len(ids)==154
assert H(P('ids').read_bytes())=='910dffce0fa0677b8ee631567fbf71b581e37abf2167104b2a3f9066aa07a78c'
pins={p:h for h,p in (l.split() for l in P('dependencies').read_text().splitlines())}
def current():
    for p,h in pins.items():assert H(P(p).read_bytes())==h,p
    for p in ('many.jsonl','many.py','sizes.json'):
        assert P(p).read_bytes()==(S.parent.parent/'formal'/p).read_bytes()
    assert (R/'many.jsonl').read_bytes()==P('many.jsonl').read_bytes()
    assert P('joins_deck1.py').read_bytes()==P('../tools/joins_deck1.py').read_bytes()
current()
import score

def table(name):
    z=pq.read_table(R/(name+'.parquet'),filters=[('id','in',ids)],use_threads=False).to_pylist()
    assert len(z)==154 and set(i['id'] for i in z)==set(ids);return {i['id']:i for i in z}

def scores():
    au,ti=table('audit'),table('tiers')
    raw=sp.check_output([sys.executable,'-B',S/'lookup.py'],input=P('ids').read_bytes())
    Q=list(map(json.loads,raw.splitlines()));assert [q['id'] for q in Q]==ids
    for q in Q:
        i=q['id'];v,t=au[i],ti[i]
        assert v['kind']=='Z3' and v['family']==t['family']=='many:reach' and v['grade']=='benchmark'
        assert t['group']=='timing' and v['codes']=='' and t['original']==t['remaining']==[]
        assert 'box' not in json.loads(v['evidence'])
        r=score.row(i,'z3',v['family'],t['remaining'],t['original'],t['group'],{'unique':False},'audit.parquet',score.record([v,t]))
        r.update(digits_only=False,receipt=None,diagnostic='timing',query=None)
        assert r==q and q['version']=='v3' and q['q']==0 and not q['excellent'] and q['failed'] and not q['verified']
    return Q,au,ti

def review(q,i,row,slot,first,cert):
    name,n,m,qs=slot; graph=[name,n];source=[list(p) for p in qs]
    ys=row['ys'];rc=row['rc']; orig=first.get(name+':'+str(n)+':'+row['mode'])
    return dict(original_id=i,new_id=None,status='retired_plain',before_q=q['q'],after_q=q['q'],
        excellent_before=False,excellent_after=False,gates={k:q[k] for k in ('verified','failed','strength','remaining')},
        quality_version=q['version'],points=q['points'],evidence=q['evidence'],original_codes=q['original'],
        action='retire',change='Keep timing only. Use formal/many.py:walk for answers; paths, closed sets and omission probes in this bundle.',
        why='Unconditional implication graph with fixed endpoints reduces exactly to traversal. Supplied graph, no legal guards or independent text joins.'+(' No backend answer; never impute one.' if rc else ''),
        graph=graph,method=m,queries=source,other_timing=orig,source_hash=row['hash'],source_span=cert,
        angles=dict(reviewer='proofimp-z3-20261217-0820',faithfulness='block: graph closure only, not legal dependency',
            reuse='block: many.walk already decides this vector',generality='block: all labelings reduce to one closure',
            robustness='changes needed: historical run incomplete' if rc else 'approve: decided bits match path/cut replay, including reverse renaming',
            scope='block: timing, not admissible law or solver work'),
        benchmark=dict(rc=rc,ys=ys),plain_key=[name,n,row['mode']])

def guard(M,q):
    assert M['original_id']==q['id'] and M['new_id']==None and M['action']=='retire'
    assert M['points']==q['points'] and M['before_q']==M['after_q']==q['q']
    assert M['excellent_before']==M['excellent_after']==q['excellent']
    assert all(M['gates'][k]==q[k] for k in ('failed','verified','remaining','strength'))
    if M['benchmark']['rc']:assert all(y is None for y in M['benchmark']['ys'])

def build():
    Q,au,ti=scores();out,certs,profiles,stats=run();data=P('many.jsonl').read_bytes();lines=data.splitlines(True)
    pos=0;spans=[]
    for l in lines:
        spans.append(dict(start=pos,end=pos+len(l),sha256=H(l),full_sha256=pins['many.jsonl']));pos+=len(l)
    cases={};first={};M=[];tot=collections.Counter();controls=collections.Counter();cache={}
    for m,a,n,mode,e,q in many.cases():
        if m=='walk':continue
        h=many.sha([m,a,n,mode,e,q]);assert h not in cases;cases[h]=(m,a,n,mode,e,q)
    assert len(cases)==154
    for z in Q:
        i=z['id'];k=int(i.split(':')[1]);v=au[i];row=json.loads(lines[k]);assert row==json.loads(v['evidence'])==json.loads(v['statement'])
        m,a,n,c,e,q=cases.pop(row['hash']);assert [m,a,n,c,len(e)]==[row[j] for j in ('m','name','n','mode','edges')]
        es,allq,r=out[a,n];assert es==e and set(q)<=set(allq)
        key=(a,n,tuple(q));ys=[r[x][0]!=None for x in q];assert len(ys)==len(row['ys'])
        if key not in cache: cache[key]=[p for p in q if r[p][0]!=None]
        else:assert cache[key]==[p for p in q if r[p][0]!=None]
        if row['rc']==0:
            assert all(u is w for u,w in zip(row['ys'],ys));tot['returned']+=1;tot['decided']+=len(q)
            if m=='cores':
                paths=[r[x][0] for x in cache[key]];assert len(paths)==len(row['core'])
                for p,b in zip(paths,row['core']):
                    assert len(p)<=b<=len(e);tot['core_sizes']+=1;tot['above_shortest']+=b>len(p)
        else:
            assert row['rc']==-24 and all(y is None for y in row['ys']);tot['no_result']+=1;tot['unknown_bits']+=len(q)
        mk=a+':'+str(n)+':'+c
        card=review(z,i,row,(a,n,m,q),first,spans[k]);guard(card,z);M.append(card)
        first.setdefault(mk,i)
        for label in ('self_admit','erase_gate','rebind','invent_score','invent_id','fill_unknown'):
            b=copy.deepcopy(card)
            if label=='self_admit':b['excellent_after']=True
            if label=='erase_gate':b['gates']['failed']=[]
            if label=='rebind':b['original_id']=ids[(ids.index(i)+1)%154]
            if label=='invent_score':b['points']['binding']=25
            if label=='invent_id':b['new_id']='synthetic'
            if label=='fill_unknown':
                if not row['rc']:continue
                b['benchmark']['ys']=ys
            try:guard(b,z)
            except AssertionError:controls[label]+=1
            else:raise ValueError(label)
    assert not cases and len(cache)==len(first)==44
    stats.update(timings=dict(tot),negative_controls=dict(controls),distinct_pair_vectors=len(cache),distinct_pairs=len(certs))
    stats['by_graph_type']={}
    for label in ['synthetic','index']:
        rows=[p for p in profiles if (p['graph'][0] in ('chain','fork'))==(label=='synthetic')]
        stats['by_graph_type'][label]={j:sum(p[j] for p in rows) for j in ['edges','visible','blind','masked','add','residual']}
    files={'manifest.jsonl':L(M),'scores.jsonl':L(Q),'sources.jsonl':L([dict(audit=au[i],tier=ti[i]) for i in ids]),
        'certificates.jsonl':L(certs),'panels.jsonl':L(profiles),'summary.json':json.dumps(stats,indent=2,sort_keys=True)+'\n'}
    current()
    for f,s in files.items():
        if sys.argv[1:]==['--write']:
            with open(f,'x') as fh:fh.write(s)
        else:assert P(f).read_bytes()==s.encode(),f
    print(J(stats))
if __name__=='__main__':build()
