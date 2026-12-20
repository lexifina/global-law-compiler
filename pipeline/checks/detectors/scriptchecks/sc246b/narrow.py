from external import *
def title(m):
 name,u,v,w,x,y,z,p,q=m.groups();return name,('cap',u or x) if u or x else ('act',v or y or q,w or z or p)
def narrow(rows):
 index=D(lambda:D(list));out=[];t={i:x for c,a,i,x,d in rows if i}
 for c,a,i,x,d in rows:
  if not i:continue
  for m in call.finditer(x):
   n,v=title(m);index[c,n][v].append((a,i,m[0]))
 for (c,n),refs in index.items():
  if len(refs)!=2 or len(n.split())<3:continue
  for u,v in itertools.permutations(refs):
   if len(refs[u])!=1 or u[0]!=v[0]:continue
   if u[0]=='act' and (u[1]!=v[1] or abs(int(u[2])-int(v[2]))!=1):continue
   if u[0]=='cap' and (len(u[1])<2 or abs(len(u[1])-len(v[1]))>1):continue
   a,i,w=refs[u][0];other={b:(j,q) for b,j,q in sorted(refs[v]) if b!=a}
   if len(other)<2 or re.search('repeal|transitional|formerly|amendment of',t[i],re.I):continue
   out.append([c,'serial',[[i,w]]+[list(other[b]) for b in sorted(other)]])
 for c,k,i,j,n,b,*tail in inside(rows)[1]:
  if i!=j:continue
  if k=='meaning' and re.match('In (?:this Act|these (?:Rules|Regulations))[, —]',t[i]) and not re.search('_{3}|for the purposes|in this (part|section)|substitut',t[i],re.I):
   ms=[m[0] for m in term.finditer(t[i]) if norm(m[1])==n and norm(m[2])=='means']
   if len(ms)==2:out.append([c,k,[[i,q] for q in ms]])
  if k=='opposite' and not re.search('which|where|if |when|unless|except|provided|subject to',n+' '+b,re.I) and re.fullmatch(r'the [a-z ]+',n) and all(n.strip()+' '+op+b in norm(t[i]) for op in ['shall ','shall not ']):out.append([c,k,[[i,t[i]]]])
 for x in external(rows)[1]:
  if x[1]!='repeal':continue
  c,k,i,j,n,qual=x
  if c!='gh' or not qual:continue
  witness=next(m for m in repeal.finditer(t[j]) if m[1]==n)
  pat=re.escape(n+qual).replace(r'\.',r'\.?');ms=list(re.finditer(pat,t[i]))
  if len(ms)==1:out.append([c,k,[[i,ms[0][0]],[j,witness[0].strip()]]])
 return sorted(out)
if __name__=='__main__':
 rows=sorted(map(json.loads,gzip.open('pool.gz')));out=narrow(rows);json.dump(out,open('short.json','w'))
 for c,k,p in out:print(c,k,p[0][0],p[0][1][:55],p[1][1][:60],len(p))
