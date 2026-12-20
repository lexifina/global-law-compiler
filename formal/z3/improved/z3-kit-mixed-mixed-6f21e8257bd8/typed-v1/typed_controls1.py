"""Construct controls from shape, never from the labels.
Only for the eight shapes asserted below. Inputs are integer arrays, not legal predicates.
"""
from copy import deepcopy

def pair(t,d,r):
 l,h=d; assert h>l
 if t=='countries':
  both=r['mode']=='both';assert both or r['mode']=='neither'
  a=dict(mode=r['mode'],a=[[l,l] for _ in r['a']],b=[[l+1,h] for _ in r['b']])
  path=['b',0,0] if both else ['a',0,0];v=l if both else l+1
  if not both:
   a['a'][0]=[l,l+1]
   for j in range(1,len(a['a'])):a['a'][j]=[h,h]
  x=l
 elif t=='bands':
  n=len(r['rows']);assert 2<=n<=h-l
  a={'rows':[[i,i] for i in range(l,l+n-1)]+[[l+n-1,h]]}
  path=['rows',0,1];v=l+1;x=l+1
 elif t=='impossible':
  assert len(r['rows'])==2
  a={'rows':[[l,l],[l+1,h]]};path=['rows',0,1];v=l+1;x=l+1
 elif t=='power':
  a={k:[dict(actor='X',when=[l,h]) for _ in r[k]] for k in ('grants','acts')}
  path=['acts',0,'actor'];v='Y';x=l
 elif t=='outcomes':
  a=dict(order=r['order'],rows=[dict(when=[l,h],answer='X',rank=[0]*len(r['order'])) for _ in r['rows']]);assert len(a['rows'])>=2
  path=['rows',0,'answer'];v='Y';x=l
 elif t=='clocks':
  assert l+2<=h
  a={k:dict(start=l,period='hour',amount=1,include_first=False,excluded_hours=0) for k in 'ab'}
  path=['b','amount'];v=2;x=l+2
 elif t=='chain':
  assert h==l+1 and len(r['entries'])==2
  names=list(sorted(r['nodes']));assert len(names)>=2
  a=dict(nodes={k:'live' for k in names},entries=[dict(to=names[i],when=[l+i,l+i]) for i in range(2)])
  path=['nodes',names[0]];v=names[0];x=l
 else:
  assert t=='circle' and h==l+1
  steps=r['steps'];assert len(steps[0]['no'])==1 and all(not u['yes'] and not u['no'] for u in steps[1:])
  a=dict(steps=[dict(otherwise='copy',yes=[[h+1,h+1] for _ in u['yes']],no=[[l,h] for _ in u['no']]) for u in steps]);path=['steps',0,'no',0,1];v=l;x=h
 b=deepcopy(a);p=b
 for k in path[:-1]:p=p[k]
 p[path[-1]]=v
 return a,b,path,x

def freed_entry(r,d,j,facts):
 # register/lift.py lines 42-54: integer reference to any terminal or node.
 names=['live','dead','unknown',*r['nodes']];edges={i:names.index(r['nodes'][n]) for i,n in enumerate(names[3:],3)}
 for i,v in edges.items():assert facts[f'edge{i}']==f'v_edge{i} == {v}'
 for i,e in enumerate(r['entries']):
  assert facts[f'to{i}']==f'v_to{i} == '+str(names.index(e['to']))
  for k,v in zip(['from','to'],e['when']):assert facts[f'entry{i}_{k}']==f'v_entry{i}_{k} == {v}'
 def walk(x,v):
  active=[i for i,e in enumerate(r['entries']) if e['when'][0]<=x<=e['when'][1]];assert len(active)==1
  i=active[0];u=v if i==j else names.index(r['entries'][i]['to'])
  for _ in edges:u=edges.get(u,u)
  return u==1 or u>=3
 l,h=d;assert h==l+1
 return [(x,n) for x in [l,h] for v,n in enumerate(names) if walk(x,v)]

def gate(m,q,i):
 # Fail closed on this group's retirement profile. Official q comes from lookup, not m.
 return (m['original_id']==q['id']==i and q['version']=='v3' and q['kind']=='z3' and
  q['family']=='kit:'+m['template'] and m['disposition']=='retired_plain' and m['new_id'] is None and
  'L014' in q['remaining'] and 'audit' in q['failed'] and m['official_unchanged']==q and
  m['points']==q['points'] and m['gates']=={k:q[k] for k in ['verified','failed']} and
  m['excellent_before'] is m['excellent_after'] is q['excellent'] is False and
  m['q_before']==m['q_after']==q['q']==0 and bool(m['why']) and bool(m['change']))

def test_gate(m,q,i,other):
 assert gate(m,q,i)
 changes=[('gates','failed',[]),('points','binding',1),('official_unchanged','evidence',''),(None,'excellent_after',True),(None,'q_after',80),(None,'new_id','X'),(None,'original_id',other),(None,'why','')]
 for path,k,v in changes:
  n=deepcopy(m);(n if path is None else n[path])[k]=v
  assert not gate(n,q,i),k
 return len(changes)
