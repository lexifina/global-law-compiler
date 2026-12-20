# proof-id: pf-9019c554c67d
# With streams/lib/z3 on PYTHONPATH; run python proof.py 17 then 89. Evidence in prereg/.
import sys,datetime as dt,json,re
from pathlib import Path
from z3 import *
import wll_z3 as L
job='z3s-rdz3p-by-bayrg6-191120'; seed=int(sys.argv[1]); raw=L.check_sat
def run(*args,**kw):
    kw.update(seed=seed,job=job,use_memo=seed==17);return raw(*args,**kw)
L.check_sat=run
def check(name,C,want,show=()):
    r,m=run(C,show,tag='BY6/'+name); print(name,r,m or '',flush=True);assert r==want
# Sufficient regular branch; all procedural nonnumeric facts as constructed in prereg (not free switches).
def admissible(month,sun,meet,age,res,court,assembly,ordered,notice,finding,file,decision,support):
    return And(month>=59,month<=62,sun==6,meet>0,meet<=22,age>=18,res>=3,Not(court),
               assembly>=46,ordered>=assembly,ordered<=month-6,notice>=90,finding>=79,notice>=finding,
               finding>=file,file>=73,file>decision,decision==58,support>=2000)
# Same documented conditions for all lists; months since prior election; days before ordinary election.
calendar=Ints('month dow meet age res'); proc=Ints('assembly ordered notice finding file decision support')
facts=[v==n for v,n in zip(calendar+proc,[60,dt.date(2028,10,8).weekday(),15,35,120,50,51,100,79,74,58,2000])]
facts+=[admissible(*calendar,False,*proc)]
# LWG21 read published table in order
q=json.loads(Path(__file__).with_name('quotes.json').read_text());t=next(x['quoted'] for x in q if x['official_url'].endswith('BayLWG-21'))
nums=list(map(int,re.findall(r'\| (\d+)[,.]',t)));assert len(nums)==14 and sum(nums[:7])==180 and sum(nums[7:])==91
N=13; I=range(N); state=[0]*N; seats=[[] for i in I]; validity=[]; divisor=2000
for r,(S,D) in enumerate(zip(nums[:7],nums[7:])):
    T=S*1000; turnout=[T//D+int(j<T%D) for j in range(D)]
    first=[[(v-1)//N+(v-N*((v-1)//N) if i==j%N else 0) for i in I] for j,v in enumerate(turnout)]
    assert D<=S and S>D and N*2000+N*S+T<=50000*D and sum(turnout)==T
    direct=[0]*N
    for row,v in zip(first,turnout):
        assert min(row)>0 and sum(row)==v<=50000 and row.count(max(row))==1
        direct[row.index(max(row))]+=1  # 43; winners all qualify checked below
    second=[]; reg=[]; xs=[]
    for i in I:
        a=sum(row[i] for row in first); b=divisor*len(range(i,S,N))-a
        second.append(b);reg.append(a+b);state[i]+=a+b
    assert min(second)>=0 and sum(second)==T and sum(reg)==S*divisor
    for i,v in enumerate(reg):
        x=Int('region%d_%d'%(r,i)); xs.append(x);seats[i].append(x)
        # 42(2) initial divisor, inclusive halves: relaxed ties encompass 42(3).
        facts.extend([x>=0,2*v>=(2*x-1)*divisor,2*v<=(2*x+1)*divisor]);validity.extend([x>=direct[i],x<=S])
    facts.append(Sum(xs)==S);print(r,'votes',reg,'direct',direct,'second',second)
# 42(4),(5); no majority, exclusion, transfer or extra seats. 44/45: S-direct available per slate.
assert all(20*v>=sum(state) and 2*v<=sum(state) for v in state)
W=Ints(' '.join('g%d'%i for i in I));facts.extend(w==Sum(s) for w,s in zip(W,seats))
check('poll',facts,'sat',W)
vector=[v//divisor for v in state];assert vector==[17,17,17,15,15,14,13,13,13,12,12,11,11]
check('other-result-or-adjustment',facts+[Not(And(*(validity+[x==w for x,w in zip(W,vector)])))],'unsat')
# General theorem, all distributions, no assumption about electoral cap or allocation method.
g=L.guaranteed_seats(12,exact=False,tag='BY6'); print(g)
assert all(g[k]=='unsat' for k in ('step','over','within')) and g['first_k']==('sat',{'gs_BY6_k':'13'})
H=Ints(' '.join('h%d'%i for i in I)); floor=[Implies(w>0,h>=1) for w,h in zip(W,H)]
base=facts+L.sainte_lague_outcome(vector,H,12)
check('delete-minimum',base,'sat',H)
check('both',base+floor,'unsat')
check('even-any-awards',facts+[Sum(H)<=12]+floor,'unsat')
check('delete-size',facts+L.sainte_lague_outcome(vector,H,Sum(H))+floor,'sat',H)
check('enlarge',facts+L.sainte_lague_outcome(vector,H,13)+floor,'sat',H)
now=H[:5]; check('current',L.sainte_lague_outcome([85,37,32,32,17],now,12)+[x>=1 for x in now],'sat',now)
