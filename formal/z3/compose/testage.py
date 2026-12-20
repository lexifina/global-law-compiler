from run import *
from pathlib import Path
bm=json.loads(Path('review5/bm.json').read_text())
def edit(*pairs,change=None):
 import copy
 a=copy.deepcopy(bm)
 for needle,rep in pairs:
  pp=[v for v in a['pp'] if needle in v['text']];assert len(pp)==1,needle
  pp[0]['text']=pp[0]['text'].replace(needle,rep,1)
 if change:change(a)
 return a
def solveage(a):
 p,rows,b,_=solve(a);assert b['result']=='sat'
 for atom in p.atoms.values():
  s=atom.source;assert s.words.encode()==p.text[s.clause].encode()[s.start:s.end]
 return p,sorted([z for z in rows if z['question'].kind.startswith('capacity:')],key=lambda z:z['question'].kind,reverse=True)
def check(a,expected):
 p,rows=solveage(a);assert [int(z['signal']) for z in rows]==expected
 for z in rows:
  assert z['verdict']=='UNKNOWN' and not z['hit']
  assert z['positive']['result']==('unsat' if z['signal'] else 'sat')
  assert all(z[k]['result']=='sat' for k in ['negative','slice','live0','live1','live2','live3','without_definition0'])
  if z['signal']:assert z['cvc5']['positive']=='unsat'
 return p,rows

def main():
 p,rows=check(bm,[1,0]);assert 'age: 17 years' in rows[1]['positive']['story']
 for u,v in [('twenty','eighteen'),('twenty','seventeen'),('twenty','15')]:
  check(edit(('of '+u+' years or to','of '+v+' years or to')),[int(v=='eighteen'),0])
 check(edit(('attained the age of eighteen years;','attained the age of twenty-one years;')),[0,0]);check(edit(('attained the age of eighteen years;','attained the age of seventeen years;')),[1,1]);check(edit(('male minor under the age of twenty','female minor under the age of twenty'),('any female minor under the age of seventeen','any male minor under the age of seventeen')),[0,1])
 for n,r in [('In this Act—\n“minor”','In this Part—\n“minor”'),('“minor” means','“minor” includes'),('eighteen years;','eighteen years unless married;'),('male minor under','male ward under'),('male minor under','female minor under'),('male minor under','male minor at adoption under'),('Nothing in this section shall apply in relation','Except in urgency, nothing in this section shall apply in relation'),('shall apply in relation to any male','shall not apply in relation to any male'),('lawful for a minor upon','lawful for an adult upon'),('his or her marriage, with','his or her marriage unless overseas, with'),('Provided that—\n(a) subsection (2)','Provided that—\n(a) subsection (3)'),('absolutely void.','absolutely void. (3) Subsection (1) shall not apply if married.'),('“Special Court” means','“minor” means')]:check(edit((n,r)),[])
 check(edit(change=lambda a:a['pp'][1].update(in_force_to='1950-01-01')),[])
 for n in ('sec:2','sec:24'):check(edit(change=lambda a:a.update(pp=[v for v in a['pp']if n not in v['path']])),[])
 for t in ('This definition does not apply to section 24.','except for married persons.','Section 24 shall apply as if “minor” meant a person under the age of 25 years.','A person aged over sixteen is of full age for the purposes of section 24.','provided that in section 24 the age shall be twenty-one years.'):
  check(edit(('eighteen years;','eighteen years; '+t)),[])
  check(edit(change=lambda a:a['pp'].append(dict(prov_id='add',text=t))),[])
 check(edit(('marriage, with the sanction of the Supreme Court','marriage, with the sanction of the OtherSupreme Court')),[])
 print('age: actual, 6 variants, 25 vetoes and 2 omissions')
 # Fix the interpreted capacities independently of the SMT query builder.
 d,r,e,c,groups=p.capacity[0];v=p.vars(r.guard)|p.vars(e.guard)|p.vars(c.guard)|p.vars(d.guard);count=0
 for years in (16,17,18,19,20):
  for male,now,plan,court,own,power,bar in itertools.product((False,True),repeat=7):
   data={'age':years,'is minor':years<18,'male in male/female pair':male,'upon marriage':now,'in contemplation of marriage':plan,'with the sanction of the supreme court':court,'own property':own,'power over property':power,'express bar on exercise':bar};env={x:data[x.measure]for x in v}
   actual=evaluate(p,AND(r.guard,NOT(c.guard),NOT(e.guard)),env)
   expected=not male and years==17 and (now or plan) and court and (own or power and not bar)
   assert actual==expected;count+=1
 print(count,'truth vectors agree')
if __name__=='__main__':main()
