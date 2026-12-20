"""Validate transferred records, not an admission or a substitute for kernel playback."""
import sys,hashlib,json,re,tarfile,subprocess,collections
from pathlib import Path
sys.path.insert(0,'.')
from plan import cases,records,key,line,expected,mut
H=lambda b:hashlib.sha256(b).hexdigest()
read=lambda f:Path(f).read_text()
def lines(f):return read(f).splitlines()
assert H(Path('pre.sha').read_bytes())=='a2ffb2ad2166a49291a9352bf08d6d6f171705db6811253055a6da7da6dbe466'
for part in ['pre.sha','source.sha','meta/parent.sha']:
 subprocess.run(['sha256sum','--quiet','-c',part],check=True)
mods=lines('out/modules');assert len(set(mods))==len(mods)==23
assert sorted(lines('out/kernel'))==sorted('replaying '+m for m in mods)
with tarfile.open('out/kernel.tar.gz') as tar:
 data={p.name:H(tar.extractfile(p).read()) for p in tar}
assert data=={s.split()[1]:s.split()[0] for s in lines('out/env.sha')}
assert set(data)=={m.replace('.','/')+'.olean' for m in mods}
ax=[s for s in lines('out/build') if 'depends on axioms:' in s]
assert len(ax)==129 and all(s.endswith('[propext, Classical.choice, Quot.sound]') for s in ax)
ar=records();db={key(a):a for a in ar}; assert len(ar)==len(db)==2193
assert lines('plan/real')==[key(a)+' '+expected(a) for a in ar]
assert all(expected(a)=='1' for a in ar)
uses=lines('plan/uses');assert len(uses)==128
assert len({(db[k][1],db[k][4],len(db[k])) for k in uses})==128
u=''.join(read(f'src/Uses{i}.lean') for i in range(8))
for i,k in enumerate(uses):assert f'-- {k}\ntheorem use{i} : vote {db[k]} = some true :=' in u
assert u.count('exactVote ')==128
print('kernel archive',len(data),'axioms',len(ax),'uses',len(uses),'distinct shapes',128)
sc=json.loads(read('out/scope'));scope=sc['root'];assert scope==H(json.dumps(sc['inputs'],sort_keys=True).encode())
for f,h in sc['inputs'].items(): assert H(Path(f).read_bytes())==h
memo=set();ns=set();hits=0
assert len(lines('out/memo'))==2193
for s,q in zip(lines('out/memo'),map(json.loads,lines('wires.jsonl'))):
 k,m,b,n=s.split();a=q['packet'];rr=q['rows'];hits+=int(n);assert k==key(a) and b=='1' and int(n)+1==len(rr)
 assert m==H(bytes.fromhex(scope)+line(a).encode()) and m not in memo
 memo.add(m);assert not ns.intersection(rr);ns.update(rr)
assert hits==4766 and len(ns)==6959
for label in ['clean','stable']:
 assert read('out/'+label+'.real')==read('plan/real')
 assert read('out/'+label+'.twins')=='101'*40+'\n'
for t in map(json.loads,lines('plan/twins')):
 assert t['base']==db[t['id']]
 assert [expected(t[k]) for k in ('base','flip','keep')]==list('101')
assert len(lines('plan/twins'))==40
print('memo',len(memo),'hits',hits,'rows',len(ns),'twins clean,stable',40)
clean=json.loads(read('plan/clean'));assert clean=={k:expected(a) for k,(_,a) in cases().items()}
assert len(lines('out/probes'))==8
for label,s in zip(['clean',*mut],lines('out/probes')):
 b=subprocess.check_output([sys.executable,'-B','probes.py',label]);assert H(b)==s.split()[0]
 got=json.loads(read(f'out/{label}.json'));assert got==json.loads(read(f'plan/{label}'))
 assert set(got)==set(clean)
 print(label,'changed',','.join(k for k in clean if got[k]!=clean[k]) or '-', 'reductions',b.count(b'example :'))
 if label!='clean':
  old,new,delta=mut[label];v=read('src/Replay.lean').replace(old,new)
  assert H(v.encode())==lines('out/'+label+'.sha')[0].split()[0]
  assert {k:x for k,x in got.items() if x!=clean[k]}==delta
  assert ('error' in read('out/'+label+'.proof'))==bool(delta)
