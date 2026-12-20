"""Stipulated test of co-applicability. Does not establish force, priority, facts or viability.
Each side separately returns a proposed case description, no seeding it with the other rule's result.
The two recognizers may share an ontology but not inferred slots. inspect/replay perform the joins.
"""
from bind import *
from route import keys,joined

def event(actor,action,trigger,place,unit,target,when='2026-12-16'):
 return dict(zip(keys,(actor,action,trigger,place,when,unit,target),strict=True))

def conditional(q,a,b,ea,eb,auth,notes,version=('first','second'),names=('syntax A','token B')):
 k=q['type'];require(k in joined);require(len(ea)==len(eb)==len(auth)==len(version)==2)
 require(all(set(x)==set(keys) for x in ea+eb));ds=q['docs'];require(len(ds)==2)
 def grounds(note,i=None):return dict(because=note,refs=[0,1] if i is None else [i])
 def node(expr,children):return dict(when=expr,unless=children,basis=grounds('test input'))
 guard=[[['covered','=','1']]];exc=[[['excepted','=','1']]]
 sides=[];rules=[]
 for i,(x,y,t,l) in enumerate(zip(ea,eb,auth,version,strict=True)):
  support=grounds('stipulated only',i);terms=grounds('proposed reading of quoted rule',i)
  sides.append(dict(source=i,event=x,version=l,authority=t,binding=support,terms=terms,coverage=support,force=support,guard=node(guard,[node(exc,[])]),**{'from':x['time'],'to':x['time']}))
  rules.append([[y[k] for k in keys],l,t,i,y['time'],y['time'],[[[[['excepted','=','1']]],0],[[[['covered','=','1']]],1]]])
 facts=dict(ea[0],covered='1',excepted='0');assume=grounds('test only');priority='Use stated ranks only.' if k=='precedence' else 'Compare before resolving priority, assuming no override.'
 w=dict(facts=facts,possible=guard,support=dict.fromkeys(facts,assume),sides=sides,priority=grounds(priority),feasibility=assume,orders=[],open=[])
 trace=dict(facts=dict(eb[1],covered='1',excepted='0'),possible=[[['covered','=','1']]],rules=rules,orders=[],open=[])
 h='What if both texts bound this same case on the chosen day? All coverage and other qualifications assumed, no exclusions or exceptions, feasibility stipulated. '
 return combine({**q,'title':'narrow'},a,b,ea[0]['unit'],[h+notes[0],notes[1]],*names,scopes=(w,trace))
