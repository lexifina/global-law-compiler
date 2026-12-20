import re,json,gzip,hashlib,collections
def fold(w):return w.translate(str.maketrans("İI","iı")).lower()
sha=lambda x:hashlib.sha256(x.encode()).hexdigest()
pat=re.compile(r'\b[A-Za-zÇĞİÖŞÜçğıöşü]{6,60}\b')
repairs={'örğenci': 'öğrenci', 'kaspamında': 'kapsamında', 'mezvuat': 'mevzuat', 'mevuzat': 'mevzuat', 'mevzaut': 'mevzuat', 'sempzoyum': 'sempozyum', 'dileçke': 'dilekçe', 'belritmek': 'belirtmek', 'komsiyonca': 'komisyonca', 'satjyer': 'stajyer', 'çzöümüne': 'çözümüne', 'tercübesi': 'tecrübesi', 'şahsılara': 'şahıslara', 'müraacatta': 'müracaatta', 'mevcusta': 'mevcutsa', 'mütaala': 'mütalaa', 'fonkisyonlarını': 'fonksiyonlarını', 'transkritpte': 'transkriptte'}
assert all(any(y[:i]+y[i+1]+y[i]+y[i+2:]==x for i in range(1,len(y)-2)) for x,y in repairs.items())
def matches(t,u):
 return [(m.start(),m.end(),len(m[0])) for m in pat.finditer(t) if fold(m[0]) in repairs and not re.search(r'-\s*$',t[:m.start()]) and not t[m.end():].startswith('-')]
if __name__=='__main__':
 hits=[];freq=collections.Counter()
 for line in gzip.open('frame.gz'):
  u,h,a,i,t=json.loads(line);freq.update(fold(w) for w in pat.findall(t))
  for x,y,n in matches(t,u):
   z=t[x:y]
   if t.count(z)==1:hits.append([u,h,a,i,sha(t),x,y,n,z])
 hits=[r for r in hits if freq[fold(r[-1])]==1 and freq[repairs[fold(r[-1])]]>=30]
 print(len(hits),collections.Counter(r[0] for r in hits));json.dump(hits,open('hits.json','w'))
