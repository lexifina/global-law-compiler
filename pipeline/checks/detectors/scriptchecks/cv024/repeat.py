import re,json,gzip,hashlib,collections
sha=lambda x:hashlib.sha256(x.encode()).hexdigest()
pat=re.compile(r'\b[A-Za-zĂÂÎȘȚŞŢăâîșțşţ]{6,60}\b')
repairs={'animaleor': 'animalelor', 'autorizțiile': 'autorizațiile', 'cerificat': 'certificat', 'certificaului': 'certificatului', 'ciculație': 'circulație', 'clegiului': 'colegiului', 'coopeativei': 'cooperativei', 'cosiderat': 'considerat', 'implemetare': 'implementare', 'implemetarea': 'implementarea', 'indstriale': 'industriale', 'municipului': 'municipiului', 'pesonalului': 'personalului', 'prolemelor': 'problemelor', 'reglmentărilor': 'reglementărilor', 'sacționarea': 'sancționarea', 'seviciile': 'serviciile', 'soialiste': 'socialiste'}
assert all(any(y[:i]+y[i+1:]==x for i in range(1,len(y)-1)) for x,y in repairs.items())
def matches(t,u):
 return [(m.start(),m.end(),len(m[0])) for m in pat.finditer(t) if m[0].lower() in repairs and not re.search(r'-\s*$',t[:m.start()]) and not t[m.end():].startswith('-')]
if __name__=='__main__':
 import duckdb
 acts={r[0] for r in duckdb.sql("select act_id from 'index/ro/levels.parquet' where level='acts'").fetchall()}
 hits=[];freq=collections.Counter()
 for line in gzip.open('frame.gz'):
  u,h,a,i,t=json.loads(line);freq.update(w.lower() for w in pat.findall(t))
  if a not in acts and len(t)>=500:continue
  for x,y,n in matches(t,u):
   z=t[x:y]
   if t.count(z)==1:hits.append([u,h,a,i,sha(t),x,y,n,z])
 hits=[r for r in hits if freq[r[-1].lower()]==1 and freq[repairs[r[-1].lower()]]>=400]
 print(len(hits),collections.Counter(r[0] for r in hits));json.dump(hits,open('hits.json','w'))
