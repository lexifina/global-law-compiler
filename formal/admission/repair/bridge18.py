"""Rebuild closed Lean statements and replay their signatures from the second read."""
from receipts import *
from collections import Counter

def series(k,r):
 a=[x['n']for x in r['atoms']];role=r['role']
 # Inclusive positive populations. No value for ceiling means infinity.
 if role in ('through','below'):return 1,a[0]-(role=='below')
 if role in ('over','from','span'):return a[0]+(role=='over'),None
 need(role=='closed' or role=='between'and k=='br','interpretation');return a[0],a[1]
def inline(k,r,n):
 a=[x['n'] for x in r['atoms']];t=r['role']
 return {'through':n<=a[0],'below':n<a[0],'over':n>a[0],'from':n>=a[0],'span':n>=a[0],'between':a[0]<=n<=a[1],'closed':a[0]<=n<=a[1]}[t]
def table(lines):return '['+', '.join('⟨%d,%s⟩'%(a-1,'none'if b is None else 'some '+str(b))for a,b in lines)+']'
def bridge(d):
 out={x:[]for x in ['Bands','Seats','Six']};diag={};trace=[]
 def check(unit,name,q):
  out[unit].extend([f'example {q} := {name}',f'#print axioms {name}']);trace.append('formal-wave/wlform-lean/evidence/'+unit+'.lean:'+name)
 for k,s in d.items():
  rows=s['rows'];cc=k.upper();a=[series(k,r)for r in rows];samples={1};cnt=Counter()
  for pair in a:
   for t in pair:
    if t:samples.update(i for i in range(t-1,t+2)if i>0)
  checks=[]
  for n in sorted(samples):
   expected=sum(inline(k,r,n)for r in rows)
   got=sum(l-1<=n-1 and (h is None or n-1<h)for l,h in a);need(expected==got,'projection');cnt[got]+=1
   checks.append(f'(count {cc} {n-1} == {expected})')
  out['Six'].append('example : ('+' && '.join(checks)+') = true := by decide')
  diag[k]=dict(points=len(samples),multiplicity=dict(cnt));need((k=='br')==(0 in cnt and 2 in cnt),'signature')
  if k!='br':
   check('Six','pass'+cc,': ∀ x, count '+table(a)+' x = 1')
   n=0;changed=0
   # Move every noninitial floor by +/-1, compare multiplicity at first affected resident, permute.
   for j in range(1,len(a)):
    l,h=a[j]
    for delta in (-1,1):
     n+=1;alt=a[:];alt[j]=(l+delta,h);p=l-(delta==-1)
     hit=sum(i<=p and (u is None or p<=u)for i,u in alt)
     need(hit==(0 if delta==1 else 2),'mutation');changed+=1
   diag[k].update(faults=n,detected=changed)
   out['Six'].append('example : check '+table(a[::-1])+' = true := by decide')
  else:
   last=a[-1][0];hole=last-2;need(a[-2][1]==hole and rows[-1]['role']=='over','strict')
   lit=table(a);param=lit.replace('⟨'+str(a[1][0]-1)+',','⟨k-1,');need(param.count('k-1')==1,'param')
   check('Bands','brHole',f': ∀ k, count {param} {hole} = 0')
   check('Bands','brFails',f': ∀ k, check {param} ≠ true')
   alter=a[:];alter[1]=(a[1][0]+1,a[1][1]);alter[-1]=(last-1,None)
   check('Bands','brRepair',': ∀ x, count '+table(alter)+' x = 1')
   out['Bands'].append('example : check '+lit+' = false := by decide')
  if k=='es':
   floor,one,step,even=[v['n']for v in rows[-1]['atoms']];base=rows[-2]['atoms'][-1]['n']
   need(a[-2][1]+1==floor and one==even==1 and base%2==1,'rounding')
   lhs=f'adjust ({base} + (d + {step-1})/{step})'
   check('Seats','largeES',f': ∀ d, {lhs} = {base} + 2*((d + {2*step-1})/{2*step})')
   check('Seats','jumps',f": ∀ d, {lhs.replace('d +','(d+1) +')} = {lhs} + (if d % {2*step} = 0 then 2 else 0)")
   nums=sorted({i*step+j for i in range(10)for j in [-1,0,1]if i*step+j>=0});flags=[]
   for n in nums:
    seats=base+(n//step)+int(n%step!=0);roundup=seats+int(seats%2==0);flags.append(f'(large {n} == {roundup})')
   diag[k].update(odd_points=len(nums));out['Seats'].append('example : ('+' && '.join(flags)+') = true := by decide')
 return out,dict(stats=diag,ids=sorted(trace))

if __name__=='__main__':
 p=Path('read18.json');need(H(p.read_bytes())=='89fc18fe19d3d738c4cb27ccfbc22d37b34d72531cc6ca87e2c6f54acf26d7a3','reader')
 out,data=bridge(json.loads(p.read_text()));files={k+'18.inc':'\n'+'\n'.join(v)+'\n' for k,v in out.items()};files['report18.json']=json.dumps(data,sort_keys=True)+'\n'
 for name,v in files.items():
  if sys.argv[1:]==['emit']:
   with open(name,'x')as f:f.write(v)
  need(Path(name).read_text()==v,'changed')
 print(data['stats'])
