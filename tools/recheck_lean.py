"""Use only in disposable, isolated trees. Require exact target coverage."""
import os, re, subprocess, sys, tomllib
from pathlib import Path

def run(pkg,*args):
    p=subprocess.run(args,cwd=pkg,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,
                     env={**os.environ,'LEAN_NUM_THREADS':'2'},text=True,timeout=1500)
    if p.returncode:
        print(p.stdout[-4000:],file=sys.stderr)
        raise RuntimeError(f'{pkg.name}: {args[0]} {args[1]} failed: {p.returncode}')
    return p.stdout

def verify(pkg):
    modules=tomllib.loads((pkg/'lakefile.toml').read_text())['lean_lib'][0]['roots']
    found={'.'.join(p.relative_to(pkg).with_suffix('').parts) for p in pkg.rglob('*.lean') if '.lake' not in p.parts}
    if found!=set(modules) or not found:raise ValueError('Target mismatch')
    log=run(pkg,'lake','build')
    if 'declaration uses `sorry`' in log: raise ValueError('Incomplete proof')
    print(pkg.name,'built',len(modules),flush=True)
    replay=run(pkg,'lake','env','leanchecker','-v',*modules)
    checked=re.findall(r'^replaying (\S+)',replay,re.M)
    if sorted(checked)!=sorted(modules):raise ValueError('Replay coverage mismatch '+str(found.symmetric_difference(checked))[:200])
    print(pkg.name,'replayed',len(checked),flush=True)
    if pkg.name=='juris':
        lines=run(pkg,'lake','env','lean','-j1','Audit.lean').strip().splitlines()
        if not lines:raise ValueError('Missing audit')
        for line in lines:
            if 'does not depend' in line:continue
            m=re.search(r'axioms: \[(.*)\]',line)
            if not m or set(m[1].split(', '))-{'propext','Quot.sound','Classical.choice'}:
                raise ValueError('Unexpected audit entry: '+line[:100])
        print(pkg.name,'audit',len(lines),flush=True)

if __name__=='__main__':
    dirs=([Path(p) for p in sys.argv[1:]] or sorted(Path('formal/lean').glob('*/lakefile.toml')))
    if not dirs:raise ValueError('No builds')
    failed=[]
    for d in dirs:
        try:verify(d if d.is_dir() else d.parent)
        except Exception as e:print(d,str(e),flush=True);failed.append(d)
    if failed:raise SystemExit('Failed: '+' '.join(map(str,failed)))
