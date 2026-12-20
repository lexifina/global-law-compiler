# proof-id: pf-445d78cd2bcb
# Additional court readings, executed in the same namespace as the main gates.
from proof import *
# A30(5) actually refers to A12, a counting rule. Test no exception at all,
# as well as the Court's charitable interpretation (already in strict).
check('J106 literal: no exception and eight seats',unsat,locked,P>=10,ratio)
check('J107 no other exceptional seat/recusal pair',unsat,R>7,exception,Or(S!=15,R!=8))
check('J109 seven recusals at full strength',unsat,S==15,R==7,live,Not(skip),remove)
check('J109 six recusals at full strength',unsat,S==15,R==6,live,Not(skip),remove)
check('J109 five recusals control',sat,S==15,R==5,E==0,live,Not(skip),remove)
# J35,103 and Interpretation 599. Counterfactual constitutional protection
# before judgment. Do not confuse this with the statutory stay in proof.py.
power,request,harm,urgent,no_other,balance,protection=Bools(
 'power request harm urgent no_other balance protection')
protect=And(live,S==8,R==0,P==5,Y==3,Not(stay),Not(remove),
            protection,Implies(protection,And(power,request,harm,urgent,no_other,balance,ratio)))
check('independent interim route with reduced denominator',sat,protect,E==3)
check('independent interim route eight counted',unsat,protect,E==0)
check('interim route without favorable balance',unsat,protect,Not(balance))
check('interim route without constitutional source',unsat,protect,Not(power))
# Least support: separate two petitions under the same law. A41 extension
# needs another judgment. Old/repeated petitions may be given every advantage.
# Each integer is a rank of justification, not a date. To derive a new
# declaration one must pass the gate independently or have an earlier
# effective invalidation. Publication follows formation (A36/37/51/52).
a,b,ext=Bools('a b extension')
va,ea,vb,eb,x=Ints('va ea vb eb x')
prior=Bool('prior_effect')
chain=And(live,S==8,R==0,E==3,P==5,Y==5,Not(stay),Not(remove),
          Implies(a,And(0<=va,va<ea,Or(strict,And(ratio,Or(skip,prior,And(b,eb<va)))))),
          Implies(b,And(0<=vb,vb<eb,Or(strict,And(ratio,Or(skip,prior,And(a,ea<vb)))))),
          Implies(ext,And(admit,Or(And(a,ea<x),And(b,eb<x)))))
check('two petitions cannot authorize each other',unsat,chain,Not(prior),Not(skip),Or(a,b))
check('extension cannot be first authority',unsat,chain,Not(prior),Not(skip),ext)
check('independent displacement allows judgment and extension',sat,chain,Not(prior),skip,a,ext)
# Specificity: does the subject of the declaration change the very condition
# for making it? Here remove retains its original meaning (removal of floors),
# while grant is the judgment against the selected target (A51-52).
self_target,grant=Bools('self_target grant')
scope_start=Int('scope_start')
contrast=And(live,S==8,R==0,E==3,P==5,Y==5,Not(stay),grant,
             remove==And(grant,self_target),Implies(grant,merits))
# Deliberately allow the decision to borrow its own effect, as a diagnostic.
borrow=And(contrast,skip==Not(after))
check('post-state grant directed at own floors',sat,borrow,self_target)
check('post-state grant directed only at unrelated rule',unsat,borrow,Not(self_target))
check('unrelated rule with independent displacement',sat,contrast,Not(self_target),skip,after)
# A52: retrospective scope of a remedy vs prior existence of authority to issue it.
retro=And(contrast,self_target,scope_start<vote,vote<effect)
check('retroactive scope treated as prior authority',sat,retro,skip==And(remove,scope_start<=vote))
check('retroactive scope but order must exist first',unsat,retro,skip==And(remove,effect<=vote))
check('independently authorized retrospective remedy',sat,retro,skip)
