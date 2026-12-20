from lex import *
pat=re.compile(r'\b[a-záéíóöőúüűа-яăâîşţșț]{7,}\b')
exclude=set("comisei alienatul alienatului ulteriore".split())
def matches(t,l):
 for m in pat.finditer(t):
  a,b=m.span();z=m[0]
  if z not in allow or z in exclude:continue
  k,w,n=bad[z]
  if k!=l or t.count(z)!=1:continue
  if re.search(r'[|\t#¦<>«»“„”"\[\]]| {3}|\b(?:helyesbítés|helyesen|поправка|rectificare|rectificări|sic)\b',t[max(0,a-100):b+100],re.I):continue
  if not re.search(r'[^\W\d_]{2,} $',t[:a]) or not re.match(r'(?: [^\W\d_]{2}|[.,;](?: |$))',t[b:]):continue
  yield a,b,n
if __name__=='__main__':
 hits=[];tot=collections.Counter()
 for line in __import__('itertools').chain.from_iterable(gzip.open(p) for p in sys.argv[1:]):
  u,h,r,i,t=json.loads(line);l=lang[u[:2]];tot[l]+=1
  for a,b,n in matches(t,l):hits.append([u,h,r,i,sha(t),a,b,n,t[a:b]])
 print(tot,collections.Counter(x[0][:2] for x in hits));json.dump(hits,open('hits.json','w'))
