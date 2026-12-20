import service
from run import *
from copy import deepcopy
raw=json.load(open('review8/bm.json'))

def twin():
 a=deepcopy(raw);t=a['pp'][16]['text'];i=t.index('(3A) Any other person')
 a['pp'][16]['text']=t[:i]+t[i:].replace(service.original,service.twin);return a

def test(act,orig):
 p,rows,b,_=solve(act);assert len(rows)==2 and b['result']=='sat'
 for a in p.atoms.values():
  s=a.source;assert p.text[s.clause].encode()[s.start:s.end]==s.words.encode()
 for i,z in enumerate(rows):
  q=z['question'];assert z['signal']==orig and not z['hit'] and z['verdict']=='UNKNOWN'
  fs=[p.bg[j][1]for j in z['background_indices']]
  assert z['positive']['result']==cvc_check(p,fs+[q.f])==('sat' if orig else 'unsat')
  assert z['negative']['result']==cvc_check(p,fs+[NOT(q.f)])=='sat'
  for j in (0,1):
   assert z['live'+str(j)]['result']==z['contrast'+str(j)]['result']==cvc_check(p,fs+[q.controls[j][1]])=='sat'
  vs=p.vars(q.f);e={x:True for x in vs}
  def load(name,n):e[next(x for x in vs if x.measure==name)]=n
  ns=[0,0,0]
  for hy in range(60,78):
   for tick in range(252,281):
    load('hired',tick);load('born',2*hy);load('birth year index',hy)
    for j in range(3):load('age date from §22(2)('+ 'abc'[j]+')',2*(hy+68+j))
    age=tick/2-hy
    for retire in (68,69,70):
     load('ordinary retirement',2*(hy+retire))
     ok=(hy>=66 and retire==70 and 2027<=1900+tick/2<2035 and (tick>=266)==bool(i) and 60+i<=age<64)
     meets=age<=68+i-(8 if orig else 6);long=age<=62
     for n,(f,test)in enumerate(zip([q.f]+[t for _,t in q.contrast], [long and not meets,long and meets,not long and not meets])):
      assert evaluate(p,f,e)==(ok and test),(i,orig,hy,tick,retire,n,meets,long)
      ns[n]+=int(ok and test)
  print(i,orig,ns)
if __name__=='__main__':
 test(raw,True);test(twin(),False)
 for i in range(76):
  a=deepcopy(raw);a['pp'][i]['text']+='.';assert not hasattr(extract(a),'service')
 for k in ['title','official_url','date_enacted','act_id','cc']:
  assert not hasattr(extract({**raw,k:'altered'}),'service')
 print('4 primaries + negatives + both controls each cvc5; 81 vetoes')
