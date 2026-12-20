import re,json,gzip
citation=re.compile(r'\b(?:[A-Z][a-z]+ (?:and |of |the )?){1,5}Act\s*\((?:now )?[Rr]epealed\)')
use=re.compile(r'(?:required under|in accordance with section \d+ of|established by section \d+ of|titles under|and) the $')
def match(t):
 if re.search(r'(?i)continu|transit|saving|formerly|before|immediately|pending|commencement|deemed|prior|anything done|former |appeal|revoked|contracted under|repealed by|rating|historical|boundaries',t):return
 for m in citation.finditer(t):
  if use.search(t[:m.start()]) and (not t[:m.start()].endswith('and the ') or t[m.end():].startswith(' apply')):return m[0]
if __name__=='__main__':
 rows=[]
 for line in gzip.open('pool.gz'):
  c,a,i,t,title,p=json.loads(line)
  if a in ['acts/rating','acts/local-authorities-transfer-fund'] or 'local-authorities-transfer' in a or 'dairy-industry' in a:continue
  w=match(t)
  if w:rows.append([c,'inline',[[i,w]]]);print(c,i,w)
 json.dump(rows,open('frame.json','w'))
