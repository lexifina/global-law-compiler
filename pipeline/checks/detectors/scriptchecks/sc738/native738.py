from scan import matches,sha
import gzip,json,collections

def selected(t,l):
 for a,b,z in matches(t,l):
  if l=='tw' and not (z in ('或或','由由') or z=='之之' and not t[:a].endswith('為') or z=='及及' and t[b:].startswith('相關')):continue
  if l=='jp' and (z in ('よりより','その他　その他') or ' ' in z):continue
  if l=='kr' and z in ('을을','를를'):
   k=ord(t[a-1])-44032
   if not (0<=k<11172 and bool(k%28)==(z=='을을')):continue
  if t.count(z)!=1:continue
  yield a,b,z
if __name__=='__main__':
 hits=[];counts=collections.Counter();seen=collections.Counter()
 for f in ('sel','local','kr'):
  units={u:int(n) for u,_,n in (line.split() for line in open(('export' if f=='sel' else f)+'.log'))};seen.clear()
  for u,h,act,i,t in map(json.loads,gzip.open(f+'.gz')):
   if u not in units:break
   l=u[:2];counts[l]+=1;seen[u]+=1
   for a,b,z in selected(t,l):hits.append([u,h,act,i,sha(t),a,b,z])
   if sum(seen.values())==sum(units.values()):break
  assert seen==collections.Counter(units)
 hits.sort();print(counts,len(hits));json.dump(hits,open('hits.json','w'))
