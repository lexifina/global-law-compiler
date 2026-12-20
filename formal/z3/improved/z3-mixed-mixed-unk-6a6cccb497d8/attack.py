"""producer-side objections, not gate records."""
from sources import *
import receipts as rc
from reduction import *

# These diagnostic spans chosen after reading wave5 locations are NOT blind readings.
context={
 '67ded89f5948':('more than half of the valid votes cast by the members of Parliament','at least two-thirds of the total membership of each House'),
 'ab89d4770ceb':('a quorum when more than half of the members of the committee are present','two-thirds majority of the members of the Council'),
 '55ec32c971d2':('weighted majority (60%) of members present and voting, including at least 40% of each','private sitting with the assent of two-thirds of the members present')}

def held(i,l,fixture):
 if not l:return None
 row=dict(locator=l)
 for r in l.get('refs',[]):
  b=rc.held(r['file']);assert not rc.blocked(b.decode()) and dict(file=r['file'],**rc.anchor(r,b))==r
 if 'spans' not in l:return row
 key=i.split(':')[-1];seen=[]
 for j,(ref,group) in enumerate(zip(l['refs'],l['spans'],strict=True)):
  b=rc.held(ref['file']);start,end=ref['start'],ref['end']
  for s in group:
   a,z=s['start'],s['end'];assert start<=a<z<=end and H(b[a:z])==s['sha'];b[a:z].decode()
  if l['kind']=='manual':
   s=group[0];v=s['value'];assert b[s['start']:s['end']].decode()==v==l['controls'][(fixture['index'] if l['scenario']=='printed' else 1-fixture['index'])]
  else:
   s,=group;assert F(s['value'][0])==F(l['args'][0 if j==0 else 3]) and s['value'][1]==fixture['units'][j]
   if fixture['topics'][0]=='vote':
    a,z=s['start'],s['end'];prefix=b[start:a].decode();suffix=b[z:end].decode();token=b[a:z].decode()
    assert not prefix[-1:].isalnum() and not suffix[:1].isalnum()
    # Exact token sanity on this inventory only, no inference of legal meaning.
    ratio={'half':'1/2','two-thirds':'2/3','two thirds':'2/3','2/3':'2/3','trois quart':'3/4','three quarters':'3/4','one-third':'1/3','60%':'3/5'}
    assert ratio[token]==s['value'][0]
    strict=prefix.endswith('more than ');assert strict==(j==0 and key in ('67ded89f5948','ab89d4770ceb'))
    side=dict(token=token,preceded_by_more_than=strict)
    if key in context:
     v=context[key][j].encode();t=b.index(v,start,end);assert t<=a<z<=t+len(v)
     side['context']=dict(start=t,end=t+len(v),sha=H(v),text=v.decode())
    seen.append(side)
 if seen:row['shares']=seen
 return row

def realnum(x):
 r=F(x);return f'{r.numerator}.0' if r.denominator==1 else f'(/ {r.numerator}.0 {r.denominator}.0)'

def control(q,a,args,rows):
 i=q['id'];family=q['family'];f=family.split(':')[1];sat=q['query']==['sat']
 def run(text,want,what):
  v,report,vals=R.fixed(family,text);assert v is want and report==(v if f!='future' else not v)
  return dict(edit=what,source=text,predicted=R.Q(want),observed=R.Q(v),reported=report)
 clean=run(' \n'+a['statement']+'  ',sat,'whitespace')
 if f=='future':
  x,y=args;flip=run(json.dumps([y,y,f]),True,'tie left to right')
  diff='a > b instead of a >= b';mut=x>y;sep=[y,y];res=[y>=y,y>y]
 elif f=='real':
  x,op,far,y=args;t=realnum(x)
  flip=run(f'(and (= {t} x) ({op} {t} x) ({far} {t} x))',False,'collapse far boundary to near')
  diff='admit far tie';mut=F(x)<=F(y) if op=='<=' else F(x)>=F(y);sep=[x,x];res=[F(x)<F(x),F(x)<=F(x)] if op=='<=' else [F(x)>F(x),F(x)>=F(x)]
 else:
  peer=i[:-1]+str(1-int(i[-1]));flip=run(rows[peer]['statement'],not sat,'swap paired statement with '+peer)
  x,y=args
  if f=='replay':
   diff='remove day floor';mut=x<=y;sep=[0,y];res=[1<=0<=y,0<=y]
   run(f'(and (= n 0) (>= n 1) (<= n {y}))',False,'day zero')
  elif f=='equal':
   diff='<= instead of =';mut=x<=y;sep=[y-1,y];res=[y-1==y,y-1<=y]
  else:
   diff='>= instead of =';mut=sum(x)>=y;sep=[x,sum(x)-1];res=[sum(x)==sep[1],sum(x)>=sep[1]]
 assert mut==sat and res[0]!=res[1]
 return dict(stable=clean,flip=flip,missed_defect=diff,mutant_on_original=R.Q(mut),separating_input=sep,separating_sat=res)

reasons=dict(future='Supplied integer comparison, inverted report from same operands, generated sign; no dates independently bound.',
 equal='Two supplied integers; no independent transcription of both operands. Equality alone cannot check the reader.',
 sum='Manual parts plus target; no independent decomposition. A total cannot verify token positions or grouping.',
 replay='Integer range 1..30 only. In-range value 30 is not the day 1 in the fixture. No month or year variable.',
 real='Real pinned at near endpoint. Tests strict ordering only. No common referent, scope, direction or applicability established.')
