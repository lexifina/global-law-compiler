import sys,collections as c,json,hashlib
from paired import aligned,scoped
sys.path.append('../goal-climb-h1');import challenge as H

def test(n):
 # Check both translations & implementing rules with dates, articles, headers, notes, dates and same-value unit conversions.
 for i in range(40):
  for k in ('languages','implementation'):
   def run(x,y):return aligned(x,y,'en','fr',k)
   x=f'Article {i+3}. Within 14 days, at least {351+i} metres, under articles 28, 29 and 30 on 4 June 2021.'
   y=f'Section {i+n}. Dans les 2 semaines, au moins {351+i} mètres, selon les articles 28, 29 et 30 le 4.6.2021.'
   assert not run(x,y)
   if i%2:
    y=y.replace('28, 29 et','28 et'); r=run(x,y);assert r and r[:2]==(x.index(', 29')+2,x.index(', 29')+4) and r[2]==r[3] and r[4]==29
   else:
    y=y.replace(str(351+i),str(3510+i));r=run(x,y);assert r and x[r[0]:r[1]]==str(351+i) and y[r[2]:r[3]]==str(3510+i)
   assert not run('Article 1. 1.5 metres.','Article 2. 1,5 mètres.')
   assert not run('Article 4. 1,234 metres.','Article 5. 1234 mètres.')
   assert not run('Section 4. 1 234 visitors.','Section 8. 1234 visiteurs.')
   assert not run('Section 1. 2 months.', 'Section 1. 8 semaines.')
   assert not run('Section 1. 10 days. 15 days.', 'Section 8. 15 jours. 10 jours.')

def score(k):
 z=H.build(k);D=c.Counter();N=c.Counter();F=c.Counter();worst=[]
 for u in z:
  for mode in ('before','after'):
   m=H.detect('pipeline_num2',u) if mode=='before' else aligned(u['x'],u['y'],u['la'],u['lb'],k)
   if not m:continue
   if not u['err']:
    F[mode]+=1
    if mode=='after':worst.append((u['id'],u['form'],u['la'],u['lb'],m[4:6]))
   else:
    assert 0<=m[0]<m[1]<=len(u['x']) and 0<=m[2]<=m[3]<=len(u['y'])
    D[mode]+=1;loc=H.ov(m[:2],u['sx']) and (not u['sy'] or H.ov(m[2:4],u['sy']));N[mode]+=loc
    if mode=='after' and not loc:worst.append((u['id'],u['form'],u['la'],u['lb'],m[4:6]))
 print(k,D,N,F,worst[:4]);return dict(hits=D,both_spans_or_omitted=N,twins=F)
if __name__=='__main__':
 test(200);print('40/40 pairs and no control hits per type')
 r={k:score(k) for k in ('languages','implementation')};json.dump(r,open('pairtest.json','w'))
