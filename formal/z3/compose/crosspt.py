"""Compare frozen extractor outputs against held record. NOT audit admission."""
from testpop import *
import subprocess,sys

def cross(u,d):
 res=subprocess.run([sys.executable,'-B','reader22.py','/dev/stdin'],input=json.dumps(u).encode(),capture_output=True,check=True)
 t=json.loads(res.stdout);p=t['params'];v=d['values'];b=d['spans']
 val=lambda name:p[name]['value']
 def spans(key,r):
  x=b[key];i,j=r['byte_span'];assert x['start']<=i<j<=x['end']
  assert H(u['pp'][x['pp']]['text'].encode()[i:j])==r['quote_sha256']
  if 'prov_id'in r:assert r['prov_id']==x['clause']and r['text_sha256']==x['text']
 assert [r['region']for r in val('regions_33_1')]==d['names']
 assert [r['districts']for r in val('districts_33_2').values()]==d['districts']+[[],[]]
 for r in [*val('regions_33_1'),*val('districts_33_2').values()]:spans('territory',r)
 for k,r in p.items():
  if r is None:continue
  if r['art']==34:spans('islands',r)
  if k=='ar_seats_39':spans('assembly',r)
  if k.startswith('gender_'):spans('balance',r)
  if r['art']==72 and r['n']in (4,5,11):spans({4:'allocation',5:'origins',11:'extras'}[r['n']],r)
 assert val('ar_seats_39')['seats']==v['seats']==v['allot']==val('ar_seats_72_4')
 assert val('gender_min_69_4')==dict(pct=v['min'],cmp='>=',per='list')
 assert val('gender_exc_pool_69_4')==dict(pct=v['trigger'],cmp='<',effect='exception')
 assert val('gender_exc_inapplicable_69_4')['join']=='OR'
 assert val('ar_method_72_4')=='Hondt' and val('ar_min_islands_72_5')==dict(min_each=1,regions=d['names'][::-1][:2],cmp='>=')
 assert val('ar_min_delegation_72_5')['min_each']==1 and val('ar_min_delegation_72_5')['cmp']=='>='
 assert val('ar_island_equal_72_5')['cmp']=='=='
 if 'suplentes_ar_72_11'in t['missing']:return False
 assert val('suplentes_ar_72_11')==dict(num=1,den=v['frac'],cmp='<=')
 return True

if __name__=='__main__':
 r=json.load(open(PATH));d=read(r);stats=Counter()
 for k,u,mode,_ in variants(r,d):
  if mode!='base':continue
  ok=cross(u,read(u));stats[ok]+=1
  if not ok:print(k,'incomplete')
 print(stats)
