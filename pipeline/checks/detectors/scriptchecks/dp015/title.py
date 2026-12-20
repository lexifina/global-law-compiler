import re
ref=re.compile(r'\b(Real Decreto Legislativo|Real Decreto-ley|Real Decreto|Ley Orgánica|Ley) ([1-9]\d{0,3}/(?:19|20)\d{2}), (?:de \d{1,2} de [a-z]+, )?([^.;:\n]{25,400})',re.I)
def split(t):
 m=ref.fullmatch(t.rstrip('.'))
 if m:return m[1].lower(),m[2],m[3].lower()
def detect(s,index):
 for m in ref.finditer(s):
  typ,num,rest=split(m[0]);target=index.get((typ,rest[:24]))
  if not target:continue
  a,n,title=target
  if not rest.startswith(title) or rest[len(title):len(title)+1] not in ('',' ',',',')','»'):continue
  yield ('agree' if n==num else 'wrong',m[0][:m.start(3)-m.start()+len(title)],a)
def one(x,y):
 if len(x)==len(y):return sum(i!=j for i,j in zip(x,y))==1
 if len(x)<len(y):x,y=y,x
 return any(x[:j]+x[j+1:]==y for j in range(len(x)))
def qualifies(w,t,n):return n>=2 and one(split(w)[1],split(t)[1])
