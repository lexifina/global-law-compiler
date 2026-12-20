from medium import *
from run import *
from copy import deepcopy
raw=json.load(open('review7/pl.json'))

def twin():
 a=deepcopy(raw);a['pp'][0]['text']=a['pp'][0]['text'].replace(late,early);return a

def test(act,original):
 p,rows,b,proof=solve(act);assert len(rows)==4 and b['result']=='sat'
 for a in p.atoms.values():
  s=a.source;assert p.text[s.clause].encode()[s.start:s.end]==s.words.encode()
 for i,z in enumerate(rows):
  q=z['question'];assert z['signal']==original and not z['hit'] and z['verdict']=='UNKNOWN'
  fs=[p.bg[j][1]for j in z['background_indices']]
  assert z['positive']['result']==cvc_check(p,fs+[q.f])==('sat' if original else 'unsat')
  assert z['negative']['result']==cvc_check(p,fs+[NOT(q.f)])=='sat'
  for j in (0,1):
   assert z['live'+str(j)]['result']==z['contrast'+str(j)]['result']==cvc_check(p,fs+[q.controls[j][1]])=='sat'
  vs=p.vars(q.f);e={x:True for x in vs}
  def load(name,n):e[next(x for x in vs if x.measure==name)]=n
  for d in (17,18,19,20):
   load('building permit',datetime.date(2017,12,d).toordinal())
   for u in (18,19,20,21,22):
    load('put into service',datetime.date(2018,12,u).toordinal())
    for w in (0,1,2,3,4,5,6,24,25,50):
     load('each',w)
     for effective in (0,1,2,3,4,5,6,8,10,12,48,49,50):
      load('effective per source',effective)
      # Calendar table: outcomes differ ONLY for original on the 20th.
      assert evaluate(p,q.f,e)==bool(original and u==20 and (
        (d<=18 and 3<=w<=5 and effective==w*2) if i%2 else (d>=19 and 1<=w<=5 and effective==w)))
      for _,f in q.contrast:assert not (evaluate(p,f,e) and evaluate(p,q.f,e))
if __name__=='__main__':
 test(raw,True);test(twin(),False)
 for i in range(13):
  a=deepcopy(raw);a['pp'][i]['text']+='.';assert not hasattr(extract(a),'medium')
 for k in ['title','official_url','date_enacted','act_id','cc']:
  assert not hasattr(extract({**raw,k:'altered'}),'medium')
 print('8 primaries + negatives + both controls each cvc5; 20800 assignments vs table and 41600 contrasts; 18 vetoes')
