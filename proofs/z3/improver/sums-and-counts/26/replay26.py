# proof-id: pf-978987203113
"""Tarczyn, XII/97/24. python proof.py SEED [fresh]; citations in prereg/keys.jsonl.
Construct a family, not every possible poll: blocs of identical facts use shared
variables. Different labels are distinct persons. Count all results for that poll."""
from z3 import *
from wll_z3 import check_sat, memo_get, formula_key_memo
import sys
seed=int(sys.argv[1]); fresh=len(sys.argv)>2; job='z3s-z3030-190750'
def count(xs):return Sum([If(x,1,0) for x in xs])
def vec(k,T=Bool):return [T(k+str(i)) for i in range(7)]
G=range(3); S=range(3,7); C=range(7)  # three independent NGO forms; four senior forms
# §3 resolution, §§7,10,13,14 annex, days from Wed 8 Jan 2025. First formation.
call,file,review,order,notice,poll=Ints('call file review order notice poll')
effective=14+1; close=call+21; end=close+7
steps=[call==19,call>=effective,call<=effective+30,file>call,file<close,
       review>close,review<=end,order>end,order<=end+21,notice==order,
       poll>=notice+7,poll<=end+21] # conservative: meeting itself within period
# simultaneous notices, prescribed contents; no defects, so no call to cure
steps+=Bools('mayorOrder web BIP board reviewByMayor meetingByMayor meetingBoard meetingWeb datePlaceAgendaNames phoneAll')
# §§2-3,8-12, forms: common properties for distinct people. All are senior
# representatives or senior-serving entities' representatives, even designated members.
age,local=Int('age'),Bool('local'); senior=And(age>60,local)
consent=And(*Bools('completeIdentityAddressContactsBio signedDatedA3 consents rights capacity phone dataSignature'))
form=And(consent,*Bools('written directToMayor'))
entity=And(form,*Bools('A1 namedBodyLegalFormAddressContacts authorizedSignatures'))
ngo=And(entity,senior,*Bools('ngoLocalServesSeniors differentFrom1to4'))
# Each of four disjoint blocks of 15 occupies all rows of Annex 2. A
# supporter signing more than once contributes to none. No shared IDs.
sage,multiplicity=Ints('supporterAge signaturesPerSupporter')
valid=And(sage>60,multiplicity==1,*Bools('permanentResident supporterOutsideUTWClubs nameAddressSigned'))
supported=And(senior,form,Bool('A2'),Bool('outsideUTWClubs'),If(valid,15,0)>=15)
nom=[ngo]*3+[supported]*4
n5=count(nom[:3]); n6=count(nom[3:]); called=And(n5>2,n6>3)
# §8(1-4) separate designations by listed bodies, each physical member distinct.
clubs=Int('clubs'); designated=2+2+2+clubs
facts=steps+[entity,senior,Bool('designationsUnderInternalRules'),clubs>=0,called]
# §§15-16. Present distinct resident blocs; representatives at meeting can
# be part of these same blocs. Arbitrary positive sizes. Two optional extra
# blocs submit empty cards and cards marking the first two names respectively.
size=vec('bloc',Int); blank,multi,va,scr=Ints('blank multi voterAge scrutineers')
eligible=And(Bool('present'),Or(And(va>60,Bool('resident')),Bool('ngoRep')))
facts += [eligible,va>60,Bool('resident'),scr==3,blank>=0,multi>=0,*[n>0 for n in size],
          *Bools('secret stamped allNames')]
# first seven blocs each mark one different name. No contribution from 0 or 2 marks.
def tally(i):
 return Sum([If(And(eligible,len(m)==1,i in m),k,0) for m,k in
             [([j],size[j]) for j in C]+[([],blank),([0,1],multi)]])
v=vec('votes',Int); turnout=Int('turnout')
facts += [turnout==Sum(size)+blank+multi,*[v[i]==tally(i) for i in C],Distinct(*v),
          *[v[i]>v[j] for i in [5,6] for j in range(5)]] # neither tie round nor lot
# §§8,9,14,17. Complete set of candidate subsets, ranks by greater votes.
w=vec('elected'); g=count(w[:3]); s=count(w[3:]); fill=Int('UTWfallback')
base=facts+[fill>=0,fill<=If(n6<3,3-n6,0)]
composition=[g==2,s+fill==3,designated+g+s+fill==13]
def returns(split):
 return [w[i]==And(nom[i],count([v[j]>v[i] for j in C if not split or (i in G)==(j in G)])<2) for i in C]
show=[call,file,review,order,notice,poll,age,sage,va,clubs,turnout,blank,multi,*v,*w,fill]
def test(name,conditions,expected):
 key=formula_key_memo(conditions,'|min=');hit=memo_get(key)
 r,m=check_sat(conditions,show,seed,job=job,use_memo=not fresh)
 print(seed,name,key,'hit' if hit else 'miss',r,m);assert r==expected
sample=[clubs==2,blank==0,multi==0,*[size[i]==i+1 for i in C]]
test('facts',base+sample,'sat')
test('composition_without_17',base+sample+composition,'sat')
for split in [False,True]:
 duty=returns(split); tag='lists' if split else 'pool'
 test(tag+'_without_composition',base+sample+duty,'sat')
 test(tag+'_conflict',base+duty+composition,'unsat')
 # no reliance on fixed seats, simultaneous roles, exact vs minimum or even total
 test(tag+'_minimum',base+duty+[g>=2,s+fill>=3],'unsat')
# Even if §9 allowed arbitrary pkt6 substitutes, pooled ballot returns no pkt5.
test('pool_unrestricted6',facts+returns(False)+[g>=2],'unsat')

# ===== IMPROVER #26 additions (19 Dec 2026). Replay above unchanged; below, reading attacks. =====
facts_core = facts[:-10]          # facts without the score order (residents 5,6 above all others)
assert len([0 for i in [5,6] for j in range(5)]) == 10
order_res = [v[i] > v[j] for i in [5, 6] for j in range(5)]            # lead's face: two residents on top
order_ngo = [v[i] > v[j] for i in [0, 1] for j in range(2, 7)]         # two NGO candidates on top
order_mix = [v[i] > v[j] for i in [0, 5] for j in [1, 2, 3, 4, 6]]     # one NGO, one resident on top
# §9(1) «O ile osoby, o których mowa w § 8 pkt. 6 nie wskażą lub wskażą mniejszą ilość członków niż wymieniona,
# wówczas wakujące miejsca uzupełnione zostaną ... przez Słuchaczy UTW»: the lead bounds the UTW fill by
# NOMINATIONS (n6 < 3). Broad reading: «członków» = members, so fill covers pkt-6 MEMBERS below 3.
broad9 = [fill >= 0, fill <= 3 - s]
narrow9 = [fill >= 0, fill <= If(n6 < 3, 3 - n6, 0)]
for split in [False, True]:
  duty = returns(split); tag = 'lists' if split else 'pool'
  test('broad9_' + tag + '_res_top', facts_core + order_res + broad9 + duty + composition,
       'sat' if split else 'unsat')
  test('broad9_' + tag + '_ngo_top', facts_core + order_ngo + broad9 + duty + composition, 'sat')
  test('broad9_' + tag + '_mix_top', facts_core + order_mix + broad9 + duty + composition,
       'sat' if split else 'unsat')
  test('narrow9_' + tag + '_ngo_top', facts_core + order_ngo + narrow9 + duty + composition, 'unsat')
# Exact under broad §9, pooled: a lawful return exists iff both of the two highest are pkt-5 candidates.
topNGO = And(*[count([v[k] > v[j] for k in C]) >= 2 for j in S])   # no resident among the two highest
test('broad9_pool_exact_needs_ngo_top', facts_core + broad9 + returns(False) + composition + [Not(topNGO)], 'unsat')
# §17(2) speaks of a «limit» in § 8 pkt 5-6: cap reading (at most 2 / 3) with the total «liczy 13» dropped.
cap = [g <= 2, s + fill <= 3]
test('cap_pool_res_top', facts_core + order_res + narrow9 + returns(False) + cap, 'sat')
# ... but with the total kept, caps force exactly 2 and 3 again:
test('cap_total_pool_res_top', facts_core + order_res + narrow9 + returns(False) + cap
     + [designated + g + s + fill == 13, clubs == 2], 'unsat')
test('broad9_pool_exact_converse', facts_core + broad9 + returns(False) + [topNGO, fill == 3 - s, clubs == 2, Not(And(*composition))], 'unsat')
print('EXTRA DONE')
