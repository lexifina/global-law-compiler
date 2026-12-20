"""Pre-labelled pair screen, not a decision about error. No tuning. Run from formal."""
import json,pathlib,itertools,sys,collections,time,re
from identify import S,number,project

def compatible(a,b): # G (complete named key), ? (missing), N (explicit mismatch), X not eligible
 if not a or not b:return 'X'
 if any('unspecified' not in (x,y) and x!=y for x,y in zip(a[:3],b[:3])):return 'N'
 # A named date variable does not identify the same date instance across sources!
 return '?' if 'unspecified' in a+b or 'fixed' in a+b else 'G'

def one(lab,out):
 if lab==out:return 'exact' if out else 'reject'
 if not out:return 'miss'
 return 'wrong' if lab else 'unsafe'

def count(d):return dict(sorted(collections.Counter(d).items()))

def read(p):return json.loads((S/p).read_text())

def pairs(ds,labels,ans):
 stats={};by={d['id']:d for d in ds}
 for i,j in itertools.combinations(labels,2):
  d,e=by[i],by[j]
  if d['cc']!=e['cc']:continue
  gold=compatible(labels[i],labels[j]);pred=compatible(ans[i],ans[j])
  stats[i+':'+j]={'class':gold,'naive':True,'topic':d['elect'] and e['elect'],'units':number(d['age'].lower())==number(e['age'].lower()),'both':bool(ans[i] and ans[j]),'slot':pred in ('G','?'),'complete':pred=='G','cross':d['act']!=e['act']}
 for scope in ['all','across']:
  group=[s for s in stats.values() if scope=='all' or s['cross']];print(scope,len(group))
  for metric in ('naive','topic','units','both','slot','complete'):
   print(metric,count(s['class'] for s in group if s[metric]),end=' ')
  print()
 return stats

def normalize(x):
 if not x:return []
 assert type(x)==list and len(x)==4 and x[0] in ('R','C','V') and type(x[1])==str and type(x[2])==str and type(x[3])==int,x
 return x

def main():
 start=time.process_time();ds=read('test.json');pred=read('test.a');assert project(ds)==pred;lab=[];audit={}
 ans={i:x for i,(x,_) in pred.items()}
 for idx in [30,31]:
  m=read(str(idx)+'.json');assert set(pred)==set(m)
  l={i:normalize(m[i][0]) for i in ans};lab.append(l);s={i:one(l[i],ans[i]) for i in ans};print(idx,count(s.values()))
  audit[idx]=s
 common={i:v for i,v in lab[0].items() if v==lab[1][i]};div=[i for i in ans if i not in common];print('div',len(div),div)
 grade={i:one(x,ans[i]) for i,x in common.items()};print('both',count(grade.values()))
 print('approved text fields',[i for i in grade if grade[i]=='exact'])
 for k in 'RCV':print(k,count(grade[i] for i,x in common.items() if x and x[0]==k))
 pool=pairs(ds,common,ans);audit.update(grade=grade,common=common,pool=pool,div=div)
 with open(S/'grade.json','x') as f:json.dump(audit,f)
 print('cpu',round(time.process_time()-start,6))
if __name__=='__main__':main()
