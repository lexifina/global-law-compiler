import re,json,gzip,hashlib,collections
sha=lambda x:hashlib.sha256(x.encode()).hexdigest()
pat=re.compile(r'\b[A-Za-zÁÉÍÓÚÑÜáéíóúñü]{6,60}\b')
repairs={'administación': 'administración', 'agriculltura': 'agricultura', 'coformar': 'conformar', 'consituye': 'constituye', 'deicinueve': 'diecinueve', 'dependenncias': 'dependencias', 'desconcetrados': 'desconcentrados', 'diverisdad': 'diversidad', 'encentren': 'encuentren', 'evalución': 'evaluación', 'forrmación': 'formación', 'gobrenador': 'gobernador', 'implementtación': 'implementación', 'incoporar': 'incorporar', 'odenanza': 'ordenanza', 'prescibe': 'prescribe', 'recomedar': 'recomendar', 'reconocimento': 'reconocimiento', 'sealadas': 'señaladas', 'siguentes': 'siguientes', 'teconlogías': 'tecnologías', 'veinituno': 'veintiuno', 'ventiséis': 'veintiséis', 'ventiuno': 'veintiuno'}
assert all(any(y[:i]+y[i+1]+y[i]+y[i+2:]==x or y[:i]+y[i+1:]==x or y[:i]+y[i]+y[i:]==x for i in range(1,len(y)-2)) for x,y in repairs.items())
def matches(t,u):
 return [(m.start(),m.end(),len(m[0])) for m in pat.finditer(t) if m[0].lower() in repairs and not re.search(r'-\s*$',t[:m.start()]) and not t[m.end():].startswith('-')]
if __name__=='__main__':
 hits=[];freq=collections.Counter()
 for line in gzip.open('frame.gz'):
  u,h,a,i,t=json.loads(line);freq.update(w.lower() for w in pat.findall(t))
  for x,y,n in matches(t,u):
   z=t[x:y]
   if t.count(z)==1:hits.append([u,h,a,i,sha(t),x,y,n,z])
 hits=[r for r in hits if freq[r[-1].lower()]==1 and freq[repairs[r[-1].lower()]]>=100]
 print(len(hits),collections.Counter(r[0] for r in hits));json.dump(hits,open('hits.json','w'))
