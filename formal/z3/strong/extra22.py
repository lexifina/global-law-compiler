"""Paired representations, exact middle band and subject-keyed closed code schedules."""
from run1 import *
import front,run1 as core,rows5,extra5 as gen,extra6,memo,pairs22 as p,three22 as th,roster22 as rr
extra6.cue='(?:'+rr.code+')|'+p.cue+'|'+th.cue
def local(t):
 yield from p.pairs(t)
 yield from th.table(t)
def decorate(rules,q):
 ans=q['answer'];k=q['tag'];c=ans['case']
 if ans['status']!='candidate':return
 if k=='number-pair':
  key,_,i,j=q['links'][2];c['unit']=rules[key]['text'][i:j];ans['words']=f"For the same {c['unit']} count one form specifies {c['lower']} and the other {c['upper']}. An exact count cannot equal both. Check completeness, co-reference and any priority rule."
 elif k=='exact-middle':
  key,role,i,j=q['links'][1];f=next(x['value'] for x in rules[key]['fields'] if x['role']==role and x['start']==i and x['end']==j and x.get('via')==k)
  c.update(value=f['representatives'][c['x']],unit=f['unit'],outcomes=[f['outcomes'][x-1] for x in c['hits']],effect_unit=f['effect_unit'])
  ans['words']=f"At {c['value']} {c['unit']}, "+('the listed amounts are '+str(c['outcomes'])+' '+c['effect_unit'] if c['hits'] else 'no listed row applies')+'. Check whether the middle clause is literally exact or elliptical, the measurement rule, fallback and priority.'
 elif k=='subject-code':
  ans['words']=f"The table uses {c['cited']}; a unique matching stream and subject in the roster has {c['actual']}. Check legacy rules, row layout and all annexes."
def activate():
 extra6.activate();core.out=Path('run22');rows5.local5=local;rows5.partition=rr.partition;gen.ask=memo.ask
 gen.notes['number-pair']='Equality as two inequalities on one integer, no rounding or competing authority. Verify typography and scope.'
 gen.notes['roster']=gen.notes['subject-code']='One current exhaustive module roster and one complete operative use, same subject within code stream. Verify images, mappings, prior versions and table parsing. Two joins per reference, not independent findings.'
 gen.notes['exact-middle']='Literal three sibling clauses under one mandatory heading. Does not settle inferred comparators, elliptic enumeration, rounding, feasibility, fallback or legal intent.'
 def prep(*args):
  rules,qs,others=gen.prepare(*args)
  for q in qs:decorate(rules,q)
  return rules,qs,others
 core.prepare=prep
if __name__=='__main__':
 ready();activate();xs=sorted((x for x in jobs() if x['cc'] not in front.BLOCK and (len(sys.argv)==1 or x['path'] in sys.argv[1:])),key=lambda x:(x['path']=='index/in',x['cc'] not in ('es','pl','us','gb','ca','pt','cz','ro','ee','jp','tw','kr','hk','au','nz','ke'),gen.order(x)))
 for j,x in enumerate(xs):
  front.run2(x)
  if (j+1)%128==0:print('kernel',memo.stamp,memo.kernel.cache_info(),file=sys.stderr,flush=True)
 print('kernel',memo.stamp,memo.kernel.cache_info(),file=sys.stderr,flush=True)
