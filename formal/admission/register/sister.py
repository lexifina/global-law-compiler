import sys,gzip
sys.path.insert(0,'compose')
from solve import *
assert z3.get_version_string()=='4.15.4'
for file in ['compose/pilot-trace.jsonl.gz']:
 C=Counter()
 for d in map(json.loads,gzip.open(file)):
  r=d['row'];q=r['question']; C[(q['kind'],d['fault'],r['verdict'],r['hit'])]+=1
 print(C)
# adversarial IR unit cases, not official instruments
for case,clauses in [ ('field',['Only adults in scope','Minors must do X','Minors must not do X']), ('exception',['Minors must do X unless under 18; except age 40 and up','Age 40 and up']),('require',['Minors must do X; requires adult or aged 40 and up','Age 18 or more and under 18 or age 40+']) ]:
 p=Program({'pp':[{'prov_id':str(i),'text':s} for i,s in enumerate(clauses)]});v=Var('person','age','years')
 def age(i,o,n):return p.atom(p.span(str(i)),'age',v,o,n)
 def a(i,m,g,**kw):p.add(Rule(str(i),p.span(str(i)),'person','X',m,g,**kw))
 if case=='field':a(0,'field',age(0,'>=',18));a(1,'must',age(1,'<',18));a(2,'must-not',age(2,'<',18))
 if case=='exception':a(0,'must',age(0,'<',18),unless=age(0,'<',18),links=[('except','1',p.span('0'))]);a(1,'exception',age(1,'>=',40))
 if case=='require':a(0,'must',age(0,'<',18),links=[('requires','1',p.span('0'))]);a(1,'condition',OR(AND(age(1,'>=',18),age(1,'<',18)),age(1,'>=',40)))
 p.finalize();e=Engine(p)
 for q in limited(p):
  r=e.answer(q);print(case,q.kind,r['verdict'],r['hit'],r.get('positive'),r.get('cvc5'))
