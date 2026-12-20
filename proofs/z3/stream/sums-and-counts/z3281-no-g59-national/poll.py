# proof-id: pf-9278ba52e7aa
# Run from out with streams/lib/z3 on PYTHONPATH. Evidence labels in prereg/1.md.
from z3 import *
from wll_z3 import check_sat
import sys
seed=int(sys.argv[1]); job='z3s-z3281-190700'
def test(label,f,want,show=()):
 r,m=check_sat(f,show,seed,job=job,tag=label,use_memo=seed==281)
 print(seed,label,r,m,flush=True);assert r==want
# G56,57 V11-2,3. Any lawful post-apportionment; Reach.lean chamber complement.
I=range(19); T=169
vec=lambda n:[Int(n+str(i)) for i in I]
s,old,roll,v,b,d,n,sign=map(vec,'s old roll vote blank direct names sig'.split())
formed,filed,approved,age,hour,mon=Ints('formed filed approved age hour mon')
# Dates MMDD same ordinary final year; approval in May. P2,3 new party/no predecessor.
# Even give it any possible application date >= formation or zero=none. No grant inferred.
app=Int('application');grant=Bool('grant')
registered=And(app>0,app<=102,grant)
# G50,61,62 V2-1,2-3,2-6,3-1,3-3,3-4. Uniform local citizens in private jobs.
citizen,resident,excluded,optout,obstruction,withdraw=Bools('citizen resident excluded optout obstruction withdraw')
franchise=And(citizen,resident,age>=18);candidate=And(franchise,Not(excluded),Not(optout))
base=[Sum(s)==T,formed==201,Or(app==0,app>=formed),Implies(grant,app>0),
 filed>=301,filed<=320,approved>=501,approved<=520,age==40,citizen,resident,
 Not(excluded),Not(optout),Not(withdraw),Not(obstruction),
 # G54 V9-1,9-3..5: mon is ordinal of common appointed Monday in Sept, single day
 mon>=1,mon<=4,hour>=9,hour<20]
# V5-1..2,4..13 F2-2. Distinct IDs (district,local index) ordered blocks:
# signatures, nominees, voters, then noncandidate staff. Same roll since prior election.
# All paper forms complete, one distinctive heading, DOB/address attachments, public check,
# notification, approval; no other filing, substitution, cross-list or cross-district candidacy.
lists=[];valid=[];blank=[]
for i in I:
 base += [s[i]>=4,old[i]>=10000,roll[i]==old[i],sign[i]==(old[i]+99)/100,
          n[i]==s[i]+6,v[i]>=1,b[i]>=0,sign[i]+n[i]+v[i]+b[i]+1000<=roll[i]]
 L=And(candidate,franchise,sign[i]>=8,100*sign[i]>=old[i],s[i]<=n[i],n[i]<=s[i]+6,
       formed<filed,filed<331,filed<approved,approved<=601,Not(withdraw))
 lists.append(L)
 # G58 V6-9,11;9-5;10-1,3,5: one local correct stamped folded ballot per checked ID,
 # no envelopes, no advance, accurate public double count. Blank has no party requirement.
 urn=And(franchise,Not(obstruction),hour>=9,hour<20,v[i]+b[i]<=roll[i])
 valid.append(If(And(urn,L),v[i],0));blank.append(If(urn,b[i],0))
 # V11-4 BM top vs empty rival set; positive quotients v/1.4,v/3,... strictly descend.
 # Each of the s-1 awards has the same unique owner. V11-5 ordered candidates then reserves.
 base += [L,valid[i]>0,d[i]==s[i]-1,d[i]+3<=n[i]]
V=Sum(valid);D=Sum(d);total=V+Sum(blank)
# Witness instance, 17*9+2*8; illustrative only. General impossibility does not fix these.
w=[app==0,filed==310,approved==515,mon==2,hour==12]
for i in I:w += [old[i]==100000,v[i]==100,b[i]==0,s[i]==(9 if i<17 else 8)]
test('ordinary',base+w,'sat',[D,V,total,sign[0],n[0],registered])
# G59 V11-7. Instantiate rd043 Norway.lean bmExtra; apply both approval denominators.
# Only filer. Every other party fails lists everywhere; even allow arbitrary computed count
# for lone filer in conflict check. No assumption about division on empty eligible pool.
def extra(reg,computed,t):return And(computed>D,reg,*lists,t<=25*V)
x=vec('extra');C=Int('national');fill=[a==1 for a in x]
def awards(reg,c):return [Implies(Sum(x)>0,And(extra(reg,c,total),extra(reg,c,V)))]
test('any_completion',base+fill+awards(registered,C),'unsat')
# Delete registration only in G59 and statutory mirror. Sole qualified positive party:
# all T national quotients belong to it, no overhang. V11-8 weighted quotient d/(2d+1)
# strictly increases with d; lots free on equal d and votes. V11-10 skip direct, take next.
r=vec('rank');order=[Distinct(*r),Sum(x)==T-D,D<=T]
for i in I:
 order += [r[i]>=1,r[i]<=len(s),d[i]+x[i]+3<=n[i]]
 for j in I:
  if i!=j:order.append(Implies(Or(d[i]>d[j],And(d[i]==d[j],valid[i]>valid[j])),r[i]<r[j]))
# Give one lot order for SAT; all orders were admitted above.
test('delete_registration',base+w+fill+awards(True,T)+order+[r[i]==i+1 for i in I],'sat',[Sum(x),D,V,*r])
