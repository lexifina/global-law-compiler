import gzip,sys,hashlib,json,re,collections
H=lambda b:hashlib.sha256(b).hexdigest()
N=r'\d+[A-Za-z]*(?:\.\d+[A-Za-z]*)*'
DEAD=re.compile(r'('+N+r')\s+\[Repealed, (?:19|20)\d\d, [^\]]+\]')
REF=re.compile(r'\b(?:under|pursuant to|accordance with|subject to|in|by|contravenes|to|of) (?:sub)?section ('+N+r')(?:\([a-zA-Z0-9.]+\))*(?![\w(]|\.\d)',re.I)
def refs(t,cc):
 for m in REF.finditer(t):
  s=t[max(0,m.start()-140):m.start()];e=t[m.end():m.end()+120]
  if re.search(r'(?i)former|before|repeal|as it read|as in force|previous|prior to|despite the amendment|transitional|on the day|immediately',s+e):continue
  if re.match(r'(?i)\s+(?:of (?!this (?:Act|title)\b)|in (?:the|that) |as (?:it|enacted)|or subsection .*? of the )',e):continue
  if cc=='us' and not e.startswith(' of this title'):continue
  yield m[1].lower(),m[0]
def scan(f):
 rows=[json.loads(l) for l in gzip.open(f)];ends={};stats=collections.Counter();hits=[]
 for r in rows:
  c,a,p,l,h,b,u,k,t=r;stats[c,'rows']+=1
  if not p.startswith(a+'#sec:'):continue
  m=DEAD.fullmatch(t.strip());us=c=='us' and (h or '').endswith('. Repealed or transferred') and t.startswith('This section is not in the Code on and after ')
  if not (us or m):continue
  n=p.split(':')[-1].lower()
  if m and m[1].lower()!=n:continue
  stats[c,'ambiguous' if us else 'explicit']+=1;ends[c,a,n]=r
 def side(r,w):
  c,a,p,l,h,b,u,k,t=r;return dict(cc=c,act=a,prov=p,file=b,url=u,commit=k,ph=H(t.encode()),w=w)
 for r in rows:
  c,a,p,l,h,b,u,k,t=r
  if not p.startswith(a+'#sec:') or '/' in p.split('#')[-1]:continue
  for n,w in refs(t,c):
   stats[c,'refs']+=1;z=ends.get((c,a,n))
   if not z:continue
   stats[c,'joins']+=1
   if c=='us' or not u:continue
   hits.append(dict(host=side(r,w),end=side(z,z[-1].strip()),n=n))
 print(stats);json.dump(hits,open('cand.json','w'))
if __name__=='__main__':scan(sys.argv[1])
