import re,json,hashlib,collections,gzip
sha=lambda z:hashlib.sha256(z.encode()).hexdigest()
lex='maharashtra government substituted referred provisions specified municipal proceedings building acquisition official thousand application commissioner possession otherwise reasonable agricultural prescribed management constituted universities committed'.split()
fix={w[:i]+w[i+1:]:w for w in lex for i in range(1,len(w)-1)}
for w in ['mangement','universites','offical','officia','commitedly',*lex]:fix.pop(w,None)
hi='अधिनियम अधिकारी सरकार महाराष्ट्र शासन विभाग आदेश अधिसूचना प्रशासन कार्यालय महानगरपालिका पंचायत सार्वजनिक प्राधिकरण नियमावली निर्धारित विकास'.split()
dev={w[:m.start()]+m[0]+w[m.start():]:w for w in hi for m in re.finditer('[क-ह][ािीुूेैोौ्]',w)}
pat=re.compile(r'(?<![\w\u0900-\u097f-])(?:[A-Za-z]{6,20}|[\u0900-\u097f]{4,30})(?![\w\u0900-\u097f-])')
def matches(t,l):
 out=[]
 for m in pat.finditer(t):
  z=m[0].lower();base=(fix if l=='en' else dev if l in ('hi','mr') else {}).get(z)
  if not base or re.search(r'-\s*$',t[:m.start()]):continue
  out.append((m.start(),m.end(),100 if base in t.lower() else 80 if len(z)>=9 else 65))
 return out
if __name__=='__main__':
 hits=[];c=collections.Counter();cnt=collections.Counter()
 for line in gzip.open('b.gz'):
  p,u,h,a,i,t,l=json.loads(line);c.update(m[0].lower() for m in pat.finditer(t));cnt[p,l]+=1
  mm=matches(t,l)
  if len(mm)!=1:continue
  x,y,n=mm[0];z=t[x:y]
  if t.count(z)==1 and not re.search(r'([a-z])\1\1',t[max(0,x-120):x]+t[y:y+120],re.I):hits.append([p,u,h,a,i,sha(t),x,y,n,z])
 hits=[x for x in hits if c[x[-1].lower()]<=3 and c[(fix|dev)[x[-1].lower()]]>=50]
 print(cnt,len(hits));json.dump(hits,open('hits.json','w'))
