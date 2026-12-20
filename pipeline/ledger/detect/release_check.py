"""Validate published fractions and experiment provenance in addition to receipt audit."""
from common import *
from score import interval
import conflict_trial

def verify(s):
 n=0
 for t in ['would_catch','would_reject']:
  assert s[t].keys()==s['intervals'][t].keys()
  for k,row in s[t].items():
   a=s['intervals'][t][k]['methods'];assert row.keys()-{'sample'}==a.keys(),(t,k)
   for m,x in a.items():
    h,w=row[m],row['sample'];assert 0<=h<=w and interval(h,w)==x['interval'],(k,m);n+=1
 for k,r in s['scan'].items():
  assert abs(r['share']-r['provisions']/s['rollout']['held'])<1e-8,k
  for l in ['by_level','by_region']:assert set(r[l])==set(s['rollout'][l]),(k,l)
 for m in s['mapping']:
  assert m['type'] in s['families'] and m['run'] and m['why'] and m['works'] and m['fails']
  if 'hits' in m:assert 0<=m['hits'][0]<=m['hits'][1]
 seen=s['test_inventory']['types']['Contradictions'].get('development_probe');conflict_trial.add(s)
 assert seen==s['test_inventory']['types']['Contradictions']['development_probe']
 return n
if __name__=='__main__':
 s=json.load(open('page/stats.json'));conflict_trial.add(s);print('intervals',verify(s))
 a=s['would_catch']['List numbering'];a['tree']+=1
 try:verify(s)
 except AssertionError as e:assert e.args[0]==('List numbering','tree');print('altered result refused')
 else:raise ValueError
