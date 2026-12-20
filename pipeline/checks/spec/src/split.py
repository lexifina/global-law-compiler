"""Rehouse precisely the pinned library. Not a Lean parser: verify input hashes first."""
from pathlib import Path
import re,subprocess
subprocess.run(['sha256sum','--status','-c','PRIOR.sha256'],check=True)
# Shallow, disjoint slices of the definitions used in the three live questions.
groups={'Sequence':'adj jumps doubled','Civil':'leap (y) monthDays greg badDate ordinal',
        'Cells':'Band hit uncovered pivots miss gapTest touch'}
front={k:v for v,ns in groups.items() for k in ns.split()}
parts={k:[] for k in [*groups,'Library','GeneralTheorems','Certificates','CertificateTheorems','PriorIO']}
order='Table Reading Literal Intervals Parts Certificate Checks Diff Finite Walk Paths'.split()
for n in order+['Replay']:
    replay=n=='Replay'
    text=Path('prior/Replay.lean' if replay else 'prior/Juris/'+n+'.lean').read_text()
    text=re.sub(r'/-.*?-/', '',text,flags=re.S)
    text=re.sub(r'(?m)^--.*$', '',text)
    blocks=re.split('(?m)(?=^[a-z])',text)
    used=set()
    for b in blocks:
        if not b.strip(): continue
        cmd,key,*_=b.split()
        if cmd=='import':continue
        if cmd in ('namespace','end','open','variable'):
            for k in (('Certificates','CertificateTheorems','PriorIO') if replay else ('Library','GeneralTheorems')):
                parts[k].append(b.strip())
            continue
        if cmd in ('omit','theorem'): dest='CertificateTheorems' if replay else 'GeneralTheorems'
        elif cmd in ('def','abbrev','instance','structure','inductive'):
            dest=('PriorIO' if key=='main' else 'Certificates') if replay else front.get(key,'Library')
        else:raise ValueError(b[:120])
        if dest in groups: used.add(key)
        parts[dest].append(b.strip())
headers={'Library':['Sequence','Cells','Civil'], 'GeneralTheorems':['Library'], 'Certificates':['Library'],
         'CertificateTheorems':['Certificates','GeneralTheorems'],'PriorIO':['Certificates']}
for name,blocks in parts.items():
    hdr=['import '+n for n in headers.get(name,['Init'])]
    if name in groups:
        hdr.append('namespace Juris')
        if name=='Sequence':hdr.append('variable {A : Type} [DecidableEq A]')
        blocks.append('end Juris')
    if name=='GeneralTheorems':hdr.append('import Std')
    # Keep declarations intact; import tactics only on proof side.
    s='\n'.join(hdr+blocks)+'\n'
    Path(name+'.lean').write_text(s)
assert sum(x.startswith('theorem ') for b in parts.values() for x in b)==88
