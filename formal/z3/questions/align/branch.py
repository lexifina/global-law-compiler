from live import route as r
from align.edges import *
from units import paired
from collections import Counter
import json

def task(t,edge):
 i,j,keywords,contexts=edge;docs=t['docs'];a=[];b=[];us=[]
 for side,(d,p,ctx) in enumerate(zip(docs,[i,j],contexts,strict=True)):
  text=d['text'];ra,rb=paired(text,d['lang']);u,v,x,y=ra[p];w,z,g,h=rb[p];us.extend([u,w])
  role=['first','second'][side]
  a.append([dict(role=role,at=[side,x,y],quote=text[x:y],read='interpret',reason='cardinal count in '+u+' units',**{'as':str(v)})]);b.append([[role,str(z),side,g,h]])
 require(len(set(us))==1)
 shared='; '.join(k+': '+' / '.join(d['text'][ctx[k][0][0]:ctx[k][0][1]] for d,ctx in zip(docs,contexts)) for k in keywords)
 note='Compare counts as printed only IF these passages address the same event. Check the role, unit, action, trigger, scope and count against the extracts. Nearby cues are not assertion of identity: '+shared
 left='This is a conditional alignment test. Equally controlling versions assumed only for this test; effect, authenticity, correspondence not established.'
 common=dict(scope=r.T['parallel']['requires'],task='parallel',units=us[0],open=[],record=r.digest(docs))
 def evidence(msg):return dict(refs=[0,1],because=msg)
 A=dict(by='phrase scanner / necessary edge',groups=a,basis=evidence(note),**common)
 B=dict(by='token decoder / exhaustive match',grid=b,basis=evidence(left),**common)
 return dict(type='parallel',pair=dict(id=t['id']+'-'+str(i)+'-'+str(j),type='parallel',source='kit language; conditional relation',title='narrow',docs=docs,annotation=A,transcript=B))

def process(t):
 edges=choose(t['docs']);ans=[]
 for e in edges:
  p=task(t,e);row,card=r.draft('parallel',p);ans.append(dict(packet=p,body=card['reading']['readback'],digest=r.digest(card),loc=e[:2],words=e[2]))
 return ans

def pilot(v):
 st=Counter();ids=[]
 for t in v:
  if not all(x['lang'] in L for x in t['docs']):st['other']+=1;continue
  try:out=process(t)
  except (KeyError,ValueError) as e:st[str(e)]+=1;continue
  st[len(out)]+=1
  if out:ids.append(t['id'])
 print(st,ids)
if __name__=='__main__':pilot(json.load(open('bilingual/sample.json')))
