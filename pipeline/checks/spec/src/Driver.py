from pathlib import Path
import re
specs='Sequence Cells Civil Numbering Bounds Calendar Week Page Library Certificates Main Packets'.split()
lines=['import Audit','import DispatchTheorems','import Main']
lines.extend('#assert_spec_module '+s for s in specs)
for file,prefix in [('GeneralTheorems','Juris.'),('CertificateTheorems','')]:
    ns=re.findall('^theorem ([^ (]+)',Path(file+'.lean').read_text(),flags=re.M)
    lines.extend('#assert_statement '+prefix+n for n in ns)
assert len(lines)==103,len(lines)
for n in specs[3:7]:
    lines.append(f'#assert_implementation {n}.flag against {n}.deviation via {n}.correct')
for n,m in zip(specs[3:7],["seq","band","cal","week"],strict=True):
    lines.append(f'#assert_dispatch evaluate "{m}" against {n}.packet via {n}.sent')
Path('Review.lean').write_text('\n'.join(lines)+'\n')
