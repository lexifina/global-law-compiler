import re,json,hashlib,gzip,collections as C
H=lambda b:hashlib.sha256(b).hexdigest()
pat=re.compile(r'\b((?:(?:[A-Z][A-Za-z-]+|and|of|the|for|in|to|on|\([A-Z][a-z]+\))\s+){1,12}Act)\s*,?\s*((?:18|19|20)\d\d)\s*\(\s*(?:Act\s+)?(?:No\.?\s*)?(\d{1,3})\s+(?:of|OF)\s+((?:18|19|20)\d\d)\s*\)')
def cites(t):
 for m in pat.finditer(t):
  name,y,n,z=m.groups();name=re.sub(r'^(?:(?:The|In|Section|Under|of|the|for|in|to|on|and) )+','',' '.join(name.split()))
  if len(name.split())>=2 and 'Amendment' not in name:yield name,y,str(int(n)),z,m[0]
def check(t,r,x):
 return any(name+' '+y==x['target'] and w==x[r]['w'] and y==z and n==x[r]['n'] for name,y,n,z,w in cites(t))
def conflict(g):
 def valid(z):return z['url'] and z['url'].startswith(('https://indiacode.gov.in/items/','https://www.gov.za/documents/')) and z['level']=='acts' and 'goa-daman-and-diu' not in z['act']
 counts=C.Counter(n for a,n in set((r['act'],r['n']) for r in g))
 if len(counts)!=2:return
 n,c=counts.most_common()[0]
 for r in g:
  if not valid(r) or c<2 or counts[r['n']]!=1:continue
  witnesses=[s for s in g if s['n']==n and s['act']!=r['act'] and valid(s)]
  if len(set(s['act'] for s in witnesses))>=2:
   for s in witnesses:yield r,s
if __name__=='__main__':
 stats=C.Counter();groups=C.defaultdict(list)
 for l in gzip.open('pool.gz'):
  cc,a,p,b,u,k,title,h,t=json.loads(l)
  for name,y,n,z,w in cites(t):
   stats[cc,'all']+=1
   if y!=z:stats[cc,'year']+=1;continue
   groups[cc,name+' '+y].append(dict(cc=cc,act=a,prov=p,file=b,url=u,level=k,commit=h,w=w,n=n,ph=H(t.encode())))
 candidates=[]
 for (cc,target),g in groups.items():
  counts=C.Counter(n for a,n in set((r['act'],r['n']) for r in g));n,c=counts.most_common()[0]
  if len(counts)<2:continue
  print(cc,target,counts,[(r['n'],bool(r['url'])) for r in g if r['n']!=n][:5]);stats[cc,'conflict']+=1
  for r,s in conflict(g):candidates.append(dict(target=target,host=r,end=s))
 print(stats,len(candidates));json.dump(candidates,open('cand.json','w'))
