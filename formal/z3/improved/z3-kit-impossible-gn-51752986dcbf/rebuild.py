"""isolated, cached rebuild; never installs.
From group: nice -n 12 python3 -B rebuild.py
Only the temporary tree is writable by this script. Inputs: group id list/pins,
code, register, standard, checklists and three cached solver streams. In particular,
no published manifest, source projection, score or derived TSV is copied into it.
"""
from pathlib import Path
from tempfile import TemporaryDirectory
from hashlib import sha256
import csv,gzip,json,os,subprocess,sys,collections
assert __debug__
root=Path(__file__).resolve().parent
assert root.name=='z3-kit-impossible-gn-51752986dcbf'
base=root.parents[2]
py='/data/lint/venv/bin/python'
env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',PATH='/data/lint/venv/bin:'+os.environ['PATH'])
env.pop('PYTHONOPTIMIZE',None)
H=lambda b:sha256(b).hexdigest()

def run(where,*cmd):
    subprocess.run(cmd,cwd=where,check=True,env=env,stdout=subprocess.DEVNULL,timeout=90)

def seals():
    run(root,'sha256sum','--quiet','-c','SHA256SUMS')
def put(p,b):
    with p.open('xb') as f:f.write(b)

inputs='batch.json codes.json reviewer acceptance.py receipts.py spans.py arc.py'.split()
def mirror(tmp):
    # The audit stage expects the standard proofs tree structure. Only generate
    # files in a fresh private directory; do not follow links for output names.
    p=tmp/'proofs';g=p/'improved'/'z3'/root.name;g.mkdir(parents=True)
    for k in ['register','repair','standard','STANDARD.md','../kit','../waves','improved/z3/tools',
              'improved/z3/z3-kit-impossible-ie-bd1f9b3114ee']:
        (p/k).symlink_to((base/k).resolve(strict=True))
    lock=p/'improved'/'LOCKS'/(root.name+'.lock');lock.parent.mkdir()
    # Private staging lock for this temporary destination, not the shared lock.
    put(lock,(root/'reviewer').read_bytes().strip()+b' isolated-rebuild\n')
    for name in inputs:put(g/name,(root/name).read_bytes())
    return g

def cached(g):
    for j in ['0','1']:
        stream=subprocess.check_output([py,'-B','../tools/impossible1.py',j],cwd=g,env=env,timeout=20)
        put(g/(j+'.smt2'),stream)
        memo=root.parent/'sweeps'/'20261217-0410'/'replay'/(H(stream)+'.gz')
        put(g/(j+'.out'),gzip.decompress(memo.read_bytes()))

def generate(g):
    def tool(name,*args):run(g,py,'-B','../tools/'+name+'.py',*args)
    cached(g)
    for op in ['audit','cross','axis','joint']:tool(op+'_impossible1','stage')
    tool('address_panel1','stage');tool('check_address1');run(g,py,'-B','../z3-kit-impossible-ie-bd1f9b3114ee/reuse.py','stage')
    for op in ['receipts','spans']:
        put(g/(op+'.jsonl'),subprocess.check_output([py,'-B',op+'.py'],cwd=g,env=env,timeout=30))
    stream=subprocess.check_output([py,'-B','arc.py','emit'],cwd=g,env=env,timeout=20)
    assert H(stream)=='22fd8e355c71845f2dd35966fafd0178a7e471d71977196008f6b1859f9ed165'
    put(g/'arc.smt2',stream)
    put(g/'arc.out',(root/'arc.out').read_bytes())
    put(g/'arc.json',subprocess.check_output([py,'-B','arc.py','check'],cwd=g,env=env,timeout=20))
    put(g/'acceptance.tsv',subprocess.check_output([py,'-B','acceptance.py','stage'],cwd=g,env=env,timeout=30))
    os.link(g/'manifest.stage',g/'manifest.jsonl');(g/'manifest.stage').unlink()

def compare(g):
    files={p.name for p in g.iterdir()}-set(inputs)
    required={line.split('  ',1)[1] for line in (root/'SHA256SUMS').read_text().splitlines()}
    required={n for n in required if '/' not in n}-set(inputs)-{'check.sh','REVIEW.md','rebuild.py'}|{'acceptance.tsv'}
    assert files==required,files^required
    for n in sorted(files):
        assert not (g/n).is_symlink() and not os.path.samefile(g/n,root/n)
        assert (g/n).read_bytes()==(root/n).read_bytes(),n
    with (g/'acceptance.tsv').open() as f: rows=list(csv.DictReader(f,delimiter='\t'))
    assert len({x['original_id'] for x in rows})==len(rows)==59
    assert all(x['status']=='complete' and x['decision']=='retired_plain' for x in rows)
    key=collections.Counter(x['unit'] for x in rows)
    print('identical:',len(files)-3,'derived files + 3 cached observations;',len(rows),'IDs;',len({x['provision_label'] for x in rows}),'labels',dict(key))

if __name__=='__main__':
    seals()
    with TemporaryDirectory(prefix='.rebuild-',dir=root) as work:
        g=mirror(Path(work));generate(g);compare(g)
    assert not Path(work).exists();seals();print('complete: isolated rebuild; temporary tree removed')
