import re,json,gzip,hashlib,collections
sha=lambda x:hashlib.sha256(x.encode()).hexdigest()
pat=re.compile(r'\b[A-Za-z]{6,60}\b')
repairs={'adequancy': 'adequacy', 'anmimals': 'animals', 'aopplicable': 'applicable', 'aquifiers': 'aquifers', 'autopilpot': 'autopilot', 'bulltetin': 'bulletin', 'condititons': 'conditions', 'continential': 'continental', 'decemeber': 'december', 'delievered': 'delivered', 'dertermined': 'determined', 'forteshore': 'foreshore', 'incidential': 'incidental', 'indentifies': 'identifies', 'matteres': 'matters', 'minitature': 'miniature', 'northeren': 'northern', 'nothwithstanding': 'notwithstanding', 'orgainisation': 'organisation', 'predjudice': 'prejudice', 'requestied': 'requested', 'respresentative': 'representative', 'similiar': 'similar', 'taransferable': 'transferable', 'territiory': 'territory', 'wildldife': 'wildlife'}
assert all(any(x[:i]+x[i+1:]==y and x[i] not in (x[i-1],x[i+1]) for i in range(1,len(x)-1)) for x,y in repairs.items())
def matches(t,u):
 return [(m.start(),m.end(),len(m[0])) for m in pat.finditer(t) if m[0].lower() in repairs and not re.search(r'-\s*$',t[:m.start()]) and not t[m.end():].startswith('-')]
if __name__=='__main__':
 hits=[];freq=collections.Counter()
 for line in gzip.open('frame.gz'):
  u,h,a,i,t=json.loads(line);freq.update(w.lower() for w in pat.findall(t))
  for x,y,n in matches(t,u):
   z=t[x:y]
   if t.count(z)==1:hits.append([u,h,a,i,sha(t),x,y,n,z])
 hits=[r for r in hits if freq[r[-1].lower()]==1 and freq[repairs[r[-1].lower()]]>=80]
 print(len(hits),collections.Counter(r[0] for r in hits));json.dump(hits,open('hits.json','w'))
