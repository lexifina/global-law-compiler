"""Not an automatic legal reading. Three predeclared *local* counterfactuals for proof controls."""
from substance.replay import *
from bind import read,doc,grounded,once
import arithmetic,calendar,datetime as dt,re
scope={
 'weekday':'Does the stated weekday disagree? Monday zero. Proleptic Gregorian; ignore ordinal suffixes.',
 'exclusion':'Does this express exclusion leave the provision live? Assume the entire quoted condition holds, positive default, no other qualifications or effects. Only the conditional phrase counts. Not an unqualified claim of applicability.',
 'alias':'Is there exactly one truth assignment? Treat the redirect alone as copying one bit from the carrier, fixed true. In a synthetic self-redirect to the old Directive the bit copies itself instead. A local model, not a consolidation.'}

def variants(k,s):
 if k=='weekday':
  old=s.split()[0].strip(',');wd=list(calendar.day_name);new=wd[(wd.index(old.title())+1)%7]
  return False,s.replace(old,new,1),s.replace(old,old.swapcase(),1),s.replace(old,'Day',1)
 if k=='alias':
  return True,s.replace('this Directive','the repealed Directive'),s.replace('as references','as being made'),s.replace('shall','may')
 return False,s.replace(' not apply',' apply'),s.replace('This ','THIS '),s.replace('shall','may')

def generate():
 out=[]
 for q in read('substance/mutations.json'):
  k=q['type'];d,=q['docs'];s=d['text'];want,x,y,z=variants(k,s);assert len({s,x,y,z})==4
  for case,t,v in zip(['base','switch','hold','stop'],[s,x,y,z],[want,not want,want,None]):
   out.append(dict(id=q['id'],type=k,ref=d['ref'],base=d['sha'],input=t,test=case,expected=v))
 once('substance/predictions.json',dict(scope=scope,controls=out));print(digest(out))

def test(k,t):
 if k=='weekday':
  c=grounded(arithmetic.translate(dict(docs=[doc(t,'control','en')],type=k,source='mutant',id='debug')))
  (d,),(w,)=c['rows'];v=dt.date.fromisoformat(d).weekday()!=int(w)
  return v,week(c['rows'],v)
 if k=='alias':
  m=re.fullmatch(r'References to the repealed Directive shall be construed as (?:references|being made) to (this|the repealed) Directive',t)
  if not m:return None,None
  a=m[1]=='this';w=t.split();r=w.index('to',3);assert ' '.join(w[:9])=='References to the repealed Directive shall be construed as' and w[9:r] in (['references'],['being','made'])
  assert (' '.join(w[r+1:])=={True:'this Directive',False:'the repealed Directive'}[a]);mods=[v for v in (True,False) if v==(True if a else v)]
  if a:p=line([['2','T']],False)
  else:p='(∃ xs, Agrees [false] false (false::xs)) ∧ (∃ xs, Agrees [false] true (true::xs)) := by\n  exact ⟨(closed _ _).mpr rfl,(closed _ _).mpr rfl⟩'
  return len(mods)==1,p
 m=re.fullmatch(r'(?i:This) (section|subsection|Part|Act) shall (not )?apply (where|if) ([^.]+)\.',t)
 if not m:return None,None
 w=t[:-1].split();assert w[2]=='shall';j=w.index('apply');assert w[3:j] in ([],['not']) and w[j+1] in ('if','where') and ' '.join(w[j+2:])==m[4]
 positive=[[['live','=','yes']]];cond=[[['holds','=','yes']]];facts=dict(live='yes',holds='yes')
 child=dict(when=cond,unless=[]);tree=dict(when=positive,unless=[child] if m[2] else [])
 tr=[[cond,0],[positive,1]] if w[3]=='not' else [[positive,0]];v=j==3
 return v,guard(tree,facts,tr,facts,v)

def run():
 frozen=read('substance/predictions.json');assert scope==frozen['scope'];decl=head.replace('import Juris','import substance.Transitions\nopen Transition');cc=collections.Counter();n=0
 for q in frozen['controls']:
  k=q['type'];t=q['input'];z=digest(q)
  try:v,p=test(k,t)
  except ValueError:
   assert k=='weekday' and q['test']=='stop';v=p=None
  assert v is q['expected'],(q['id'],k,q['test']);cc[k,q['test']]+=1
  if v is not None:
   decl+=f'theorem q_{z} : {p}\n#print axioms q_{z}\n';n+=1
 print(cc);kernel(root/'substance/Control.lean',decl,n)
if __name__=='__main__':
 import sys
 if '--predict' in sys.argv:generate()
 else:run()
