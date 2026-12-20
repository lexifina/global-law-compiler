# proof-id: pf-f16ef969ba19
# No solver, no imports from proof. Construct a queue for all registrations:
# between acquisition financiers choose seller; for each vs accounts
# lender, compare filings because all precede possession and no notice.
from itertools import permutations

def check(label,ok):
    print('PASS' if ok else 'FAIL',label)
    if not ok:raise RuntimeError(label)

orders=[''.join(s) for s in permutations('FLS')]
for registration in orders:
    def loses(a,b):
        if 'F' not in (a,b):return a=='L'
        return registration.index(a)>registration.index(b)
    queues=[q for q in orders if not any(loses(q[i],q[j]) for i,j in [(0,1),(1,2),(0,2)])]
    check('filing '+registration+' possible queues '+repr(queues),len(queues)==int(registration!='LFS'))
# Independent cent argument: every positive payment in turn requires the
# preceding claimant fully paid. Also exhaust whole thousands directly.
count=valid=0
for seller in range(61):
    for lender in range(41):
        financier=110-seller-lender
        if not 0<=financier<=80:continue
        count+=1
        if seller and financier!=80:continue
        if lender and seller!=60:continue
        if financier and lender!=40:continue
        valid+=1
check(f'global distributions in thousands: {valid} of {count}',count>0 and valid==0)
# Offline check of held excerpts and the corresponding quotations in
# the two reports. Only whitespace is collapsed; no fuzzy matching.
import csv, hashlib, re
from pathlib import Path
with open('keys.tsv',encoding='utf-8') as f:
    keys={row['prov_id']:row for row in csv.DictReader(f,delimiter='\t')}
md=Path('report.md').read_text(encoding='utf-8').splitlines()
html=Path('report.html').read_text(encoding='utf-8').splitlines()
for n,prefix in [(62,'**L > F'),(63,'**S > L'),(64,'**F > S')]:
    key='personal-property-securities-act-2009#sec:'+str(n)
    row=keys[key]; raw=(Path('sections')/Path(row['file']).name).read_bytes()
    check(key+' held bytes',hashlib.sha256(raw).hexdigest()==row['file_sha256'])
    text=' '.join(raw.decode().split())
    for label,lines in [('md',[s for s in md if s.startswith(prefix)]),
                        ('html',[s for s in html if s.startswith('<article data-key="'+key+'"') and '§'+str(n) in s])]:
        quotes=re.findall('“([^”]+)”',' '.join(lines))
        check(f'{key} {label} {len(quotes)} quotes',len(lines)==1 and len(quotes)>=1 and
              all(' '.join(q.split()) in text for q in quotes))
