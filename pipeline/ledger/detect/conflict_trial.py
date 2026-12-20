"""Local retrospective probe, not a deployable rule. Scope fixed by bench/conflict-plan.json."""
from align import *
from score import interval
from itertools import combinations
plan=Path('bench/conflict-plan.json'); out=Path('bench/conflict-dev.json')
def script(s):
 return bool(re.search(r'改正前[^（(]*[（(]以下「改正後|改正後[^（(]*[（(]以下「改正前|日の属する日|翌日の(?:初日|\d+月)|au moins (\d+) ans et moins de \1 ans',s))

def parse(s):
 # A shallow tree over paired bounds, labelled definitions and calendar noun phrases.
 s=s.replace('（','(')
 if 'et' in s:
  def bound(x):
   m=re.fullmatch('(au moins|moins de) ([0-9]+) (ans?|mois|jours?)',x)
   return (m[1],int(m[2]),m[3]) if m else None
  terms=tuple(map(bound,s.split(' et ')))
  if len(terms)==2 and all(terms):return ('and',*terms)
 if '(' in s:
  def version(x):
   p=re.match('改正([前後])の(.+)',x)
   return ('version',p[1],p[2]) if p else None
  a,b=s.split('(',1);m=re.fullmatch('以下「(.+)」という',b)
  if m and version(a) and version(m[1]):return ('define',version(a),version(m[1]))
 def phrase(x):
  if 'の' in x:
   a,b=x.rsplit('の',1);return ('of',phrase(a),phrase(b))
  if x.startswith('属する'):return ('container',phrase(x[3:]))
  if re.fullmatch(r'\d+月\d+日',x):return ('date',2)
  m=re.fullmatch('(翌|初|末)?([年月日])',x)
  if m:return (m[1] or 'unit','日月年'.index(m[2]))
  raise ValueError
 try:return phrase(s.split('から')[-1])
 except ValueError:return None

def tree(s):
 t=parse(s)
 if not t:return False
 if t[0]=='define':return t[1][1]!=t[2][1]
 if t[0]=='and':
  a,b=t[1:];return a[0]=='au moins' and b[0]=='moins de' and a[2]==b[2] and a[1]>=b[1]
 def check(t):
  if t[0]!='of':return t[1],False
  a,fail=check(t[1]);b=t[2];rel=b[0];k=b[1][1] if rel=='container' else b[1]
  return k,fail or (k<=a if rel=='container' else k>=a if rel in ('初','末') else a<2 if rel=='date' else False)
 return check(t)[1]

def twin(s):
 if '以下「' in s:
  a,b=s.split('以下「');return a+'以下「'+a[:3]+b[3:]
 if '属する日' in s:return s.replace('属する日','属する月')
 if '翌日の初日' in s:return s.replace('翌日の','翌月の')
 if 'から翌日' in s:return s.replace('から翌日','から翌年')
 if 'moins de 4 ans' in s:return s.replace('moins de 4 ans','moins de 5 ans')
 raise ValueError

def make():
 assert not out.exists()
 d=connect();a=d.execute("select key,status,lang,words from 'ledger/all.parquet' where scope='law' and not ambiguous and kind='Contradictions' and status in ('copy','rejected') order by key").fetchall();d.close()
 assert C.Counter((r[1],r[2]) for r in a)=={('copy','ja'):9,('copy','fr'):1,('rejected','en'):4}
 xs=[w for _,v,_,w in a if v=='copy'];ys=list(map(twin,xs));assert all(w!=y for w,y in zip(xs,ys));n=len(xs)
 def measure(z):
  a=[set(m for m,f in [('script',script),('tree',tree)] if f(w)) for w in z]
  return {k:sum(f(x) for x in a) for k,f in [('script',lambda x:'script' in x),('tree',lambda x:'tree' in x),('both',lambda x:len(x)==2),('either',lambda x:bool(x))]}
 result=dict(type='Contradictions',sample=n,copy_alarms=measure(xs),twin_alarms=measure(ys),unsupported_rejected=len(a)-n,unparsed=sum(not parse(s) for s in xs),note=json.load(open(plan))['scope'])
 put(out,dict(plan=uid(plan.read_bytes()),passages=uid(a),program=uid(Path(__file__).read_bytes()),result=result));print(result)

def add(s):
 data=json.load(open(out));assert uid(plan.read_bytes())==data['plan'] and uid(Path(__file__).read_bytes())==data['program']
 s['test_inventory']['types']['Contradictions']['development_probe']=data['result']
if __name__=='__main__':make()
