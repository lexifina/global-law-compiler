"""software review only. No Z3 calls."""
import sys,os,hashlib,json,collections,gzip,io
from pathlib import Path as P
from functools import lru_cache
if not __debug__:raise RuntimeError('assertions required')
G='z3-single-mixed-unk-2eebc00d8dc7';home=P.cwd();root=P('../../../..').resolve();repair=root/'repair'
assert home.name=='item-review-v1' and home.parent.name==G
H=lambda b:hashlib.sha256(b).hexdigest()
def guard(write=False):
    if write:assert (root/'improved'/'LOCKS'/(G+'.lock')).read_bytes()==b'proofimp-z3-20261217-0640 2026-12-17T07:00:35Z\n'
    assert H(P('../manifest.jsonl').read_bytes())=='75646bfeaded7eb9c4708160e3bb4f75bbcf45adcc9cef2524f322fb83f38fbc'
    assert H(P('../contrast-v1/SHA256SUMS').read_bytes())=='3dca223c3ee74e2bdfd104f6da230a08259d2b0b625bc172ac303b8ec11758ca'
guard()
sys.path[:0]=list(map(str,[repair,root.parent/'formal',root/'improved/z3/tools']))
os.chdir(repair);import direct6 as d;os.chdir(home)
import deck_review1 as dr

def replay(o,r):
    a=dr.logic.typecheck(o,r);b=dr.check(o,a);m=dr.mutant(o,a)
    assert type(b)is type(m)is bool
    return dict(expected=b,wrong_rule=m,caught=b!=m)

@lru_cache(None)
def reduce(cs,types,typed_key):
    z=('and',*cs);D=dict(types)
    if not cs:return {}
    sat,_,w,_=d.reduce6(z,D)
    if not sat:return None
    assert d.calc6(z,w) is True
    return {k:str(v) for k,v in sorted(w.items())}

def core(f,atom):
    z,D=d.parse(f,atom['smt'],'');cs=d.parts(z);types=tuple(sorted(D.items()))
    assert sorted(k[1:-1] if k.startswith("|") and k.endswith("|") else k for k in D)==sorted(atom['search']) and len(cs)==len(atom['drops'])
    def model(js):
        seq=tuple(cs[j] for j in js);return reduce(seq,types,repr(seq))
    universe=list(range(len(cs)));sat=atom['status']=='sat';assert (model(universe) is not None)==sat
    a=sorted(int(s.removeprefix('row_')) for s in atom['core'])
    assert len(a)==len(set(a)) and set(a)<=set(universe)
    if sat:assert not a;return None
    assert a and model(a) is None
    essential=[j for j,b in enumerate(atom['drops']) if b=='sat']
    assert set(essential)<=set(a)
    out=[]
    for order in [a,a[::-1]]:
        keep=a.copy()
        for j in order:
            rem=[k for k in keep if k!=j]
            if model(rem) is None:keep=rem
        assert keep and model(keep) is None
        witnesses={str(j):model([k for k in keep if k!=j]) for j in keep}
        assert None not in witnesses.values() and set(essential)<=set(keep)
        out.append(dict(kept=keep,after_drop=witnesses))
    return dict(recorded=a,full_necessary=essential,forward=out[0],reverse=out[1])

def audit(s,m,y,x,peers):
    i=s['id'];e=json.loads(s['evidence']);o=e['op'];r=e['rows'];a=e['attacks'];v=json.loads(s['composition'])
    assert i==m['original_id']==x['id']==y['id'] and e['answer'] is y['signal']
    assert v['reading']=='Supplied' and not v['countable'] and v['guard'].startswith('Open:')
    assert v['binding'].endswith('not text or edges') and v['box']=='sat (empty)'
    assert s['actual'].startswith('Result '+str(e['answer'])+' on supplied tuples. Needs: ')
    z=[row[:] for row in r];p=x['partition'];j,k=p['at'];w=p['insert']
    if w is None:del z[j][k]
    else:z[j][k]=w
    base=replay(o,r);twin=replay(o,z)
    assert base['expected'] is e['answer'] is not twin['expected']
    assert base['expected']==x['results']['base']['typed'] and twin['expected']==x['results']['tuple']['typed']
    support=y['controls']['controls'][y['controls']['expected_catch_at']];assert support['fault']!=support['actual']
    cores=[core(s['family'],b) for b in a]
    joins=peers[s['statement']];assert i in joins
    fixed=not any(b['search'] for b in a); methods=[q['method'] for q in y['cert']['cert']]
    assert fixed==all(q=='evaluate' for q in methods)
    mask=str(int(base['caught']))+str(int(twin['caught']))
    # Local diagnostics, NOT additional official gate labels. No missing flag means clearance.
    tests={
     'L001':dict(register_claim=s['claim'],actual=s['actual'],limit='Does not establish occurrence in law.'),
     'L002':dict(typed_signals=[base['expected'],twin['expected']],both_reachable=True,
                  archived_negated_query=[b['opposite'] for b in a]),
     'L003':dict(input=v['reading'],shared_conversion=True,control_designed_by_producer=e['stored'] is None),
     'L004':dict(no_label_arguments_to_replay=True,stored=e['stored'],selection_uses_signal=True),
     'L005':dict(typed_joint_case='source rows accepted',background=v['box'],legal_conditions_unverified=v['guard']),
     'L006':dict(supplied_row_count=len(r),answer_withheld=True,claims_not_checked_as_facts=True),
     'L007':dict(rule=o,base_twin_detection=mask,positive_control_for_fault=support['id']),
     'L008':dict(input=v['reading'],bound_as=v['binding'],as_calculation=fixed),
     'L009':dict(raw_statement_sha256=H(s['statement'].encode()),other_ids=[k for k in joins if k!=i]),
     'L010':dict(diagnostic_consumer='verify.py:accept',proof_use='not established; no new proof'),
     'L011':dict(entire_decision_flips=base['expected']!=twin['expected'],stable_wrong_joins=x['same_signal']),
     'L012':dict(feasible_input='typechecked',query_cores=cores,legal_joint_facts='not supplied'),
     'L013':dict(integer_slots=[b['slots'] for b in a],zero_slot_unsat=y['erased_stuck'],
                  binding='printed conjuncts do not bind source facts'),
     'L014':dict(reading=v['reading'],separate_backend_only=v['graph']),
     'L015':dict(symbols=[b['search'] for b in a],open_conditions=v['guard']),
     'L016':dict(unchanged_query_drops=[[k for k,h in enumerate(b['drops']) if h==b['status']] for b in a],
                 unchanged_unit_drops=[k for k,h in enumerate(y['changes']['unit_deletion']) if h is e['answer']]),
     'L017':dict(ground=fixed,methods=methods,plain_replay=True),
     'L018':dict(source_row=m['source_sha256'],held_span='none in input; digest binds record only'),
     'L019':dict(archived_erasure=[b['erased'] for b in a],typed_change=p['at'],replacement=w,opposite=twin['expected'])}
    assert set(tests)==set(m['L_matrix']) and all(u['erased'] in (['sat','sat'],['unsat','sat']) for u in a)
    return dict(id=i,op=o,typ=e['typ'],control=e['stored'] is None,original=base,local_twin=twin,tests=tests)

def read(path):
    return list(map(json.loads,(gzip.open if path.endswith('gz') else open)('../'+path)))

def run():
    ss,mm,yy,xx=map(read,['sources.jsonl.gz','manifest.jsonl','cards.jsonl.gz','contrast-v1/cases.jsonl.gz'])
    peers=collections.defaultdict(list)
    for s in ss:peers[s['statement']].append(s['id'])
    items=[audit(*t,peers) for t in zip(ss,mm,yy,xx,strict=True)]
    assert len(items)==len({s['id'] for s in items})==227
    ops=sorted({s['op'] for s in items});assert len(ops)==31 and len({s['typ'] for s in items})==42
    masks=lambda rows:dict(collections.Counter(s['tests']['L007']['base_twin_detection'] for s in rows))
    total=masks(items); by_op={o:masks(s for s in items if s['op']==o) for o in ops}
    by_kind={k:masks(s for s in items if s['control']==b) for b,k in enumerate(['benchmark','control'])}
    assert sum(by_kind['control'].values())==84
    qs=[q for s in items for q in s['tests']['L012']['query_cores']]; cores=[q for q in qs if q]
    assert len(qs)==230 and len(cores)==122
    counts=dict(ground=sum(s['tests']['L017']['ground'] for s in items),statements=len(peers),
        repeated_ids=sum(len(z) for z in peers.values() if len(z)>1),stored_cores=len(cores),
        stored_members=sum(len(q['recorded']) for q in cores),full_necessary=sum(len(q['full_necessary']) for q in cores),
        smaller=sum(q['forward']['kept']!=q['recorded'] for q in cores),
        differing_order=sum(q['forward']['kept']!=q['reverse']['kept'] for q in cores),
        **{d+'_drop_witnesses':sum(len(q[d]['after_drop']) for q in cores) for d in ['forward','reverse']})
    print(total,by_kind,counts,reduce.cache_info())
    summary=dict(mask_order=['original','local_twin'],overall=total,by_kind=by_kind,by_op=by_op,counts=counts)
    b=io.BytesIO()
    with gzip.GzipFile(mode='wb',fileobj=b,mtime=0) as f:
        for s in items:f.write((json.dumps(s,sort_keys=True,separators=(',',':'))+'\n').encode())
    return {'observations.jsonl.gz':b.getvalue(),'counts.json':(json.dumps(summary,sort_keys=True,indent=2)+'\n').encode()}
if __name__=='__main__':
    assert sys.argv[1:] in ([],['--test'],['--create'])
    for name,blob in run().items():
        if sys.argv[1:]==['--create']:
            guard(True);tmp=P(name+'.new')
            with tmp.open('xb') as f:f.write(blob)
            assert tmp.read_bytes()==blob
            guard(True);os.link(tmp,name);tmp.unlink()
        if sys.argv[1:]!=['--test']:assert P(name).read_bytes()==blob
        print(H(blob),name)
