import re,hashlib
sha=lambda t:hashlib.sha256(t.encode()).hexdigest()
terms='agreement contracting government governments respective representatives plenipotentiaries authorities authority cooperation implementation accordance international arrangements arrangements diplomatic convention ratification notification instruments termination provisions provision consultations consultation information settlement disputes amendments obligations territory territories signature undersigned hereinafter concerning exchange organisation organization administrative assistance technical scientific development memorandum understanding relations between responsibilities resolution recognition republic accordance conditions paragraph relating pursuant communication applicable application enforcement procedures necessary measures regulations legislation accordance pursuant effective instrument protocol participation committee designated competent bilateral reciprocal activities security secretariat environment protection declaration commonwealth accordance minister ratified amendment transport education cultural economic commission judicial nationals accordance applicable accordance national executive'.split()
fix={}
for w in sorted(set(terms)):
 for j in range(1,len(w)-1):
  for s in [w[:j]+w[j+1:],w[:j]+w[j+1]+w[j]+w[j+2:]]:
   if s!=w and len(s)>=7 and s not in terms:fix[s]=w
for stop in ("contacting","eduction","minster","territoires","coperation"):fix.pop(stop,None)
rx=re.compile(r'\b(?:'+'|'.join(sorted(fix))+r')\b',re.I|re.ASCII)
def matches(t,l='en'):
 for m in rx.finditer(t):
  a,b=m.span();z=m[0];w=fix[z.lower()]
  if not (z.islower() or z.istitle() or z.isupper()):continue
  if not re.search(r'\b'+w+r'\b',t,re.I):continue
  if not re.search(r'\b(agreements?|parties|convention|government|protocol|treaty|memorandum)\b',t,re.I):continue
  if not re.fullmatch(r'[\s(“\[]',t[a-1:a]) or not re.fullmatch(r'[\s.,:;)]',t[b:b+1]):continue
  yield a,b,100*(len(w)==len(z))+len(z)+min(15,t.lower().count(w))
