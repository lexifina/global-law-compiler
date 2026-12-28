# proof-id: pf-f5ada65958e9
# glc-prov: {"artefact":{"file":"entry.py","file_sha256":null,"id":"screen-entry","kind":"z3_check"},"places":[{"address":"leg:bs/url:laws.bahamas.gov.bs/cms/images/LEGISLATION/SUBORDINATE/2010/2010-0089/2010-0089_2.pdf#sec:5","expression_key":"e:08286b2e264a9f134640eb3704272cfe76d8c4ee5a2eaf2d203345046cf6d7d7","level":"national","official_scope":"act","official_url":"https://laws.bahamas.gov.bs/cms/images/LEGISLATION/SUBORDINATE/2010/2010-0089/2010-0089_2.pdf","provision_key":"p:00a4dcd39","quote":"(1) Any person who desires to become a beneficiary under the Plan shall apply in person to be registered as a beneficiary in the Form prescribed in the Second Schedule.\n(2) Where a person is unable t…","quote_key":"k:553e67d0f9b17176722a8ef05ab3b9b46da839bd84456be8d3cd459866a6c4a6","quote_sha256":"f535b759055ae704081e0550345f32032b62dd64124cbf0f0b8b3c7a2ddb84e4","role":"context","snapshot":"s:364b54cad3a8766830249de49ea27d067e84eacbedaa251076c352192785a411","span":{"end":1141,"start":0,"text_sha256":"f535b759055ae704081e0550345f32032b62dd64124cbf0f0b8b3c7a2ddb84e4"},"span_basis":"recorded","text_sha256":"f535b759055ae704081e0550345f32032b62dd64124cbf0f0b8b3c7a2ddb84e4","unit":"bs"},{"address":"leg:sz/url:archive.gazettes.africa/archive/sz/2011/sz-government-gazette-dated-2011-08-12-no-89.pdf#sec:191","expression_key":"e:1c17758043e06d0511d448bd370d5030f499661c6774f704bf433720fe28f7be","level":"national","official_scope":"act","official_url":"https://archive.gazettes.africa/archive/sz/2011/sz-government-gazette-dated-2011-08-12-no-89.pdf","provision_key":"p:0226a3x0b","quote":"Transition and savings FIRST SCHEDULE: Language proficiency requirements SECOND SCHEDULE: Knowledge and Skill Requirements for Aircraft Maintenance Engineer Licensing THIRD SCHEDULE: Offences and Pen…","quote_key":"k:85d4b962bcc29c76b4ac8152495b832fbdecbe570d22e9e958c18a569beea31c","quote_sha256":"5a2d3b7162714745887962a792e88c24a29586a18f1c93449ae68a8fa74ecbb5","role":"context","snapshot":"s:d8007ce1c0c64e8cb004e0cd462dbfcde0375c882ad3568cf2f63bd80e05c1d1","span":{"end":272076,"start":0,"text_sha256":"5a2d3b7162714745887962a792e88c24a29586a18f1c93449ae68a8fa74ecbb5"},"span_basis":"recorded","text_sha256":"5a2d3b7162714745887962a792e88c24a29586a18f1c93449ae68a8fa74ecbb5","unit":"sz"}],"schema":"glc-prov/1","store":"g:27da0257edba36b25b821d5c3b687775431344dbc33bb7384951589f8a065369"}
"""Two entry conditions that look circular and are not: Bahamas (register of beneficiaries) and Eswatini (licence with a type rating).
Text: Bahamas, National Prescription Drug Plan regulations section 5: nobody is registered as a beneficiary unless "registered with the National Insurance Board"; Eswatini,
Personnel Licensing regulations 16(5)-(6), conversion of a foreign commercial or airline licence: no licence unless "there is included in the licence an aircraft type rating"; the Authority "may transfer a type rating from a foreign
licence" if the type is on it, the pilot is current and the type is registered in Swaziland.
Encoded: necessary conditions only; there is no duty to register or to grant. Assumed: the two Bahamian registers are different ones; other conditions are met.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[5] / 'lib'))
from z3 import *
from claim import always, check, control, done

board, form, certificate, identity, plan = Bools('board form certificate identity plan'); bahamas = [Implies(plan, And(board, form, certificate, identity))]
foreign, current, local, transfer, included, grant, held = Bools('on_foreign_licence current registered transfer included grant licence_held')
eswatini = [Implies(transfer, And(foreign, current, local)), Implies(grant, included), Implies(included, transfer)]
check('Bahamas: a first entry in the plan is possible', 'sat', bahamas, plan)
always('Bahamas: nobody enters without the Insurance Board registration', Implies(plan, board), bahamas)
check('Eswatini: a first licence is possible, with the transferred rating in it', 'sat', eswatini, grant, Not(held))
always('Eswatini: and only for a type on the foreign licence, with a current pilot', Implies(grant, And(foreign, current, local)), eswatini)
control('planted fault: were a rating to need a licence already held, no first licence would be possible', 'unsat', eswatini, Implies(included, held), grant, Not(held))
control('planted fault: were the plan its own condition, a first entry would be impossible', 'unsat', bahamas, Implies(plan, held), plan, Not(held))
done()
