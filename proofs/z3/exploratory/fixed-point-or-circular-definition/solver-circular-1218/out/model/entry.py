# proof-id: pf-f5ada65958e9
# glc-prov: {"artefact":{"file":"entry.py","file_sha256":null,"id":"screen-entry","kind":"z3_check"},"places":[{"address":"leg:bs/url:laws.bahamas.gov.bs/cms/images/LEGISLATION/SUBORDINATE/2010/2010-0089/2010-0089_2.pdf#sec:5","expression_key":"e:08286b2e264a9f134640eb3704272cfe76d8c4ee5a2eaf2d203345046cf6d7d7","level":"national","official_scope":"act","official_url":"https://laws.bahamas.gov.bs/cms/images/LEGISLATION/SUBORDINATE/2010/2010-0089/2010-0089_2.pdf","provision_key":"p:00a4dcd39","quote":"(1) Any person who desires to become a beneficiary under the Plan shall apply in person to be registered as a beneficiary in the Form prescribed in the Second Schedule.\n(2) Where a person is unable t…","quote_key":"k:553e67d0f9b17176722a8ef05ab3b9b46da839bd84456be8d3cd459866a6c4a6","quote_sha256":"f535b759055ae704081e0550345f32032b62dd64124cbf0f0b8b3c7a2ddb84e4","role":"context","snapshot":"s:364b54cad3a8766830249de49ea27d067e84eacbedaa251076c352192785a411","span":{"end":1141,"start":0,"text_sha256":"f535b759055ae704081e0550345f32032b62dd64124cbf0f0b8b3c7a2ddb84e4"},"span_basis":"recorded","text_sha256":"f535b759055ae704081e0550345f32032b62dd64124cbf0f0b8b3c7a2ddb84e4","unit":"bs"},{"address":"leg:sz/url:archive.gazettes.africa/archive/sz/2011/sz-government-gazette-dated-2011-08-12-no-89.pdf#sec:191","expression_key":"e:1c17758043e06d0511d448bd370d5030f499661c6774f704bf433720fe28f7be","level":"national","official_scope":"act","official_url":"https://archive.gazettes.africa/archive/sz/2011/sz-government-gazette-dated-2011-08-12-no-89.pdf","provision_key":"p:0226a3x0b","quote":"Transition and savings FIRST SCHEDULE: Language proficiency requirements SECOND SCHEDULE: Knowledge and Skill Requirements for Aircraft Maintenance Engineer Licensing THIRD SCHEDULE: Offences and Pen…","quote_key":"k:85d4b962bcc29c76b4ac8152495b832fbdecbe570d22e9e958c18a569beea31c","quote_sha256":"5a2d3b7162714745887962a792e88c24a29586a18f1c93449ae68a8fa74ecbb5","role":"context","snapshot":"s:d8007ce1c0c64e8cb004e0cd462dbfcde0375c882ad3568cf2f63bd80e05c1d1","span":{"end":272076,"start":0,"text_sha256":"5a2d3b7162714745887962a792e88c24a29586a18f1c93449ae68a8fa74ecbb5"},"span_basis":"recorded","text_sha256":"5a2d3b7162714745887962a792e88c24a29586a18f1c93449ae68a8fa74ecbb5","unit":"sz"}],"schema":"glc-prov/1","store":"g:27da0257edba36b25b821d5c3b687775431344dbc33bb7384951589f8a065369"}
# Satisfiability of necessary conditions, not positive duties to grant.
from z3 import *
board,form,certificate,identity,plan=Bools('board form certificate identity plan')
bs=[Implies(plan,And(board,form,certificate,identity))]
foreign,current,local,transfer,included,grant=Bools('foreign current local transfer included grant')
# Foreign conversion, one qualifying type, test proposed document contents.
sz=[Implies(transfer,And(foreign,current,local)),Implies(grant,included),Implies(And(grant,transfer),included)]
def test(label,constraints,result):
 s=Solver();s.add(*constraints);assert s.check()==result;print(label,result)
 if result==sat:print(s.model())
test('BS distinct Board registration and new Plan entry',bs+[board,form,certificate,identity,plan],sat)
test('BS missing Board registration',bs+[plan,Not(board)],unsat)
test('SZ proposed licence with permitted transfer',sz+[grant,transfer,included],sat)
test('SZ proposed licence without required content',sz+[grant,Not(included)],unsat)
# Counterreading inserts both a prior-document gate and a ban on starting with a document.
prior=Bool('prior')
test('SZ artificial prior-document gate',sz+[grant,Implies(grant,prior),Not(prior)],unsat)
