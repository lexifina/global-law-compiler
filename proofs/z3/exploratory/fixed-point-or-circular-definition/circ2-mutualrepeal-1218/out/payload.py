# proof-id: pf-54bd028fdaf2
# Content model. Do not assume r -> d or pre-set the conflict flag.
from z3 import *
# Stipulated knowledge: no independent lead, only clinical instructions
# or a patient identifier would individualise the episode.
local,unit,general,identity,instruction,lead = Bools('local unit general identity clinical_instruction independent_lead')
written,number,readback,book,cwc,court,need = Bools('written numbered readback book CWC court care_details')
police=Or(local,unit)
content=Or(general,identity,instruction,lead)
received=And(police,content)
# Section 19(2),(6) downstream, assuming no immediate (5) emergency.
follow=Implies(received,And(written,number,readback,book,cwc,court,need))
# Identification here links this child to this treatment episode by assumption.
disclosed=And(police,Or(identity,instruction))
def query(label,expected,*terms):
 s=Solver();s.add(*terms);ans=s.check()
 assert ans==expected,(label,ans,expected)
 print('PASS',label,':',ans)
episode=And(police,Or(identity,instruction,lead))
query('strict 19(6) cannot skip committee',unsat,received,follow,Not(cwc))
query('strict 19(6) cannot skip court',unsat,received,follow,Not(court))
query('strict 19(6) cannot skip care details',unsat,received,follow,Not(need))
query('strict 19(6) alone does not demand identity',sat,received,follow,Not(identity),Not(instruction),Not(lead))
query('episode report possible with follow-up',sat,episode,follow,Not(lead))
query('no safe episode payload even before follow-up',unsat,episode,Not(lead),Not(disclosed))
query('no safe episode payload with follow-up',unsat,episode,follow,Not(lead),Not(disclosed))
query('anonymous clinical instruction still protected',unsat,episode,follow,Not(identity),Not(lead),Not(disclosed))
query('general allegation accepted permits joint compliance',sat,received,follow,general,Not(lead),Not(disclosed))
query('new independent safe lead permits joint compliance',sat,episode,follow,lead,Not(disclosed))
query('identity not protected on narrower reading',sat,episode,general,identity,follow,Not(lead),Not(instruction))
