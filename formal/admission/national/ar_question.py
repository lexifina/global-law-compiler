"""Three-option first-vote promotions. Conditional printed arithmetic, research only."""
import itertools as it
from dual import *
from ar_bind import load,sites,sha,D

def source():
 packet=load();f=Path('ar-fields').read_bytes()
 require(sha(f)=='6d76b0948284e831c7744fa35eafaa948939b209bd86bef5758eae73d292dc69','reading')
 # Frozen Spanish fragments. No defaults if any trigger changes.
 a=list(sites(*packet));require(len(a)==11,'clauses');first=a[2][2];effect,fallback,second,pair=(i[2] for i in a[4:8])
 require('dos terceras partes' in first and 'cada Cámara' in first,'quorum')
 require('mayoría absoluta de los presentes' in effect and fallback.startswith('Si no se obtuviere esa mayoría') and 'segunda vez' in second,'trigger')
 require('a las dos personas' in pair and 'mayor número de sufragios' in pair,'shortlist')
 return sha(f)

def plans():
 p=list(map(''.join,it.permutations('ABC')))
 for s,t in it.product(p,repeat=2):
  if s.replace('A','')==t.replace('A','') and s.index('A')>=t.index('A'):yield s+'_'+t

def engine(x,i,lowest=False):
 first={k:z.Sum([v for pair,v in x.items() if pair[i]==k])for k in 'ABC'}
 ranks=z.And([first[k]!=first[l] for k,l in it.combinations('ABC',2)])
 contenders=[];forA=[];againstA=[]
 for rival,outside in ['BC','CB']:
  sign=(lambda a,b:a<b) if lowest else (lambda a,b:a>b)
  admit=z.And(sign(first['A'],first[outside]),sign(first[rival],first[outside]))
  v=z.Sum([v for pair,v in x.items() if pair[i:i+3].index('A')<pair[i:i+3].index(rival)])
  n=z.Sum(list(x.values()))
  contenders.append(admit);forA.append(z.And(admit,2*v>n));againstA.append(z.And(admit,2*(n-v)>n))
 return first,ranks,z.And([2*v<=n for v in first.values()]),contenders,z.Or(forA),z.Or(againstA)

def trace(m,lo=False,invert=False):
 # Separate executable election: re-tally a multiset ballot by ballot, sorting once.
 # No assumption about final opponent. A tied/unresolved result is not a win.
 hist=[[],[]];require(set(plans())==set(m) and all(type(v)==int and v>=0 for v in m.values()),'type')
 for plan,v in m.items():
  before,after=plan.split('_');a=list(before);a.pop(a.index('A'));a.insert(after.index('A'),'A');require(after==''.join(a) and before.index('A')>=after.index('A'),'change')
  for h,s in zip(hist,(before,after)):h.extend([s]*v)
 n=len(hist[0]);require(2<=n==len(hist[1]),'attendance')
 rows=[]
 for ballots in hist:
  first={c:sum(s.startswith(c) for s in ballots) for c in 'ABC'};require(len(set(first.values()))==3 and max(first.values())<=n//2,'first round')
  pool=sorted(first,key=first.get,reverse=not lo)[:2]
  marks=[next(c for c in s if c in pool)for s in ballots];last={k:marks.count(k) for k in pool}
  winner=next((k for k,v in last.items() if (v<n-v if invert else v>n-v)),None)
  rows.append(dict(first=first,second=last,winner=winner))
 require(rows[1]['first']['A']>rows[0]['first']['A'],'support')
 return rows

def main():
 fields=source();x={p:z.Int(p) for p in plans()};require(len(x)==12,'plan types');pop=list(x.values());n=z.Sum(pop)
 r=Pair(pop);base={k+':count':v>=0 for k,v in x.items()};base['two nonempty chambers']=n>=2
 s,a,b,u,w,l=engine(x,0);t,d,e,v,y,h=engine(x,4)
 conditions={'before order':a,'before fallback':b,'after order':d,'after fallback':e,'increase':t['A']>s['A']}
 goals={'first win':w,'later loss':h};allh={**base,**conditions,**goals};cs=list(allh.values());bg=list(base.values());joint=bg+list(conditions.values());
 r.run('background',bg,'sat');r.run('joint',joint,'sat');r.run('opposite_free',bg+[z.Not(z.And(w,h))],'sat')
 stable=r.run('opposite',joint+[w,y],'sat');c=trace(stable);require([u['winner']for u in c]==['A','A'],'clean outcome')
 # These proofs do NOT require fixing the number of attendees, trigger or rank order.
 r.run('majority_lost',bg+[2*s['A']>n,2*t['A']<=n],'unsat')
 r.run('outsider',joint+[w,z.Not(z.Or(v))],'unsat')
 r.run('same_pair',bg+[w,h,z.Or([z.And(f,g)for f,g in zip(u,v)])],'unsat')
 value,m=r.least(cs,n,2);replayed=trace(m)
 def win_then_lose(q):return q[0]['winner']=='A' and q[1]['winner']in ('B','C')
 require(win_then_lose(replayed),'real replay')
 for mult in [2,7,23]:require(win_then_lose(trace({k:v*mult for k,v in m.items()})),'scaling')
 attacks={};fix=[x[k]==m[k]for k in m]
 r.run('clean',cs+fix,'sat')
 for name,flags,clauses in [('low_shortlist',{'lo':True},[engine(x,0,True)[4],engine(x,4,True)[5]]),('invert_winner',{'invert':True},[l,y])]:
  changed=trace(m,**flags);require(not win_then_lose(changed) and changed!=replayed,'mutant')
  r.run(name,joint+clauses+fix,'unsat');attacks[name]=changed
 # Avoid mistaking an unchanged optimum for a live condition.
 deletions=r.deletions(allh,[n<value]);live={}
 for key,cond in {**conditions,**goals}.items():
  live[key]=[bool(r.run(prefix+key,bg+[f]))for prefix,f in [('on:',cond),('off:',z.Not(cond))]]
 print(value,m,replayed,attacks,c);print('not necessary',list(k for k,b in deletions.items() if not b));print('not live',list(k for k,b in live.items()if not all(b)))
 r.save('ar-result.gz',source=D,fields=fields,minimum=value,profile=m,plain=replayed,attacks=attacks,control=c,deletions=deletions,live=live)
if __name__=='__main__':main()
