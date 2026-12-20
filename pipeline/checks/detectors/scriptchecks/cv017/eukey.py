import re,json,hashlib,pathlib
sha=lambda s:hashlib.sha256(s.encode()).hexdigest()
def variants(w):
 for i in range(1,len(w)-1):
  if w[i] in (w[i-1],w[i+1]):continue
  yield w[:i]+w[i+1:]
  for row in (' qwertyuiop ',' asdfghjkl ',' zxcvbnm '):
   if w[i] in row:
    for s in (-1,1):
     z=row[row.index(w[i])+s]
     if z not in (' ',w[i-1],w[i+1]):yield w[:i]+z+w[i+1:]
if __name__=='__main__':
 c=json.load(open('counts.json'));out={}
 for w in sorted(c):
  if c[w]<200 or len(w)<9:continue
  for v in variants(w):
   if 1<=c.get(v,0)<=3:out.setdefault(v,[]).append(w)
 fix={k:v[0] for k,v in out.items() if len(set(v))==1};print(len(fix),list(fix)[:55]);json.dump(fix,open('candidates.json','w'))
else:
 fix=json.loads(pathlib.Path(__file__).with_name('lex.json').read_text())
 assert all(v in variants(w) for v,w in fix.items())
 pat=re.compile(r'(?<![\w-])(?:'+'|'.join(sorted(fix))+r')(?![\w-])',re.I)
 def matches(t,l):
  if l!='en':return []
  return [(m.start(),m.end(),100 if re.search(r'\b'+fix[m[0].lower()]+r'\b',t,re.I) else 80 if len(m[0])>=11 else 60) for m in pat.finditer(t)]
