import re
from antecedent import exclude
cite=re.compile(r'\bparagraph\s+([1-9]\d?)\s+of\s+this\s+Article\b')
label=re.compile(r'(?m)^([1-9]\d?)\.\s+')
lead=re.compile(r'\bconditions\s+(?:specified|set\s+out|laid\s+down|listed|described)\s+in\s+$')
listing=re.compile(r'^[^.;:]{1,180}\bfollowing\s+conditions\s*:\s*\(a\).+?;\s*\(b\)',re.S)
def detect(t):
 if exclude.search(t) or not t.endswith('.') or re.search(r'(?i)amendment|shall be replaced|inserted|deleted|(?m:^annex)|\bfootnote\b',t):return
 ms=list(label.finditer(t));n=len(ms)
 if n<2 or [int(m[1]) for m in ms]!=list(range(1,n+1)):return
 if len(re.findall(r'(?<!\S)\d+[.)](?=\s)',t))!=n:return
 if re.search(r'(?m)^\s*\(\d+\)',t):return
 chunks=[t[m.end():ms[j].start() if j<n else None].strip() for j,m in enumerate(ms,1)]
 if not all(len(s)>30 and s.endswith('.') for s in chunks):return
 if len(cite.findall(t))!=1 or not listing.search(chunks[-1]):return
 s=chunks[-2];m=cite.search(s)
 if m and m.end()==len(s)-1 and int(m[1])==n+1 and lead.search(s[:m.start()]):yield m[0]
