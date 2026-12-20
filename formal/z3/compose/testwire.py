"""End-to-end regression, including direct external flag truth observations.
Neither story strings nor any asserted source link are certified by Driver.
"""
from run import *
import copy,subprocess,os
from hints import annotate
from plant import deck,pair,families
from pathlib import Path

def flagcases(f):
 # Held Fri (5) plus 50 -> Sat, shifted to Tue 53. Change just
 # the supplied values, not source, formula, compiler or result bit.
 # Inverses tested against the *same* printed program on input to Lean.
 for u,v,t,d,w,ok in [
  (True,True,0,53,5,True),(True,True,8,53,5,True),
  (False,True,0,53,5,False),(True,False,0,53,5,False),(False,False,0,53,5,False),
  (True,True,9,53,5,False),(True,True,8,50,5,False),
  (True,True,0,53,0,False),(True,True,-1,53,5,False),(True,True,0,53,7,False),
  (True,True,0,53,True,False),(1,True,0,53,5,False)]:
  z=copy.deepcopy(f);vs=z['questions'][2]['positive']['values']
  assert len(vs)==6
  for k in vs:
   m=json.loads(k)[1]
   vs[k]={'receipt weekday Mon=1':w,'actual election day':d,'presidency; notification received':u,
          '§306.5 applies to this election and bearer':v,'day initially due':50,'National Election Register — publish and make available':t}[m]
  yield f'flags{u}/{v}/{t}/{d}/{w}',ok,z

def bad(f):
 h=annotate(f)
 for msg,ok,z in flagcases(f):yield msg,ok,z,h
 for k in ('0:positive','0:positive:core'):
  for hh in ({},dict(h,**{k:[]}),dict(h,**{k:[[(0,1)]]*len(h[k])})):
   yield 'wrong hints '+k,False,f,hh
 for i in range(17):
  z=copy.deepcopy(f);r=z['questions'][0];a=r['positive'];vs=r['live3']['values']
  if i==0:a['core_ids'][0]='b99999'
  if i==1:a['core'][1]+='x'
  if i==2:vs.pop(next(iter(vs)))
  if i==3:vs['[]']=42
  if i==4:r['question']['controls'][3][1]=False
  if i==5:r['background_indices']=[]
  if i==6:r['negative']['result']='unsat'
  if i==7:z['background']['values']={}
  if i==8:z['background']['values'][next(iter(z['background']['values']))]=-2
  if i==9:r['cvc5']['positive']='sat'
  if i==10:z['program']['atoms'][r['question']['test'][-1][1]]['value']=-500
  if i==11:z['program']['atoms'][r['question']['test'][-1][1]]['op']='<'
  if i==12:r['question']['test'][0].append(False)
  if i==13:r['question']['controls'][0].append(False)
  if i==14:z['program']['atoms'][r['question']['test'][-1][1]]['kind']='UNKNOWN'
  if i==15:z['program']['background'][0].append(False)
  if i==16:next(a['value']['terms'][0] for a in z['program']['atoms'].values() if isinstance(a['value'],dict) and 'terms' in a['value']).append(False)
  yield 'edit'+str(i),False,z,h

def splits():
 # Exact BE test from the saved v3 evidence, incl both full and core.
 from reviewv3 import reconstructed
 for i,d,p,rr in reconstructed():
  if i!=2:continue
  assert p.meta['act_id'].endswith('2014200333')
  h=annotate(d);yield 'split OK',True,d,h
  for k in ('1:positive','1:positive:core'):
   assert h[k]['value']==3
   for j in range(9):
    hh=copy.deepcopy(h);u=hh[k]
    if j==0:u['value']=2
    if j==1:u['value']=4
    if j==2:u['slot']['measure']='against'
    if j==3:del u['hi']
    if j==4:u['lo']=[]
    if j==5:u['lo'],u['hi']=u['hi'],u['lo']
    if j==6:u['lo'][0][0]=(0,-1)
    if j==7:u['hi'][0].append((999,1))
    if j==8:u['slot']['frame']='other'
    yield 'split '+k+str(j),False,d,hh
  return
 raise AssertionError('no split input')

def trials():
 if '--split' in sys.argv:yield from splits()
 f=json.loads(dump(run(json.load(open('review6/fm.json')))))
 yield 'held',True,f,annotate(f)
 yield from bad(f)
 from testservice import raw,twin
 for a in (raw,twin()):
  m=json.loads(dump(run(a)));yield 'held-bm'+str(a==raw),True,m,annotate(m)
 from testmedium import raw,twin
 for a in (raw,twin()):
  m=json.loads(dump(run(a)));yield 'held-pl'+str(a==raw),True,m,annotate(m)
 for path in Path('review5').glob('*.json'):
  z=json.loads(dump(run(json.load(open(path)))))
  yield 'held-'+path.name,True,z,annotate(z)
  if path.name=='ie.json':
   for k in range(3):
    d=copy.deepcopy(z);w=d['questions'][0]
    if k==0:del w['contrast0']
    if k==1:w['question']['contrast'][0][1]=False
    if k==2:w['contrast0']['values']={}
    yield 'bad-contrast'+str(k),False,d,annotate(z)
 for fname,a,h,act in deck():
  for k in families:
   for fi in range(2):
    d=json.loads(dump(run(pair(a,h,act,k,fi))))
    yield 'pilot'+fname+k+str(fi),True,d,{}
 if '--wide' in sys.argv:
  from gather import held
  for i,a,_ in held():
   d=json.loads(dump(run(a)))
   yield f'wide{i}',True,d,annotate(d)

def test():
 st=time.time();n=0;ds=Counter();questions=0;fails=[]
 # Stream tests and answers, hold no bulk input copies.
 p=subprocess.Popen(['bash','verify.sh','--pairs'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True)
 for msg,ok,d,h in trials():
  p.stdin.write(dump(d)+'\n'+dump(h)+'\n');p.stdin.flush()
  while True:
   s=p.stdout.readline().strip();assert s,(msg,p.poll())
   if s.startswith(('CHECKED-FORMULAS ','UNVERIFIED ')):break
  n+=1
  if s.startswith('CHECKED-FORMULAS ')!=ok:fails.append((msg,s[:120]));print(fails[-1],flush=True)
  elif ok:
   questions+=len(d['questions']);ds.update(t.rsplit('=',1)[1] for t in s.split()[2:])
  else:ds['refused']+=1
 p.stdin.close();assert p.wait()==1
 print(n,'traces',questions,'accepted questions',ds,'mismatches',len(fails),round(time.time()-st,2));assert not fails
if __name__=='__main__':test()
