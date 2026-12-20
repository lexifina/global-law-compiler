import collections,sys,json,hashlib,gzip,logic
C=collections.Counter
N=C();H=C()
with gzip.open('corrections.gz','wt') as dst:
 for row in gzip.open('../types-cross/panel.jsonl.gz'):
  d=json.loads(row); l=d['lang'];t=d.pop('text');g='extra' if d['level']=='other_docs' else 'overlap'
  N[l,g]+=1
  en={k for k in logic.P if l in logic.CHECKS[k]['langs']}
  if not en:continue
  for k,i,j,s,r in logic.scan(t,l,d['level'],d['prov'],d['act'],cc=d['cc'],title=d['title'],enabled=en):
   assert 0<=i<j<=len(t)
   H[k,l,g]+=1;a=max(0,i-150);b=min(j,i+400)
   flag=dict(d,k=k,a=i,b=j,score=s,why=r,words=t[i:b],evidence=t[a:b+150],position=i-a,title=d['title'][:180],sha=hashlib.blake2s(t.encode(),digest_size=12).hexdigest())
   print(json.dumps(flag,ensure_ascii=False),file=dst)
print(N,H)
