from population import *
from copy import deepcopy
import gzip

def edit(r,d,tag,a):
 sp=next(x for k,x in d['spans'].items() if k.endswith(':'+tag))
 u=deepcopy(r);p=u['pp'][sp['pp']];b=p['text'].encode();p['text']=(b[:sp['start']]+str(a).encode()+b[sp['end']:]).decode();return u

def variants(r,d):
 yield 'base',r,'base','unsat'
 for tag,m in controls.items():
  for k,v in m.items():yield f'{tag}={k}',edit(r,d,tag,k),'base',v
 for mode in ['joint','principalsEqual','principalBalance','noWaiver','manifest','noExtras','noIsles','principalsLocal','unlinked','quotaBoth']:
  yield mode,r,mode,'sat' if mode in ['manifest','noIsles','unlinked'] else 'unsat'

def run():
 r=json.load(open(PATH));d=read(r);n=Counter()
 with gzip.open('profiles.jsonl.gz','wt') as f:
  for i,u,mode,expected in variants(r,d):
   D=read(u);rows=make(D)
   a=ask(D,rows,mode,i in ['base','frac=nono','min=39','manifest','noIsles','unlinked']);s=a['steps']
   assert s['background']['result']==s['negative']['result']=='sat'
   result=s['positive']['result'];ok=a['decided'] and result==expected
   n['ok' if ok else 'review',expected,result]+=1
   if not ok:print(i,expected,result)
   f.write(json.dumps(dict(key=i,expected=expected,projection=a),ensure_ascii=False)+'\n')
 print(n)

if __name__=='__main__':run()
