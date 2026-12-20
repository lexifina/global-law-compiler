"""proofimp-z3-20261217-1650
Read-only supplement to gate-sweep1, for first:H7's v3 full-row retirement format.
From improved/z3: nice -n12 /data/lint/venv/bin/python -I -B tools/first_retirement_gate1.py
Run alongside the group's check.sh and a sweep's solver stream comparison, not in place of them.
This does not score proofs. Current official gate or source drift requires manual review.
"""
from pathlib import Path as P
import collections, copy, hashlib, json, re, subprocess, sys
if not __debug__: raise RuntimeError('assertions required')
H=lambda b:hashlib.sha256(b).hexdigest()
root=P.cwd(); std=root.parents[1]/'standard'
g=root/'z3-first-H7-unk-3e55458e48f8'

def current():
    assert H((std.parent/'STANDARD.md').read_bytes())=='75cd1de243ccb3bb9439af2eaafa3312646145934a3fe3cbfcc299a9b3394110'
    assert H((std/'lookup.py').read_bytes())=='ac65c334047b311005c5aaac885335c2e414fda22e497ffffc126bd8ae45c635'
    assert H((g/'SHA256SUMS').read_bytes())=='6c14952bd2fadeb511d39a84b1bb5de3fc44f803a251134c0cefda9b622597ad'
    subprocess.run(['sha256sum','--quiet','-c','SHA256SUMS'],check=True,cwd=g)
    return H((std/'snapshot.json').read_bytes())

def read(f):return list(map(json.loads,(g/(f+'.jsonl')).read_bytes().splitlines()))

def match(i,m,q):
    assert q['kind']=='z3' and q['version']=='v3' and q['family']=='first:H7'
    assert q['id']==m['original_id']==i and m['new_id'] is None and m['action']=='retire'
    assert q['q']==m['q_before']==m['q_after']==0 and not q['excellent']
    assert q['diagnostic']=='plain' and q['remaining']==m['original_codes']==['L014','L018']
    assert q['failed'] and q['verified']==['L012','unique']
    assert m['before']==q==m['after'] and m['points']==q['points']
    assert m['gates']=={k:q[k] for k in ('verified','failed')}
    assert m['destination']=='plain regression only' and m['why'] and m['change']
    assert m['source']=='sources.jsonl#'+i and m['evidence']=='evidence.jsonl#'+i
    assert set(m['diagnostic_only'])=={f'L{j:03}' for j in range(1,20)}
    assert all(m['diagnostic_only'].values())
    roles={'scope','reuse','faithfulness','robustness','generality'}
    assert set(m['angles'])==roles
    for role,a in m['angles'].items():
        assert a['scope']==i and a['evidence']==m['evidence'] and a['attempt'] and a['result']
        assert a['verdict']==('changes needed' if role in ('generality','robustness') else 'block')

def official():
    data=(g/'ids').read_bytes(); assert H(data)=='3e55458e48f8a5eafedfae26300597e869c60e2636ac845fbf84451dbf5ab617'
    ids=data.decode().splitlines();assert ids==sorted('first:H7:H7:'+str(n) for n in range(55))
    q=subprocess.check_output([sys.executable,'-I','-B',str(std/'lookup.py')],input=data,timeout=35)
    attacks=collections.Counter()
    for n,(i,m,row) in enumerate(zip(ids,read('manifest'),map(json.loads,q.splitlines()),strict=True)):
        match(i,m,row)
        # Same five threats as gate-sweep1, plus stale top-level copies and wrong evidence.
        for path,v in [('after.failed',[]),('after.points.binding',1),('after.excellent',True),
                       ('new_id','mutant'),('original_id',ids[n-1]),('gates.failed',[]),('points.search',1),
                       ('evidence','evidence.jsonl#'+ids[n-1]),('angles.scope.verdict','approve'),
                       ('action','retain'),('q_after',80),('diagnostic_only.L018','')]:
            t=copy.deepcopy(m); a=t; *parts,key=path.split('.')
            for j in parts:a=a[j]
            a[key]=v
            try:match(i,t,row)
            except AssertionError:attacks[path]+=1
            else:raise RuntimeError((path,i))
    assert len(attacks)==12 and set(attacks.values())=={55}
    return dict(live=len(ids),rejected=sum(attacks.values()),lookup_sha256=H(q))

def check_archive():
    # Parse producer bytes independently of the generator: the push block number is the query ID suffix.
    raw=(std.parents[1]/'formal-wave/wlform-z3/ev/H7.smt2').read_bytes()
    b=raw.splitlines(keepends=True);assert len(b)==2+55*6
    assert b[:2]==[b'(set-logic ALL)\n',b'(declare-const v Int)\n']
    S={s['id']:s for s in read('sources')};cursor=sum(map(len,b[:2])); points={}; bands=None
    assert len(S)==55
    for n in range(55):
        s=S['first:H7:H7:'+str(n)]; tag,push,line,*tail=b[2+6*n:8+6*n]
        assert push==b'(push)\n' and tail==[b'(check-sat)\n',b'(get-value (v))\n',b'(pop)\n']
        assert tag==f"; {s['label']}\n".encode() and line==s['smt'].encode()+b'\n'
        start=cursor+len(tag)+len(push);cursor=start+len(line)+sum(map(len,tail))
        assert s['span']==[start,start+len(line)-1] and s['line']==5+n*6
        assert s['file_sha']==H(raw) and s['formula_sha']==H(line[:-1])
        if n in [0,54]:continue
        # Ignore supplied signs and only use the point equality and the raw pairs.
        x,=map(int,re.findall(rb'\(= v (\d+)\)',line)); assert x not in points
        runs=[(int(a),int(z)) for a,z in re.findall(rb'\(and \(>= v (\d+)\) \(<= v (\d+)\)\)',line)]
        assert len(runs)==14
        if bands is None:bands=runs
        assert runs==bands
        hits=[i for i,(a,z) in enumerate(runs[1:]) if a<=x<=z]
        assert s['label']==f'{x} -> {hits}';points[x]=hits
    assert cursor==len(raw) and len(points)==53
    # Compute all endpoint ranges consistent with membership facts; no solving or generator calls.
    (low,high),*table=bands; required=set()
    for i,(a,z) in enumerate(table):
        lo,hi=low,high
        positive=[x for x,m in points.items() if i in m];p=min(positive);q=max(positive)
        for x,m in points.items():
            if i in m:continue
            assert x<p or x>q
            if x<p:lo=max(lo,x+1)
            else:hi=min(hi,x-1)
        assert lo==p==a and hi==q==z
        required.update(x for x in (p-1,p,q,q+1) if low<=x<=high)
    basis=json.loads((g/'basis.json').read_bytes())
    assert set(map(int,basis['essential']))==required and set(basis['redundant'])==points.keys()-required
    return dict(raw_blocks=len(S),basis=len(required),redundant=len(points)-len(required))

def stream():
    # Reconstruct keys from actual solver input, not the producer's hash routine.
    lines=iter((g/'inverse.smt2').read_text().splitlines(keepends=True));assert next(lines)=='(set-logic QF_LIA)\n'
    sizes=[]; keys=[]
    for entry in lines:
        assert entry=='(push 1)\n';pre=[];size=0
        for row in lines:
            if row=='(pop 1)\n':break
            if row=='(push 1)\n':
                body=next(lines);assert body.startswith('(assert ')
                assert next(lines)=='(check-sat)\n' and next(lines)=='(pop 1)\n'
                keys.append(H(('QF_LIA\n'+''.join(pre)+body+'(check-sat)\n').encode()));size+=1
            else:
                assert not size and row.startswith(('(declare-const ','(assert '));pre.append(row)
        else:raise RuntimeError('unclosed scope')
        sizes.append(size)
    assert sizes==[3,3,17] and len(set(keys))==23
    outputs=(g/'inverse.out').read_text().splitlines()
    for k,r,out in zip(keys,read('queries'),outputs,strict=True):
        assert k==r['key'] and out==r['expect'] and out in ['sat','unsat'] and r['users']
    return dict(queries=sizes,sat=outputs.count('sat'),unsat=outputs.count('unsat'))

if __name__=='__main__':
    pin=current(); result={**official(),**check_archive(),**stream()};assert current()==pin
    print(json.dumps(result,sort_keys=True))
