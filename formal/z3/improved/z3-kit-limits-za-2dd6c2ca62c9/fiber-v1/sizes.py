"""Method C: directed tables and cardinality of each of four sets, bit-parallel."""
import sys,json
for line in sys.stdin:
 t,l,h,before,after=json.loads(line)
 def span(side):
  mask=0
  for a,b in side:
   s=max(a,l);e=min(b,h)
   if s<=e:mask|=((1<<(e-s+1))-1)<<(s-l)
  return mask
 def describe(z):
  for pair in z:
   a,b=map(span,pair);yield a&~b,b&~a,a.bit_count(),b.bit_count()
 old,new=map(lambda z:list(describe(z)),(before,after))
 lost=[str(j) for j in range(2) if old[j][:2]!=new[j][:2]]
 if any(v[2:]!=w[2:] for v,w in zip(old,new)):lost.append('sizes')
 print(json.dumps([t,lost]))
