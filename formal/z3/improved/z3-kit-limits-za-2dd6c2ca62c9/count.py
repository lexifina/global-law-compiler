"""Independent count by grouping interior points by their two-probe masks."""
import collections,json,gzip
assert __debug__
rows=json.load(gzip.open('sources.json.gz'))['rows']
notes=map(json.loads,gzip.open('probes.json.gz'))
for r,p in zip(rows,notes,strict=True):
 assert r['id']==p['id'];(x,u),(y,v)=r['worked'];l,h=r['domain'];hit=r['attack']['global_hit']
 def tag(a):return (a==x)+2*(a==y)
 bins=collections.Counter(map(tag,range(l+1,h)))
 total=0
 for k,t in bins.items():
  for j,s in bins.items():
   if (k^j)==u+2*v:
    diagonal=t if k==j else 0
    total+=t*s-diagonal if hit else diagonal
 assert total==p['pairs']
 a=r['twin']['rules']['a'][0][0];z=r['twin']['rules']['b'][0][0];w=r['twin']['x']
 ok=0
 for b in range(l+1,h):
  if b==z or (a!=b)!=hit or (tag(a)^tag(b))!=u+2*v:continue
  ok+=((b==w)!=(z==w))
 assert ok==p['given_A_and_twin']
print('Inverse counts agree:',len(rows))
