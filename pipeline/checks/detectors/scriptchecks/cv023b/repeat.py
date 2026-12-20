import re,json,gzip,hashlib,collections
sha=lambda x:hashlib.sha256(x.encode()).hexdigest()
pat=re.compile(r'\b[A-Za-zÁÉÍÓÚÑÜáéíóúñü]{6,60}\b')
repairs={'apliarse': 'aplicarse', 'certficación': 'certificación', 'comprnderá': 'comprenderá', 'condicines': 'condiciones', 'cotencioso': 'contencioso', 'dearrollo': 'desarrollo', 'definitva': 'definitiva', 'estableza': 'establezca', 'exendido': 'extendido', 'metropoitana': 'metropolitana', 'municipaldad': 'municipalidad', 'petinentes': 'pertinentes', 'provisonales': 'provisionales', 'pulíquese': 'publíquese', 'rspectiva': 'respectiva', 'secretaro': 'secretario'}
assert all(any(y[:i]+y[i+1:]==x for i in range(1,len(y)-1)) for x,y in repairs.items())
def matches(t,u):
 return [(m.start(),m.end(),len(m[0])) for m in pat.finditer(t) if m[0].lower() in repairs and not re.search(r'-\s*$',t[:m.start()]) and not t[m.end():].startswith('-')]
if __name__=='__main__':
 import duckdb
 acts={r[0] for r in duckdb.sql("select act_id from 'index/cr/levels.parquet' where level='acts'").fetchall()}
 hits=[];freq=collections.Counter()
 for line in gzip.open('frame.gz'):
  u,h,a,i,t=json.loads(line);freq.update(w.lower() for w in pat.findall(t))
  if a not in acts or len(t)>=500:continue
  for x,y,n in matches(t,u):
   z=t[x:y]
   if t.count(z)==1:hits.append([u,h,a,i,sha(t),x,y,n,z])
 hits=[r for r in hits if freq[r[-1].lower()]==1 and freq[repairs[r[-1].lower()]]>=300]
 print(len(hits),collections.Counter(r[0] for r in hits));json.dump(hits,open('hits.json','w'))
