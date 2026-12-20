import re,json,gzip,hashlib,collections
sha=lambda x:hashlib.sha256(x.encode()).hexdigest()
pat=re.compile(r'\b[A-Za-zÄÖÜäöüß]{6,60}\b');words={}
repairs={'bürgeremeister': 'bürgermeister', 'einezelnen': 'einzelnen', 'festsgesetzt': 'festgesetzt', 'entsprechnender': 'entsprechender', 'erzsatzmitglied': 'ersatzmitglied', 'teilsweise': 'teilweise', 'gewährleitstet': 'gewährleistet', 'westifalen': 'westfalen', 'demzember': 'dezember', 'nachstehehnden': 'nachstehenden', 'bundeksbaugesetzes': 'bundesbaugesetzes', 'bekanntmachtung': 'bekanntmachung', 'bishierigen': 'bisherigen', 'beführchten': 'befürchten', 'gemeinderordnung': 'gemeindeordnung', 'bereitstelliung': 'bereitstellung', 'besondersheiten': 'besonderheiten', 'kommunalverfassungsgesetztes': 'kommunalverfassungsgesetzes', 'zweckbestimmiung': 'zweckbestimmung', 'begliaubigt': 'beglaubigt', 'zuwiederhandlungen': 'zuwiderhandlungen', 'personennachverkehrs': 'personennahverkehrs', 'mietglieds': 'mitglieds', 'rechtszeitig': 'rechtzeitig', 'wiedersprechen': 'widersprechen', 'ausnahmenfällen': 'ausnahmefällen', 'schriftlichten': 'schriftlichen'}
assert all(any(x[:i]+x[i+1:]==y and x[i] not in (x[i-1],x[i+1]) for i in range(2,len(x)-2)) for x,y in repairs.items())
def matches(t,u):
 return [(m.start(),m.end(),len(m[0])) for m in pat.finditer(t) if m[0].lower() in repairs and not re.search(r'-\s*$',t[:m.start()]) and not t[m.end():].startswith('-')]
if __name__=='__main__':
 hits=[];freq=collections.Counter()
 for line in gzip.open('frame.gz'):
  u,h,a,i,t=json.loads(line);freq.update(w.lower() for w in pat.findall(t))
  for x,y,n in matches(t,u):
   z=t[x:y]
   if t.count(z)==1:hits.append([u,h,a,i,sha(t),x,y,n,z])
 hits=[r for r in hits if freq[r[-1].lower()]==1 and freq[repairs[r[-1].lower()]]>=60]
 print(len(hits),collections.Counter(r[0] for r in hits));json.dump(hits,open('hits.json','w'))
