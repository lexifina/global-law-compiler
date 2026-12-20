from join import *
# Require same instrument, positive near-match with both flanks unchanged.
def compare(c,t,u):
 s=clean(t);z=clean(u)
 for m in call[c].finditer(s):
  q=m.groups()[-2]
  if not q or len(q)<8 or q in z or q in U.normalize('NFKC',z):continue
  if not re.search(r'(?:この場合において、|이경우|、)$',s[:m.start()]):continue
  if not re.match(r'[、]?[「“"]',s[m.end():]):continue
  if ('준용' if c=='kr' else '準用') not in s[:m.start()]:continue
  if tag(re.match(R[c],m[0]))!=tag(re.search('(?m)^'+R[c],u)):continue
  opts=set()
  for o in re.finditer(re.escape(q[:3]),z):
   tail=z[o.start():]
   for b in range(len(q)-3,len(q)+4):
    w=tail[:b]
    if len(w)!=b or not w.endswith(q[-2:]):continue
    l=0
    while l<min(b,len(q)) and q[l]==w[l]:l+=1
    r=0
    while r<min(b,len(q))-l and q[-r-1]==w[-r-1]:r+=1
    if l+r>=7 and max(b,len(q))-l-r<=3:opts.add(w)
  if len(opts)!=1:continue
  w=opts.pop()
  def actual(x,y):
   mm=list(re.finditer(r'\s*'.join(map(re.escape,x)),y))
   return mm[0][0] if len(mm)==1 else None
  x=actual(m[0],t);y=actual(w,u)
  if x and y:yield x,y

def run(f):
 rows=[json.loads(l) for l in gzip.open(f+'.gz')];k,h,v=scan(rows);d={i:t for c,a,i,t in rows if i};out=[]
 for row in h+v:
  if row[1]!='quote':print(row[:3]);continue
  c,_,i,_,a,n=row[:6];j=a+'#art:'+n
  if i.split('#')[0]!=a:continue
  for x,y in compare(c,d[i],d[j]):out.append([c,'delta',i,j,x,y])
 print(sorted(k.items()),len(h),len(v));return out
if __name__=='__main__':
 out=sorted(set(tuple(r) for f in ['base','jp'] for r in run(f)));json.dump(out,open('hits.json','w'),ensure_ascii=False);print(len(out))
