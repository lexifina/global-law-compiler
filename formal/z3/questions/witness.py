"""An applicative reading, not a legal conclusion. Concrete counterexamples, no invented open-domain witnesses."""
from logic import require
from route import digest,canonical,text,keys,joined
from roles import value
import datetime as dt

def day(s):return dt.date.fromisoformat(value('date',s)).toordinal()
def key(s):return value('key',s)
def full(s):require(text(s) and 8<=len(s)<=1000,'supply reasons');return s

def evidence(v,n):
 require(isinstance(v,dict) and set(v)=={'because','refs'});full(v['because'])
 require(type(v['refs'])==list and v['refs'] and all(type(a)==int and 0<=a<n for a in v['refs']),'justify from the record')
 return v['because']+' ['+', '.join(str(i+1) for i in v['refs'])+']'

def atom(q,assignment):
 # one total, named, single-valued variable; inequalities on canonical integer expressions only
 require(type(q)==list and len(q)==3);k,op,v=q;x=assignment[key(k)];key(v)
 if op=='=':return x==v
 if op=='!=':return x!=v
 a,b=[int(value('int',u)) for u in [x,v]];require(op in ('<=','>='))
 return a<=b if op=='<=' else a>=b

def meet(cnf,env,required):
 require(type(cnf)==list and (cnf or not required),'missing constraints')
 ok=True
 for clause in cnf:
  require(type(clause)==list and clause,'empty condition')
  ok &= any([atom(q,env) for q in clause])
 return ok

def test(tree,env,n,depth=0):
 require(depth<10 and set(tree)=={'when','unless','basis'} and type(tree['unless'])==list,'bad or deep guard')
 grounds=evidence(tree['basis'],n)
 on=meet(tree['when'],env,True)
 children=[test(x,env,n,depth+1) for x in tree['unless']]
 return on and not any(w for w,_ in children), (describe(tree['when'])+' ('+grounds+')'+''.join(' unless {'+s+'}' for _,s in children))

def describe(cnf):return ' and '.join('('+' or '.join(' '.join(z) for z in c)+')' for c in cnf) or 'no further condition'

def inspect(k,world,n,sources):
 # named subclaims deliberately require individual evidence; an empty list of unknowns is not an assignment
 require(k in joined);require(set(world)=={'facts','possible','support','sides','priority','open','feasibility','orders'},'incomplete world')
 env=world['facts'];require(type(env)==dict and all(key(k) and key(t) for k,t in env.items()))
 require(all(f in env for f in keys),'incomplete event');d=day(env['time'])
 require(world['open']==[],'unresolved terms');require(meet(world['possible'],env,True),'infeasible witness')
 require(set(world['support'])==set(env),'ungrounded event facts')
 lines=['One proposed case: '+', '.join(f+' '+env[f]+' ('+evidence(world['support'][f],n)+')' for f in sorted(env))+'.','Assume this case is possible provided '+describe(world['possible'])+'. '+evidence(world['feasibility'],n)]
 sides=world['sides'];count=len(sources)
 require(type(sides)==list and len(sides)==count,'unmatched application count')
 require(count>=2 and (count==2 or k=='precedence'))
 for i,z in enumerate(sides):
  require(set(z)=={'event','from','to','version','authority','binding','terms','coverage','guard','source','force'},'incomplete application')
  require(type(z['source'])==int and z['source'] in sources[i],'effect not tied to applicable rule')
  # The event is separately elicited, not copied from the shared date or from the other side.
  require(digest(z['event'])==digest({f:env[f] for f in keys}),'no common actor, act, trigger, place, time, unit or object')
  require(day(z['from'])<=d<=day(z['to']),'outside live version')
  lines.append('Rule '+str(i+1)+' from extract '+str(1+z['source'])+', '+key(z['version'])+' of '+key(z['authority'])+' applies to that case from '+z['from']+' through '+z['to']+'.')
  for t in ('binding','terms','coverage','force'):
   require(z['source'] in z[t]['refs'],'grounds omit rule source: '+t);lines.append(t+': '+evidence(z[t],n))
  active,phrase=test(z['guard'],env,n);require(active,'condition not met or exception applies');lines.append('When: '+phrase+'.')
 # A claimed conflict needs BOTH rules in play. A priority that resolves the conflict is not a clash.
 # For the explicit rank question, rank comparisons are themselves the target, not part of screening.
 lines.append('Priority: '+evidence(world['priority'],n))
 lines.extend(orders(world,n,count,env))
 return '\n'.join(lines)

def orders(world,n,count,env):
 lines=[];steps=world['orders'];require(type(steps)==list)
 for rule in steps:
  require(set(rule)=={'ground','over','source','guard','why'} and rule['ground'] in ('higher','later','special','express'))
  t=rule['over'];require(type(t)==int and 1<=t<=count);a=rule['source'];require(type(a)==int and 0<=a<n)
  live,msg=test(rule['guard'],env,n)
  lines.append(rule['ground']+' priority from extract '+str(a+1)+' over rule '+str(t)+' if '+msg+' because '+evidence(rule['why'],n))
  require(not live,'defeated by priority; not a live pair')
 return lines

def replay(w,b,n):
 """Cross-check A's nested syntax against B's independent postorder schedule. No copying a survives flag."""
 from operator import eq,ne,le,ge
 def truth(cnf):
  out=[]
  for c in cnf:
   vals=[]
   for a,o,v in c:
    u=b['facts'][a];vals.append({'=':eq,'!=':ne}[o](u,v) if o in ('=','!=') else {'<=':le,'>=':ge}[o](int(u),int(v)))
   out.append(True in vals)
  return False not in out
 require(set(b)=={'facts','rules','orders','possible','open'} and b['open']==[],'second scope incomplete')
 require(digest(b['facts'])==digest(w['facts']) and b['possible']==w['possible'] and truth(b['possible']),'different or infeasible witness')
 def checktree(t,program,want):
  stack=[];require(type(program)==list and 0<len(program)<=1000)
  for clause,num in program:
   require(type(num)==int and 0<=num<=len(stack));args=stack[len(stack)-num:];del stack[len(stack)-num:]
   stack.append((dict(when=clause,unless=[s for s,v in args]),truth(clause) and True not in [v for _,v in args]))
  def cut(t):return dict(when=t['when'],unless=[cut(c) for c in t['unless']])
  require(len(stack)==1 and digest(stack[0][0])==digest(cut(t)) and stack[0][1]==want,'different exception tree or outcome')
  return True
 for y,z in zip(b['rules'],w['sides'],strict=True):
  require(digest(y[:-1])==digest([[z['event'][f] for f in keys],z['version'],z['authority'],z['source'],z['from'],z['to']]),'applications differ')
  require(y[4]<=b['facts']['time']<=y[5]);checktree(z['guard'],y[-1],True)
 for y,z in zip(b['orders'],w['orders'],strict=True):
  require(digest(y[:-1])==digest([z['ground'],z['source'],z['over']]));checktree(z['guard'],y[-1],False)

