from align.branch import *
from hashlib import sha256
from itertools import product
import random,copy,time

def graph():
 rng=random.Random(751601);tot=0
 for n in range(1,7):
  for j in range((1<<(n*n)) if n<=3 else 500):
   m=j if n<=3 else rng.getrandbits(n*n)
   g={divmod(i,n) for i in range(n*n) if m>>i&1}
   assert brute(g,n)==forced(g,n);tot+=1
 print('graphs',tot)

def item(t,l):return dict(lang=l,text=t,sha=sha256(t.encode()).hexdigest(),ref='mock-'+l)
s='The President signs a bill within thirty days after receipt.'
f='Le président signe un projet de loi dans les trente jours suivant sa réception.'
d='Die Mitglieder des Nationalrats werden für vier Jahre gewählt.'
g='Les membres du Conseil national sont élus pour quatre ans.'
def test():
 def get(s,f,l='en'):return process(dict(id='test',docs=[item(s,l),item(f,'fr')]))
 count=m=0
 for i in (s,s.replace('thirty','1'),s.replace('thirty','90'),s.replace('thirty','twenty-two')):
  for j in (f,f.replace('trente','3'),f.replace('trente','cinquante')):
   p,=get(i,j);q=p['packet'];count+=1
   for by in range(2):
    for change in range(4):
     t=copy.deepcopy(q);v=t['pair']['transcript']['grid'][by][0];v[change+1]='9' if change==0 else v[change+1]+1
     try:r.draft('parallel',t)
     except Exception:m+=1
     else:raise AssertionError('accepted')
 assert not get(d,g,'de') # no duration cue or third specific feature
 assert len(get(d.replace('für','alle'),g.replace('pour','tous les'),'de'))==1
 for i in (s.replace('days','hours'),s+' Three months.',s+' Half a year.',s.replace('thirty','thirty and a half'),s.replace('thirty','thirty to forty'),s.replace('thirty','thirty-seven or thirty')):
  try:q=get(i,f)
  except ValueError:continue
  assert not q
 assert not get(s+' '+s,f+' '+f)
 accepted=[]
 for attack in ['not ', 'only if ordered to, ', 'never ']:
  # A counterexample to treating the output as a tested common entitlement
  try:a=get(s.replace('signs',attack+'signs'),f)
  except ValueError:continue
  if a:accepted.append(attack)
 assert not accepted;print('cards',count+1,'faults',m,'qualifications NOT detected',len(accepted))
if __name__=='__main__':
 t=time.process_time();graph();test();pilot(json.load(open('bilingual/sample.json')));print(round(time.process_time()-t,5))
