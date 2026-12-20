import plants35 as a,eval35 as e
import copy,json,sys
from pathlib import Path
if not __debug__:raise RuntimeError
def score(ops,key,out,reference):
 assert a.dumps([ops,key])==reference and out['script']==e.H('eval35.py') and out['ops']==e.H('ops35.json') and set(out['calls'])==set(ops)
 old,new=key;res={}
 for k in sorted({k for k,v in ops.values()}):
  prev=[(p,y,m) for op,p,y,m in old.values() if op==k];rows=[(r,i,p,y,m) for r,op,i,p,y,m in new if op==k]
  uniq={p for _,_,p,_,_ in rows};nr={r for r,*_ in rows};assert len(nr)==(56 if k=='calendar' else 57)
  for r in nr:
   block=[(i,p,y,m) for o,i,p,y,m in rows if o==r];assert {y for _,_,y,_ in block}=={False,True} and any(y!=m for _,_,y,m in block)
  for _,_,p,y,m in rows:assert out['calls'][p][1] is y and ops[p][0]==k
  res[k]=dict(old=len(prev),oldDistinct=len({p for p,y,m in prev}),oldTrue=sum(y for p,y,m in prev),oldDetect=len({p for p,y,m in prev if y!=m}),new=len(rows),distinct=len(uniq),shared=len(uniq.intersection(p for p,y,m in prev)),origins=len(nr),true=sum(out['calls'][p][1]for p in uniq),detect=len({p for _,_,p,y,m in rows if y!=m}))
 assert len(res)==9 and sum(o['old']for o in res.values())==75
 return res

def test():
 assert e.H('plan35.sha')=='4406a571a06c0bebea9467a9ad557e45a071bae33bb0060011bb92091bf2f3de' and e.H('eval35.py')=='4e60696b8ea587efd9f9104a4cc4086f40499e2147c078310fd067d3c7535d9c' and e.H('out35.json')=='deeff14aa5f82704a8fc4edfa5c964a638fbd3542360451c68b9baa742af9e88'
 for l in open('plan35.sha'):
  h,p=l.split();assert e.H(p)==h
 ref=a.dumps(a.build());args=[json.load(open(p)) for p in ['ops35.json','key35.json','out35.json']];d=score(*args,ref)
 i=next(iter(args[0]));j=next(iter(args[1][0]))
 for n in range(9):
  ops,(ids,rows),o=copy.deepcopy(args)
  if n==0:del ops[i]
  if n==1:rows[0][4]=not rows[0][4]
  if n==2:rows.pop()
  if n==3:rows[0][0]+=1
  if n==4:o['calls'][i][1]=not o['calls'][i][1]
  if n==5:ids[j][1]=''
  if n==6:ops[i][1].append(1)
  if n==7:o['calls'][i][1]=int(o['calls'][i][1])
  if n==8:o['script']='bad'
  try:score(ops,[ids,rows],o,ref)
  except AssertionError:continue
  raise ValueError(n)
 p=Path('score35.json');s=a.dumps(d)
 if sys.argv[1]=='emit':p.with_suffix('.new').write_text(s);p.with_suffix('.new').rename(p)
 else:assert p.read_text()==s
 print('9/9 edits rejected; old/unique/sign1/detect; new/unique/sign1/detect; overlap')
 for k,v in d.items():print(k,*[v[n]for n in 'old oldDistinct oldTrue oldDetect new distinct true detect shared'.split()])
if __name__=='__main__':test()
