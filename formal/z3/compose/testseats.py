"""Uses the local scratch from gather.py with the same stable key order as match.py."""
from match import cases
from run import solve
import copy

def act(a,edit=None):
 a=copy.deepcopy(a)
 if edit:
  s,r=edit;assert sum(v['text'].count(s) for v in a['pp'])==1
  for v in a['pp']:v['text']=v['text'].replace(s,r)
 p,rs,b,c=solve(a);assert b['result']=='sat'
 out={}
 for z in rs:
  assert z['unresolved'] and not z['hit'] and z['negative']['result']=='sat'
  if z['signal']:assert z['cvc5']['positive']==z['positive']['result']=='unsat'
  out[z['question'].kind]=z
 return out

def test():
 n=0
 for key,i,edited,a,_ in cases():
  if i not in (4,6,63):continue
  n+=1;r=act(a)
  def flag(k):return r[k]['positive']['result']=='sat'
  if i==4:
   assert flag('meeting-extra') and flag('cross')!=edited and flag('turnout-extra')!=edited
   if edited:assert r['turnout-extra']['signal']
   ref='co-opted under subsection (6)'
   for dst in (5,9,16):
    arm=act(a,(ref,ref[:-2]+str(dst)+')'));assert not any(k.endswith('-extra') for k in arm)
  if i==6:
   assert flag('meeting-extra') and flag('cross') and flag('turnout-extra') and flag('turnout')!=edited
   if edited:assert r['turnout']['signal']
  if i==63:
   assert r['roster']['signal']
   for j in range(3):assert r['roster'][f'live{j}']['result']=='sat'
   # Move the declared total, or add a slot: each independently feasible.
   for e in [('seven other members','six other members'),('one other member.','two other members.')]:
    z=act(a,e)['roster'];assert z['positive']['result']=='sat'
   for more in [', except when a vacancy exists.', '. (g) one member.', '. A further member shall be appointed.']:
    assert 'roster' not in act(a,('one other member.','one other member'+more))
   # No question at all for omission, party, or residual qualifier.
   for e in [('includes the chairperson','means chairperson'),('one other member.','one or two other members.'),('The members of the board shall consist','The members of the council shall consist')]:
    assert 'roster' not in act(a,e)
  print(key,i,[(k,flag(k)) for k in r])
 assert n==6
if __name__=='__main__':test()
