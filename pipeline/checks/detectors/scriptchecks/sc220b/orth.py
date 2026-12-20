import re,json,gzip,sys,collections,hashlib
lang={'fi':'fi','no':'nb','ee':'et'}
sha=lambda t:hashlib.sha256(t.encode()).hexdigest()
rx=re.compile(r'\b([a-zøæåäöõüšž]{2,})[ \u00a0\u202f\n]\1\b')
words={'fi':'sekä tai taikka on saa tulee jos','nb':'for minst er fra','et':'või ja on mööda ning aastase kehtetuks kuni'}
def matches(t,l):
 for m in rx.finditer(t):
  a,b=m.span();z=m[0];w=m[1]
  if "foruresning" in t:continue
  if w not in words[l].split() or t.count(z)!=1:continue
  if re.search(r'[|\t#¦<>«»“”"\[\]]| {3}|\b(?:korjataan|oikaisu|rettelse|rettes|parandus|asendatakse|sic)\b',t[max(0,a-100):b+100],re.I):continue
  if not re.search(r'[a-zåäöøæéõüšž]{2,} $',t[:a]) or not re.match(r' [a-zåäöøæéõüšž]{2}',t[b:]):continue
  if t[:a].split()[-1]==w or t[b:].split()[0]==w:continue
  yield a,b,80+len(w)
if __name__=='__main__':
 hits=[];tot=collections.Counter()
 for line in gzip.open(sys.argv[1]):
  u,h,r,i,t=json.loads(line);l=lang[u[:2]];tot[l]+=1
  for a,b,n in matches(t,l):hits.append([u,h,r,i,sha(t),a,b,n,t[a:b]])
 print(tot,collections.Counter(x[0][:2] for x in hits));json.dump(hits,open('hits.json','w'))
