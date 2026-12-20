import json,gzip,collections as c,random,re
E={d['id']:d for d in map(json.loads,gzip.open('entities.jsonl.gz'))}
U=list(map(json.loads,gzip.open('uses.jsonl.gz')))
def diag(u):
 for k in ['screen','lang','chronology','event','trigger','unit']:print(k,c.Counter(r[k] for r in u).most_common(24))
if __name__=='__main__':
 print(list(next(iter(E.values()))));diag(U);print('later');diag([r for r in U if r['chronology']=='later' and r['screen']=='review'])
import pathlib as pl
def route(r,e,v=1):
 if r['screen']!='review' or r['chronology']!='later' or r['event'] not in {'abolished','dissolved','disestablished'}:return False
 if r['trigger'].lower() not in {'appeal','apply','approval','notice','consent','application','submit','referred','notified','complaint','refer','petition','report','referral'}:return False
 if v==2 and (e['successor'] or e['transfer_quote'] or e['proposed_successor'] or len(e['name'].split())<=2 or e['name'].lower().startswith(('court of appeal','house of','commissioner for','district council','parliament','board of','local health','ministry of','director of','medical board','county council','assembly','national assembly','city council'))):return False
 return True
R=[r for r in U if route(r,E[r['entity']])];random.Random(190).shuffle(R)
def show():
 print('all',len(R),c.Counter(r['unit'] for r in R));print('v2',sum(route(r,E[r['entity']],2) for r in R));print(c.Counter(r['name'] for r in R).most_common(40))
 for p in ['wave14','types-text','formal-bulk']:
  print(p,[(u,(pl.Path('../'+p+'/data')/(u if '/' in u else 'index/'+u)/'provisions.parquet').exists()) for u in set(r['unit'] for r in R)])
