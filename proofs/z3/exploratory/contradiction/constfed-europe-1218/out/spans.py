# proof-id: pf-894b4f542152
# not-a-proof: compares quotations of a report with saved hashes; no claim about a law
from pathlib import Path
import re,hashlib
q=re.findall('^> (.+)$',Path('report.md').read_text(),re.M)
h=re.findall('[«„]([^»“]+)[»“]',Path('report.html').read_text())
rows=Path('spans.tsv').read_text().splitlines()
if (len(q),len(h),len(rows))!=(63,10,73):raise SystemExit('FAIL quotation count')
for i,(row,quote) in enumerate(zip(rows,q+h),1):
    seq,src,whole,start,size,excerpt=row.split('\t')
    s=' '.join(quote.split())
    if int(seq)!=i or len(s)!=int(size) or hashlib.sha256(s.encode()).hexdigest()!=excerpt:
        raise SystemExit(f'FAIL quotation {i} {src}')
print('PASS 63 long-report blocks and 10 short-page quotations against saved span hashes')
