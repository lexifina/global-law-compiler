import tarfile
from check import *
v=P('v2/src'); r=v.parent/'contrasts'
def hashes(f):return {n:h for h,n in (x.split() for x in lines(f))}
with subprocess.Popen(['zstd','-dc','elaborated.tar.zst'],stdout=subprocess.PIPE) as p:
    old={}
    with tarfile.open(fileobj=p.stdout,mode='r|') as tar:
        for x in tar:
            name=P(x.name).name
            assert x.isfile() and x.name=='src/'+name and name not in old
            old[name]=hashlib.sha256(tar.extractfile(x).read()).hexdigest()
    assert p.wait()==0
assert len(old)==33 and old==hashes(s/'olean.sha')
subprocess.run(['sha256sum','--quiet','-c','../boundary.sha'],cwd=s,check=True)
for name in ['Extra.olean','Boundary.olean','Delivery.olean']:
    old[name]=digest((v if name=='Delivery.olean' else s)/name)
assert len(old)==35 and old==hashes(v/'revised.sha')
files={x.name:x for x in s.glob('*.lean')}; files['Delivery.lean']=v/'Delivery.lean'
assert len(files)==36 and {n:digest(f) for n,f in files.items()}==hashes(v/'revised-src.sha')
assert files['Delivery.lean'].read_text().replace('  -- Normalize order-preserving list rewrites before exposing the loop.\n  try rw [List.reverse_reverse]\n','')==(s/'Delivery.lean').read_text()
for f in [*s.glob('*.ax'),*s.glob('*.checked'),s/'kernel.log']:assert digest(f)==digest(v/f.name)
assert lines(v/'Boundary.checked')==['replaying Boundary']
entries=re.findall(r"'([^']+)' (?:does not depend on any axioms|depends on axioms: \[([^\]]*)\])",(v/'Boundary.ax').read_text())
assert [k for k,a in entries]==['Boundary.'+n for n in 'state loop time code interval anchorFlipped differing'.split()]
assert {x.strip() for k,ax in entries for x in ax.split(',') if x}<={'propext','Quot.sound','Classical.choice'}
for lab in 'clean rewrite keep polarity prefix empty reverse'.split():
    data=json.loads((r/(lab+'.json')).read_text())
    assert [x[0] for x in data]=='Main DispatchTheorems Facts FactsTheorems Reply Delivery'.split()
    for m,h,rc in data:
        path=files[m+'.lean']
        if m=='Main' and lab!='clean':path=t/'rewrite/Main.lean' if lab=='rewrite' else t/(lab+'.txt')
        assert digest(path)==h
        assert rc==int(m=='Delivery' and lab in ['polarity','prefix','empty','reverse'])
print('v2: 35 module hashes and replay records, 350 axiom reports, 7 reverse dependency probes matched')
