"""Search pinpoint citations of the linked rule's *subdivision*. Not a test of validity."""
import re,collections as c,gzip,random,json
spec={'constitution_cite':'constitution','constitutional_reference':'constitution','directive_article':'eu','schedule_cite':'treaty','competence_cite':'powers','municipal_reference':'powers','local_statute_cite':'powers'}
ref=re.compile(r'(?i)(?:art(?:icle|ículo)|section)\s{1,10}\d{1,4}[A-Za-z]?\s{0,3}(?:\.|\()\s{0,2}(\d{1,3})(?!\d)')
number=re.compile(r'(?m)^\s{0,16}(?:\((\d{1,3})\)|([1-9]\d{0,2})[.)](?!\d))')
leaf=re.compile(r'(?i)artículo\s{1,5}149\.1\.(\d{1,2})(?!\d)')
def check(z,x,y,strong=False):
 m=(leaf if z=='competence_cite' else ref).search(x)
 if not m:return None,[]
 want=int(m[1]);num={int(i or j) for i,j in number.findall(y)}
 if want in num:return False,num
 if strong:
  if z=='competence_cite':return bool(num),num
  if len(num)<2 or min(num)!=1 or len(num)!=max(num):return False,num
  if re.search(r'(?i)deleted|omitted|inserted|amended|replaced|repealed|amendment|[\[\]…]|\(\d+[a-z]\)',y):return False,num
  if re.search(fr'\({want}\)|(?:^|\s){want}\.',y):return False,num
 return True,num

def plants():
 for k,z in [('constitution','constitution_cite'),('eu','directive_article'),('treaty','schedule_cite'),('powers','competence_cite')]:
  for i in range(40):
   n=3+i%8;title='artículo 149.1.' if k=='powers' else f'artículo {i+1}.' if k=='constitution' else f'Article {i+1}('
   s=' of '+k
   y='\n'.join(f'{j}. Content' for j in range(1,n)) if k!='powers' else str(n-1)+'.ª Asunto'
   for sharp in [True,False]:
    assert check(z,title+str(n)+')'+s,y,sharp)[0]
    assert not check(z,title+str(n-1)+')'+s,y,sharp)[0]
  print(k,'both 40/40 0/40')
if __name__=='__main__':
 plants();C=c.Counter();R=c.defaultdict(list);D=list(map(json.loads,gzip.open('higher.gz')));rng=random.Random(5907);rng.shuffle(D)
 for d in D:
  k,z=d['k'],d['z'];C[k,'pass']+=1
  if z not in spec or d['a']['lang'] not in ['en','es']:continue
  f,v=check(z,d['x'],d['y']);C[k,'form']+=1
  if f==None:continue
  C[k,'matched']+=1
  if not f:continue
  sharp=bool(check(z,d['x'],d['y'],True)[0]);R[k].append(d['i']);C[k,'flag']+=1;C[k,'sharp']+=sharp
  if len(R[k])<=40 or sharp: print(k[:3],d['i'],d['a']['unit'],int(sharp),d['link'][:70],sorted(v)[:6],d['y'][:36].replace('\n',' '))
 print(C);json.dump(R,open('higher_ids.json','w'))
