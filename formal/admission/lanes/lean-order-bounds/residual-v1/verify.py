"""Read-only except initial exclusive publication. Run inside residual-v1."""
from pathlib import Path as P
from hashlib import sha256
from collections import Counter
import gzip,os,json,re,subprocess as sp,sys
assert __debug__ and sys.argv[1:] in [[],['--seal'],['--preview']]
mode=sys.argv[1:]; candidate='Residual.lean:residual_spec'
parent='3c5bca330c7bb6b2379fc39509593d4d79f95b00f96e6492eda4977739774a3d'
lock=P('../../../LOCKS/lean-order-bounds'); manifest=P('manifest.jsonl')
def h(p):return sha256(P(p).read_bytes()).hexdigest()
def pin():
    assert h('../manifest.jsonl')==parent
    assert [h(f'../{t}SHA256SUMS') for t in ('','challenge-v1/','challenge-v2/')]==[
        '2b719794751742dd0179051aefd5c15e48decb30671d2d040ea164eaecfd0905',
        '0aed1792de1d814549e34bc5ee6f7f34c3aab0033e657b9b31efa971bf221332',
        'aad7146f70d631641f7b057316d718cd7a9bdc430b78a31e9bcbcf293c68c85c']
def owned():
    pin();assert not os.path.lexists(manifest)
    assert lock.samefile(str(lock)+'.lock') and lock.read_text()=='proofimp-lean-20261217-1325 2026-12-17T13:25:38Z\n'
def snap():return {str(p):h(p) for p in sorted(P('.').rglob('*')) if p.is_file() and p not in [manifest,P('SHA256SUMS')]}
def lines(path):return P(path).read_text().splitlines()
def load(path):return json.loads(P(path).read_bytes())
pin();initial=snap()
sp.run(['sha256sum','--quiet','-c','SHA256SUMS','challenge-v1/SHA256SUMS','challenge-v2/SHA256SUMS'],cwd='..',check=True)
for seal in ('diag/bind','extra/bind','perturb/bind'):
    for entry in lines(seal):
        digest,file=entry.split('  ')
        assert h(file+'.in' if file.endswith('.lean') else file)==digest
sp.run(['diff','-qr','result','../result'],check=True)
assert h('Direct.in')=='b8868bf8295a100190fccea2838a8bf9102193b48eabc39142d0abcf344168be'
assert h('control.py')=='111d1b29870be6457e307f7d371c1ceda552f4cd8274e457bcddf9af83429003'
assert not any(re.search(r'\b(sorry|admit|axiom|native_decide|unsafe)\b',p.read_text()) for p in P('.').rglob('*.lean.in'))
for log,mods in [('diag/kernel','Witness Driver Residual'),('extra/kernel','Specialize'),('perturb/kernel','Necessity'),('perturb/robust.kernel','Robust')]:
    assert sorted(lines(log))==sorted('replaying '+m for m in mods.split())
assert lines('diag/Residual.log')==lines('perturb/robust.log')==["'Priority.residual_spec' depends on axioms: [propext, Quot.sound]"]
for f in ('perturb/necessity','extra/log','diag/Driver.log','diag/Witness.log'):assert not lines(f)
for f,s in [('stale','ok v'),('tied','r u ≤ r v')]:
    log=P('extra/'+f+'.rejection').read_text();assert 'error:' in log and s in log
src=P('Residual.lean.in').read_text().replace('/-- Under','attribute [local irreducible] Priority.step Priority.Agrees\n\n/-- Under')
assert lines('perturb/robust.digest')==[sha256(src.encode()).hexdigest()+'  perturb/Robust.lean']
assert sp.check_output([sys.executable,'-B','cases.py','check','../input','diag/trace.gz'])==P('diag/details.json').read_bytes()
detail=load('diag/details.json');stats=detail['stats']
assert lines('diag/digest')==[detail['input_sha256']+'  requests',sha256(gzip.decompress(P('diag/trace.gz').read_bytes())).hexdigest()+'  compiled']
print('packets',stats['rows'],'accepted',stats['ok'],'partial',stats['partial'],'models changed under boundary mutant',stats['drop_boundary'])
ids=load('queue.json');assert len(set(ids))==len(ids)==55 and ids==load('../ids.json')
def index(path):
    rows=list(map(json.loads,lines('../'+path+'.jsonl')));d={r['original_id']:r for r in rows}
    assert len(rows)==55 and d.keys()==set(ids);return d
M=index('manifest');A=index('challenge-v1/results');E=index('challenge-v2/domains')
prior=lines('out/terms.tsv');expanded=lines('extra/terms.tsv')
assert len(expanded)==57 and expanded[:-1]==prior
T={};edges=set();names={r['name'] for r in M.values()}|{'Dependency.trap_spec'}
new='Priority.residual_spec'
for line in expanded:
    n,size,ps,echo,bot,top,unused,refl,identity,same,calls,contra=line.split('\t')
    assert not (echo or bot or top or unused or same) and refl==identity==contra=='false'
    T[n]=dict(arity=int(size),outer_props=ps.split(',') if ps else [],flags=[],term_row='extra/terms.tsv:'+n)
    if calls:edges.update((n,u) for u in calls.split(','))
assert T.keys()==names|{new} and T[new]['outer_props']==['cert']
assert {tuple(l.split('\t')[1:]) for l in lines('result/direct') if l.startswith('EDGE\t')}=={e for e in edges if e[0]!=new}
assert {u for n,u in edges if n==new}=={'Priority.step_spec','Priority.fixed'}
print('terms',len(T),'props',sum(len(v['outer_props']) for v in T.values()),'edges',len(edges),'targets',len({u for n,u in edges}))
rows=[]
for i in ids:
    r=M[i].copy();a=A[i];e=E[i];name=r['name']
    assert a['manifest_sha256']==parent and r['status']=='retired' and r['new_id'] is None
    assert r['q_before']==r['q_after']==0 and r['points_before']==r['points_after']
    assert r['gates_before']==r['gates_after']==dict(failed=a['failed'],verified=[])
    assert len(a['failed'])==17 and len(a['angles'])==5
    assert sorted(a['defect_screen'])==['L%03d'%j for j in range(1,20)]
    assert a['probe']['observed']==[True,False] and e['reversed_replay']==[False,True]
    assert sorted(n for n,u in edges if u==name and n!=new)==r['direct_proof_users']
    affected=name in ('Priority.works','Priority.forced')
    users=sorted(n for n,u in edges if u==name)
    r.update(parent_sha256=parent,cycle=2,cycle_change='Keep retirement; tested total-case consolidation by derivation' if affected else 'Keep retirement; replay + checked-term challenge',
        candidate_unscored=candidate if affected else None,derivation_test='Specialize.lean' if affected else None,
        details='../registrations.json',angles=a['angles'],reasons='../review.psv + README.md (producer only)',
        defects=a['defect_screen'],probe=a['probe'],fresh_distinction=e['fresh_distinction'],released=e['released'],
        erasure='../challenge-v2/domains.jsonl:'+i,expanded_direct_users=users,expanded_count=len(users),term=T[name])
    rows.append(json.dumps(r,sort_keys=True,separators=(',',':'))+'\n')
print('family',Counter(r['name'].split('.')[0] for r in M.values()),'route',Counter(r['route'].split(':')[0] for r in M.values()))
print('fresh',sum(r['fresh_distinction'] for r in E.values()),'test derivations',sum('Specialize.lean' in r for r in rows))
lookup=sp.run(['/data/lint/venv/bin/python','-B','../../../../standard/lookup.py',candidate],capture_output=True,text=True)
assert lookup.returncode==1 and lookup.stderr.strip()==f"not scored; no independent admission: ['{candidate}']"
print(lookup.stderr.strip());pin();assert initial==snap()
data=''.join(rows).encode();print('manifest',len(rows),sha256(data).hexdigest())
if mode==['--preview']:sys.exit()
if mode==['--seal']:
    owned();tmp=P('manifest.jsonl.new');assert 'README.md' in initial and 'verify.py' in initial
    with tmp.open('xb') as f:f.write(data)
    try:
        assert snap()=={**initial,str(tmp):sha256(data).hexdigest()}
        owned();os.link(tmp,manifest)
    finally:tmp.unlink()
assert manifest.read_bytes()==data
