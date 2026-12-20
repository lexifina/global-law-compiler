"""Join counts only via neighbouring terms, never via their magnitude, position or equality."""
from align.anchors import L,relation,weak,core
from units import W,regex,spans,tokenize
from logic import require
from itertools import permutations
from functools import lru_cache
import re
# Suppress common polarity/exception and range cues pending independent readings.
# Not complete (syntax can convey a qualification without an explicit keyword).
guard=re.compile(r'(?<!\w)(?:never|not|cannot|no|except|unless|only|if|without|may\s+not|niet|geen|nie|nooit|tensy|uitgesluit|sonder|jamais|ne|n[’\x27]|sans|aucun\w*|except\w*|que si|sauf|moins que|nicht|kein\w*|ohne|sofern|außer|non|nessun\w*|salvo|senza|tenzij|zonder)(?!\w)',re.I)

def defend(s,l,a,tokens):
 from units import A,D
 for _,_,b,e in a:
  start=max(s.rfind(c,0,b) for c in '.!?')+1;end=min((s+'!').find('!',e),*(p for c in '.?' if (p:=s.find(c,e))>=0),len(s))
  require(not guard.search(s[start:end]),'guard word')
  left=[w for w,x,y in tokens if start<=x<y<=b]
  # refuse shared units, ranges, carried modifiers and redundant numerals
  test=lambda w:w in A[l] or w.isdecimal() or w in {'half','demi','halbe','halve','hundred','cent','thousand','mille'}
  require(not any(map(test,left[-2:])),'quantity near another')
  require(not re.search(r'(?:\d\s*[)\]–—-]|[≥≤<>≈−+-])\s*$',s[:b]),'range')
  require(not re.match(r'\s*(?:\(\d|\[\d|et demi|and a half|und ein halb|to\s+\w+\s+(days|hours|years|months))',s[e:],re.I),'carried term')
@lru_cache(None)
def find(l):
 return [(k,re.compile(r'(?<![\w\u0300-\u036f])(?:'+'|'.join(v.rstrip('*')+(r'\w*' if v.endswith('*') else '') for v in phrases)+r')(?![\w\u0300-\u036f])',re.I)) for k,phrases in L[l].items()]

def have(s,l):
 # Reject *any* unattached unit in this extract. Same span boundaries across parses.
 require(l in L and 25<=len(s)<=3500,'length/language')
 a=regex(s,l);require(1<=len(a)<=6,'counts')
 tokens=tokenize(s);ends=[e for x,b,e in tokens if x in W[l]]
 require(ends==[e for _,_,_,e in a],'extra unit')
 defend(s,l,a,tokens)
 return a,tokens

def first(s,l):
 a,t=have(s,l);hits={k:[m.span() for m in p.finditer(s)] for k,p in find(l)};out=[]
 for u,v,i,j in a:
  lo=max([0]+[b for _,_,_,b in a if b<i]+[b for _,b,e in t if e<i][-16:-15]);hi=min([len(s)]+[b for _,_,b,_ in a if b>j]+[e for _,b,e in t if b>j][15:16]);near=[x for x in t if x[2]<i][-4:]+[x for x in t if x[1]>j][:4]
  ctx={k:[(b,e) for b,e in z if lo<=b and e<=hi and (k not in relation or any((r,m)==(b,e) for _,r,m in near))] for k,z in hits.items()}
  out.append((u,{k:x for k,x in ctx.items() if x}))
 return out

def second(s,l):
 data=spans(s,l);words=[(m[0].casefold(),len(s[:m.start()].encode()),len(s[:m.end()].encode())) for m in re.finditer(r'\w+(?:-\w+)*',s)]
 units=[e for x,b,e in words if x in W[l]];require(units==[e for _,_,_,e in data],'extra unit B')
 out=[]
 for pos,(u,_,i,j) in enumerate(data):
  lo=0 if not pos else data[pos-1][-1];hi=len(s.encode()) if pos+1==len(data) else data[pos+1][-2]
  ctx={}
  around=[[w for w in words if lo<=w[1] and w[2]<i][::-1],[w for w in words if j<w[1] and w[2]<=hi]]
  for half in around:
   for n,(word,b,e) in enumerate(half[:16]):
    for key,forms in L[l].items():
     if n>=4 and key in relation:continue
     if any(word.startswith(v[:-1]) if v.endswith('*') else word==v for v in forms):ctx.setdefault(key,[]).append((b,e))
  out.append((u,ctx))
 return out

def link(p,q):
 (u,a),(v,b)=p,q
 if u!=v:return False
 h=a.keys() & b.keys();features=h-relation;support=features-weak
 if 'partial' in a and 'total' in b or 'total' in a and 'partial' in b:return False
 if 'age' in h:return bool(support) and len(features)>=2
 return bool(support&core and len(features)>=2 and (h&relation or len(support)>=3))

def independently(p,q):
 if p[0]!=q[0]:return False
 for a,b in ((p,q),(q,p)):
  if 'total' in a[1] and 'partial' in b[1]:return False
 n=m=e=r=0
 for w in p[1]:
  if w not in q[1]:continue
  if w in relation:r+=1
  else:n+=1;m+=int(w not in weak);e+=int(w in core and w not in weak)
 return n>1 and ((m>=1 and 'age' in p[1] and 'age' in q[1]) or (e>0 and (r or m>2)))

def matching(g,n,drop=None):
 used={}
 def extend(i,seen):
  for j in range(n):
   if j in seen or (i,j)==drop or (i,j) not in g: continue
   seen.add(j)
   if j not in used or extend(used[j],seen):used[j]=i;return True
  return False
 if not all(extend(i,set()) for i in range(n)):return None
 return set((v,k) for k,v in used.items())

def forced(g,n):
 m=matching(g,n)
 return {pair for pair in m if matching(g,n,pair) is None} if m else set()

def brute(g,n):
 common=None
 for p in permutations(range(n)):
  m=set(enumerate(p))
  if m<=g: common=m if common is None else common&m
 return common or set()

def choose(docs):
 require(len(docs)==2 and docs[0]['lang']!=docs[1]['lang'])
 a,b=[first(d['text'],d['lang']) for d in docs]
 n=len(a);require(n==len(b),'unequal count')
 c,d=[second(t['text'],t['lang']) for t in docs]
 for t,r,s in zip(docs,(a,b),(c,d)):
  enc=lambda x:len(t['text'][:x].encode())
  require(len(r)==len(s),'parse count')
  for (unit,X),(unit2,Y) in zip(r,s):
   require(unit==unit2 and {k:sorted((enc(i),enc(j)) for i,j in lst) for k,lst in X.items()}=={k:sorted(lst) for k,lst in Y.items()},'anchor lists differ')
 g={(i,j) for i,p in enumerate(a) for j,q in enumerate(b) if link(p,q)}
 h={(i,j) for j,q in enumerate(d) for i,p in enumerate(c) if independently(p,q)}
 m=forced(g,n);require(g==h and m==brute(h,n),'graphs or match differ')
 return [(i,j,sorted(a[i][1].keys() & b[j][1].keys()),[a[i][1],b[j][1]]) for i,j in sorted(m)]
