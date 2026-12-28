# proof-id: pf-bc0152d1439f
"""United States, 28 U.S.C. sections 1291, 1294, 1295(a)(1) and 1631 with Christianson v. Colt, 486 U.S. 800 (1988): a transfer that is sent back.
Text: section 1631 as in enumerate_routes.py; the Court: a transfer accepted as "plausible" is not to be reopened, save for the exceptions to the law of the case.
Encoded: each court's view on whether the case arises under patent law, whether it finds the other's ruling plausible, an exception, the interest of justice;
then the claims in the case, each with its theories. Assumed: one appealable decision, no compulsory patent counterclaim unless stated.
Only the first two transfers happened; the later rounds show what the statute alone would allow.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'lib'))
import re
import z3 as z
from z3 import *
import claim
from claim import always, control, done, equal

CONTROL = re.compile(r'''^change |^no cycle if|irrevocable|p818|once|mandate''')
def ask(label, want, *facts): return claim.check(label, str(want), *facts, control=bool(CONTROL.search(label)))
# True = Federal Circuit; False = Seventh. The appeal and record are constant.
def test(label,terms,want=unsat,show=()): ask(label,want,*terms)
# A single qualifying district decision, no other special jurisdiction.
# View at each court: does the action arise under patent law?
F,R,objective,counter=Bools('patent_at_F patent_at_7 true_patent compulsory_patent_counterclaim')
plF,plR,justF,justR=Bools('plausible_F plausible_7 justice_F justice_7')
excF,excR=Bools('exception_F exception_7')
valid,initialOK,cert,answer,abandon,cap,strict=Bools('covered eligible cert_result binding_answer withdrawn once objective_gate')
fixed=[valid,initialOK,Not(counter),Not(cert),Not(answer),Not(abandon),Not(cap),Not(strict)]
facts=[Not(F),R,Not(plF),Not(plR),justF,justR,excF,excR]
# First decision has no prior transfer. Incoming decisions trigger law of case.
def transfer(h,incoming,d):
    destination=Or(If(h,F,R),counter)
    reconsider=Or(Not(incoming),And(Not(If(h,plF,plR)),If(h,excF,excR)))
    return And(valid,initialOK,Not(Or(cert,answer,abandon)),Not(And(cap,incoming)),
               reconsider,If(h,justF,justR),h!=destination,d==destination,
               Implies(strict,d==Or(objective,counter)))
a,b,c=Bools('holder_A holder_B holder_C')
cycle=[a!=b,transfer(a,True,b),transfer(b,True,a)]
entry=[transfer(True,False,b),transfer(b,True,c),transfer(c,True,b)]
test('initial F then two incoming reviews; same appeal',fixed+facts+entry,sat,[F,R,b,c])
test('reachable closed two-state walk',fixed+entry+cycle,sat,[a,b,F,R,plF,plR])
test('no cycle with common interpretation',fixed+cycle+[F==R])
test('no cycle if either court accepts its own jurisdiction',fixed+cycle+[Or(F,Not(R))])
test('no cycle if either incoming transfer plausible',fixed+cycle+[Or(plF,plR)])
test('no cycle if either exception withheld',fixed+cycle+[Not(And(excF,excR))])
test('no cycle if either justice finding withheld',fixed+cycle+[Not(And(justF,justR))])
for flag in fixed:
    test('change '+str(flag)+' alone', [x for x in fixed if not x.eq(flag)]+[Not(flag)]+cycle)
# Given actual merits of routing (no patent necessity), first transfer sound, return not.
accurate=[Not(objective),Not(counter),Not(F),Not(R)]
test('controlling reading: F to Seventh',fixed+accurate+[transfer(True,False,False)],sat)
test('controlling reading: no return',fixed+accurate+[transfer(False,True,True)])
test('both transfers objectively valid even with conflicting findings',fixed[:-1]+[strict]+facts+cycle)
test('disagreement alone: both courts think they can hear',fixed+[F,Not(R)]+cycle)
# Distinguish declining to transfer from a merits judgment, 486 US 818.
lacks,merits,justice=Bools('finds_no_power merits justice')
test('merits despite want, without constraint',[lacks,justice,merits],sat)
test('merits despite want, with p818',[lacks,justice,merits,Implies(lacks,Not(merits))])
# Freeze the first jurisdiction ruling, even when a recipient thinks it wrong.
# Its destination b is then controlling on all subsequent transfers.
test('irrevocable first ruling',fixed+entry+[c==b])
# Close the converse: no hidden obstacle in the selected local transition rules.
test('fixed adverse views suffice: counterexample',fixed+facts+[
    Not(And(transfer(True,False,False),transfer(False,True,True),transfer(True,True,False)))])
# Missing one ordinary exit does not itself require a transfer.
test('no higher answer but justice withheld',fixed+[Not(justR),transfer(False,True,True)])
# A stronger state accounting for *which* previous ruling remains law of case.
# Each Boolean destination names F (true) or Seventh (false). History after
# the initial transfer may retain first, latest, or both decisions.
def respect(holder,ruling):
    # an unexceptional/plausible controlling ruling forecloses departure
    return Or(If(holder,F,R)==ruling,
              And(If(holder,excF,excR),Not(If(holder,plF,plR))))
first,latest=Bools('first_transfer latest_transfer')
# At R after F's initial transfer: first=latest=R. Then at F: first=R,
# latest=F. Back at R both are R. In addition record which *distinct*
# rulings have ever been made, to avoid discarding the earlier conflict.
def ledger(h,l,seenF,seenR,d,nl,nf,nr):
    return And(transfer(h,True,d),l==h,respect(h,first),respect(h,l),
               Implies(seenF,respect(h,True)),Implies(seenR,respect(h,False)),
               nl==d,nf==Or(seenF,d),nr==Or(seenR,Not(d)))
ledger_path=[transfer(True,False,first),Not(first),latest==first,
    ledger(False,latest,False,True,True,True,True,True),
    ledger(True,True,True,True,False,False,True,True),
    ledger(False,False,True,True,True,True,True,True)]
test('retaining first, latest and both rulings: saturated ledger returns',fixed+facts+ledger_path,sat)
test('saturated ledger: first ruling never displaced',fixed+ledger_path+[R==first])
# A different legal reading: transferor gets only one transfer decision ever
# for this appeal (contrast p818: choice of remedies after finding want).
def unused(h,sentF,sentR): return Not(If(h,sentF,sentR))
prior=[unused(True,False,False),unused(False,True,False)]
test('one use per court still permits historical return',fixed+facts+entry[:2]+prior,sat)
# With two courts, for any three transfers in a row: the third court to send the case on is one of the first two.
sender=Bools('sender_1 sender_2 sender_3')
test('one use per court prevents third transfer',[sender[0]!=sender[1],sender[1]!=sender[2],sender[0]!=sender[2]])
# pp 814-15 and 821-24: does a later patent claim count? Distinguish a
# claim actually litigated from a patent issue raised only as a defense.
initial,added,allowF,allowR=Bools('initial_patent added_patent accept_added_F accept_added_7')
construction=[F==Or(initial,And(added,allowF)),R==Or(initial,And(added,allowR))]
test('defense only: no second forum under either construction',fixed+construction+[Not(initial),Not(added)]+cycle)
test('shared reading of later claim cannot cycle',fixed+construction+[allowF==allowR]+cycle)
test('later claim accepted by both: F keeps',fixed+construction+[added,allowF,allowR,transfer(True,False,False)])
test('split about counting a later claim can supply adverse views',fixed+construction+[Not(initial),added]+entry,sat,[allowF,allowR])
# Mandate binds only after the attempted merits ruling has been vacated.
# Re-use the same transfer mechanism with an authoritative destination,
# instead of treating the mandate solely as an absorbing exit.
def on_mandate(h,d,forum): return And(valid,initialOK,h!=forum,d==forum)
mandated=on_mandate(True,False,False)
test('two transfers followed by directed transfer to Seventh',fixed+facts+entry[:2]+[mandated],sat)
holder,named,onward=Bools('holder named_court onward')
test('directed recipient cannot retransfer under same mandate',fixed+facts+[on_mandate(holder,named,named),on_mandate(named,onward,named)])
# Historical fork, 486 US 807,809-15. M=monopolization, G=group boycott.
# alt means the reader sees at least one independently sufficient nonpatent
# theory; patent_route means the disputed theory otherwise qualifies. The
# latter is a generous assumption, not a finding on substantiality.
created,m,g,consent,added_by_consent=Bools('patent_created M_route G_route consent count_consent')
fm,fg,rm,rg,om,og=Bools('F_alt_M F_alt_G Seventh_alt_M Seventh_alt_G actual_alt_M actual_alt_G')
def forum(alt_m,alt_g):
    return Or(created,And(m,Not(alt_m)),And(g,Not(alt_g)),And(consent,added_by_consent))
history=[Not(created),Not(consent),om,og,F==forum(fm,fg),R==forum(rm,rg),objective==forum(om,og)]
# Only M need be disputed. G is held at a shared alternative to isolate it.
reading=[fm,fg,Not(rm),rg,m]
test('historical claim structure entails Seventh despite disputed routes',history+[objective])
test('recognizing both alternatives bars any return',fixed+history+[rm,rg]+cycle)
test('disagreement on M alone generates the full walk',fixed+history+reading+entry,sat,[fm,rm,F,R,objective])
test('without otherwise qualifying M theory the isolated split fails',fixed+history+reading[:-1]+[Not(m)]+entry)
test('recognition at both courts: initial F transfer remains possible',fixed+history+[fm,fg,rm,rg,transfer(True,False,False)],sat)
test('historical claim structure plus correct transferee test',fixed[:-1]+[strict]+history+reading+entry)
test('no consent cannot change forum even if consent amendment accepted',history+[added_by_consent,objective])
test('patent-created cause in both courts bars round trip',fixed+history[1:]+[created]+cycle)
done()
