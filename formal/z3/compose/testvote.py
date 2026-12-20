from testlinear import fixture
from run import *
for threshold in ('five','two thirds','four','six'):
 a=fixture(threshold);a['pp'][1]['text']+=' In the event of an equality of votes the chairperson shall have a second or casting vote.'
 p,z,_,_=solve(a);print(threshold,[(w['question'].kind,w['positive']['result'],w['signal'])for w in z]);assert len(z)==3
 assert [w['question'].kind for w in z if w['signal']]==(['turnout'] if threshold=='five' else ['cross'] if threshold=='six' else [])
 if threshold=='five':
  assert z[-1]['cvc5']['positive']=='unsat' and z[-2]['positive']['result']=='sat' and not any(w['hit'] for w in z)
