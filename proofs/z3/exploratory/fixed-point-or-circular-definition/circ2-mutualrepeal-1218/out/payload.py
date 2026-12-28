# proof-id: pf-54bd028fdaf2
"""India, POCSO Act 2012 section 19 and Mental Healthcare Act 2017 section 23: must a psychiatrist who learns of an offence against a patient tell the police?
Text: 19(1) any person who "has knowledge that such an offence has been committed, he shall provide such information"; 23(2) health professionals "shall have a
duty to keep all such information confidential which has been obtained during care or treatment", with exceptions (a) to (g).
Encoded: what a report contains (general allegation, identity, treatment detail, independent lead) and whether it discloses protected information.
Assumed: no exception of 23(2) applies; "such information" is read as identifying the episode. Under the wider reading a general report is enough.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'lib'))
from z3 import *
from claim import always, check, control, done

told, general, identity, treatment, lead = Bools('police_told general identity treatment_detail independent_lead')
episode = And(told, Or(identity, treatment, lead)); anyone = And(told, Or(general, identity, treatment, lead)); disclosed = And(told, Or(identity, treatment))
both = Exists([told, general, identity, treatment], And(episode, Not(disclosed)))
always('a report of this episode that discloses nothing protected exists exactly when there is an independent lead', both == lead)
check('without a lead no report satisfies both acts', 'unsat', episode, Not(lead), Not(disclosed))
check('treatment detail alone, with no name, is still protected', 'unsat', episode, Not(lead), Not(identity), Not(disclosed))
control('if a general allegation counts as "such information", both can be met', 'sat', anyone, Not(lead), Not(disclosed))
control('if identity is not health information, both can be met', 'sat', episode, Not(lead), Not(And(told, treatment)))
done()
