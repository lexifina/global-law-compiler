# proof-id: pf-464fafce001e
# Decree 20-199 unless O=ord.06-03. Full texts and scope in sources and prereg/1.md
from z3 import *
from wll_z3 import venn_slot_match,formula_key_memo
import sys,json,time
seed=int(sys.argv[1]); witness='reach'
n,grades,corps,branches,partners,unions=Ints('n grades corps branches partners unions')
# First installation; no old mandates, sections, changes or special regimes. O2–4,8,63,69; 2–7,76–78
facts=[grades==1,corps==1,branches==0,partners==0,unions==0,n>=10,n<21]
cap=If(And(n>=10,n<21),2,0) # 7 restricted domain at roll close
ct=If(n<100,2,0) # 79–80 restricted to same unchanged staff
# Reachability slice only: one eligible grade, workers indexed 0..17 by decreasing
# grade AND general seniority. identities symmetric so signed applicants first.
active,tenured,groupA,ill,suspended,demoted,trainees=Ints('active tenured groupA ill suspended demoted trainees')
roll=active # no secondments (23), no omissions or revisions (24–27)
elig=roll-ill-suspended-demoted-trainees # disjoint, here empty (28–29)
newday,old,close,post,appoint,forward=Ints('newday old close post appoint forward')
reach=[n==18,active==n,tenured==n,groupA==n,ill==0,suspended==0,demoted==0,trainees==0,
       newday==0,old==-14,close<=old-20,post>old-20,post<=newday-15,post<old,
       1<=appoint,appoint<=15,forward>=appoint,forward<=appoint+10,forward<=10] #6,10,22,24,32,35–36
# All required roll fields posted, revised date announced, lone list posted immediately;
# 4 signed applicants incl delegate 0; separate chair+secretary, 4 CAP and 4 future CT
# admin reps (incl means manager), secretariat; all qualified. 10,11,31,35,37–38,83–84,88
reach += [elig>=2*cap,2*cap==4,groupA>=2*cap+2+2*cap+2*ct+1]
# Public at work, secret envelopes, each one intact official ballot, no inscription;
# all 18 choose all four on sole list. Show also ANY uniform capacity 1..4 via
# cyclic choices; no fixed lesser limit stated (39–43); no abstention or nulls (46).
width=Int('width');votes=IntVector('votes',4)
reach += [width>=1,width<=4,2*roll>=n]
for j in range(4):reach += [votes[j]==Sum([If((j-i)%4<width,1,0) for i in range(18)])]
# 44–45 ranked by votes, tie broken by both seniorities; minutes, proclamation, display same day.
rank=[1+Sum([If(Or(v>votes[j],And(v==votes[j],k<j)),1,0) for k,v in enumerate(votes)]) for j in range(4)]
principals=Sum([If(r<=cap,1,0) for r in rank]); elected=Sum([If(r<=2*cap,1,0) for r in rank])
reach += [Distinct(rank),principals==cap,elected==2*cap]
# Universal projection over ALL prior polls, including other rankings, dates and vacancies:
# every actual staff delegation fits 7,44–45. Grant arbitrary applications by any of them.
p,a,ps,asig=Ints('principals alternates signedP signedA')
limits=[0<=p,p<=cap,0<=a,a<=cap,0<=ps,ps<=p,0<=asig,asig<=a]
# 91–97. Dates relative to completed CAP election. Universal check relaxes deadline
# to all later dates. Constructive test uses 1 Feb to 1 Apr 2026 (59 days).
election,vroll,listing,assembly=Ints('election vroll listing assembly')
dates=[vroll>=0,listing>=vroll,election>=vroll+20,election>=listing+15,assembly>=election]
# All CAP delegates on roll, staff unchanged, all principals apply duly signed.
base=facts+limits+dates+reach+[width==4,p==principals,a==elected-p,ps==p,
    vroll==12,listing==17,election==37,assembly==44,assembly<=59,appoint<=vroll]
# 95–96: distinct persons, one eligibility class for every name; no seat-type partition.
def exact(pool):
    direct,bounds=venn_slot_match({15:pool},[1,2,4,8])
    return And(2*ct==4,direct) # one region, all permutations allowed
# SAT before adding 96; after deletion of length retain actual signed list of all eligible applicants.
names=Int('names')
for tag,clauses in [('reach',base+[asig==0]),('conflict',facts+limits+[exact(ps)]),
 ('delete95',base+[asig==a,exact(ps+asig)]),('delete96length',base+[asig==0,names==ps,names>0])]+[
 ('width'+str(w),facts+reach+[width==w]) for w in (1,2,3)]:
 key=formula_key_memo(clauses)
 if not seed: print(tag,key);continue
 s=Solver();s.set(random_seed=seed);s.add(*clauses);t=time.time();r=s.check()
 print(json.dumps(dict(key=key,tag=tag,result=str(r),seconds=time.time()-t,seed=seed,
     witness={str(k):str(s.model()[k]) for k in s.model()} if r==sat else None)))
