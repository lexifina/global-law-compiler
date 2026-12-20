from read18 import *
from bridge18 import series,table,bridge
from tiers import base
from collections import Counter

def plain(y):return [(r['role'],[v['n'] for v in r['atoms']])for r in y['rows']]

def mutate():
 out=[];stats=Counter();src=build()
 for k,f,b in inputs():
  s=src[k];rows=s['rows'];alt=parse(k,f,b+b'\n');need(plain(alt)==plain(s)and alt['sha']!=s['sha'],'stable');stats['stable']+=1
  try:parse(k,f,b[:rows[-1]['start']]+b[rows[-1]['end']:]);raise RuntimeError('missing row accepted')
  except Reject:stats['omission']+=1
  if k=='br':continue
  for j,row in enumerate(rows[1:],1):
   a=row['atoms'][0];l,r=a['start'],a['end'];n=a['n'];sep='.' if b'.'in b[l:r]else ' '
   for delta in [-1,1]:
    m=n+delta;changed=b[:l]+format(m,',').replace(',',sep).encode()+b[r:];edit=parse(k,f,changed)
    model=plain(s);model[j][1][0]=m;need(plain(edit)==model,'wrong edit');stats['gap'if delta==1 else 'overlap']+=1
    bands=[series(k,x)for x in edit['rows']];p=series(k,row)[0]-(delta==-1);name='m'+k+str(j)+('L'if delta<0 else 'R')
    out.extend([f'def {name} : List Band := '+table(bands),f'example : count {name} {p-1} = {1-delta} ∧ check {name} = false := by decide'])
 return '\n'+'\n'.join(out)+'\n',stats
if __name__=='__main__':
 a,b=mutate();file=Path('controls18.inc')
 if sys.argv[1:]==['emit']:
  with file.open('x')as f:f.write(a)
 need(file.read_text()==a,'cases changed');print(b)
 x=json.load(open('report18.json'));ids=sorted(r['id']for r in base()if r['family']=='single_law'and 'L008'in r['codes'])
 need(x['ids']==ids and len(ids)==10,'id drift')
 results={}
 for line in open('replay18.log'):
  m=re.fullmatch(r"'(\w+)' depends on axioms: \[([^]]*)\]\n",line)
  if m:results[m[1]]=set(m[2].split(', '))
 for i in ids:need(results[i.split(':')[-1]]<={'propext','Classical.choice','Quot.sound'},'axiom')
 print('10/10 listed; ordinary axioms only')
