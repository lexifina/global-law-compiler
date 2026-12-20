"""Replay via literal alternative feature sets and uncovered edges."""
from itertools import combinations
from collections import Counter
from functools import lru_cache
from math import prod
import json,sys,gzip
import address_panel1 as lib
assert __debug__

def mincost(edges):
 # Branch on either endpoint of an uncovered pair (not on a whole feature side).
 @lru_cache(None)
 def cover(G):
  if not G:return 0
  a,b=min(G);return 1+min(cover(frozenset(e for e in G if v not in e)) for v in (a,b))
 return cover(frozenset(edges))

def accepts(q):
 a,k,f,key=lib.parse(q);j=a.index(key)
 if q['rules']['rows']!=[[j,j],[0,k-1]]:raise ValueError('address/range mismatch')
 return j<k

def profile(q):
 # The complete original positional predicate, not a comparison of hit flags.
 a,b=q['rules']['rows'];l,h=q['domain']
 return {i for i in range(l,h+1) if a[0]<=i<=a[1] and b[0]<=i<=b[1]}

def verify():
 cnt=Counter();seen=set();Q=lib.intake();held={x['id']:x for x in json.load(gzip.open('sources.json.gz'))['rows']}
 for g in map(json.loads,open('addresses.jsonl')):
  U=set(g['universe']);V=g['rows'];assert U and V
  for r in V:
   n=r['id'];assert n not in seen;seen.add(n);q=Q[n];a=r['order'];s=r['stale_slot'];t=r['after_swap'];k=r['k']
   assert a[s]==r['original'] and a[t]==r['twin'] and set(a)==U
   assert q['law']=='Destination table '+repr(a)
   before=accepts(q);assert before==r['original_in']!=r['after_in']
   # Change held metadata STRINGS in memory, not rule literals alone. Compare by address.
   for good in [True,False]:
    p=list(range(len(a)))
    if good:p[:k]=reversed(p[:k]);p[k:]=reversed(p[k:])
    else:p[s],p[t]=t,s
    b=[a[i] for i in p];j=p.index(s);assert j==(r['clean_slot'] if good else t)
    mutant=dict(q,law='Destination table '+repr(b),rules={'rows':[[j,j],[0,k-1]]})
    got=accepts(mutant);assert got==(before if good else not before)
    cnt['text_reorders' if good else 'text_crossings']+=1
    if not good:
     # Numeric-only oracle cannot distinguish. It sees the identical arrays for every point.
     stale=dict(mutant,rules=q['rules']);assert b[s]!=a[s]
     assert profile(stale)==(set(range(s,s+1)) & set(range(k)))==profile(q)
     assert bool(profile(stale))!=bool(profile(mutant))
     assert stale['rules']==held[n]['rules'] and stale['twin']==held[n]['twin']
     try:accepts(stale)
     except ValueError as e:assert str(e)=='address/range mismatch';cnt['binding_rejections']+=1
     else:raise AssertionError(n)
     cnt['stale_misses']+=1
  for label in ('paired','extra_pin'):
   d=g[label];panel=set(d['panel']);assert panel<=U and len(panel)==len(d['panel'])
   assert set(d['features'])=={r['feature'] for r in V}
   edges=set();worlds=[];swaps=0
   for f,v in d['features'].items():
    M=set(v['members']);pins=set();K=0
    for r in V:
     if r['feature']!=f:continue
     assert M==set(r['order'][:r['k']]);pins.update([r['original'],r['twin']])
     if label=='extra_pin':pins.update(r['worked'])
    assert pins==set(v['pinned']);seen_one=0
    for part in combinations(U-pins,len(M-pins)):
     alt=set(part)|(M&pins);delta=M^alt;K+=1;assert not delta or panel&delta
     if len(delta)==2:
      edges.add(tuple(sorted(delta)));seen_one+=1
      # Build prefix permutations by NAME for each affected question. Literal singleton,
      # prefix, both signs, and worked point results survive exactly.
      for r in V:
       if r['feature']!=f:continue
       a=r['order'];b=[next(iter(delta-{x})) if x in delta else x for x in a]
       assert set(b[:r['k']])==alt
       assert b.index(r['original'])==r['stale_slot'] and b.index(r['twin'])==r['after_swap']
       if label=='extra_pin':assert b[0]==a[0]
       for x,h in held[r['id']]['worked']:assert h==(b[x]!=r['original'] or b[x] not in alt)
    assert seen_one==v['swap_count'];swaps+=seen_one;worlds.append(K);cnt[label+'_feature_sets']+=K
   assert prod(worlds)==d['worlds'] and swaps==d['swaps']
   assert len(panel)==mincost(edges);cnt[label+'_minima']+=1
   assert set(d['omit'])==panel
   for x,w in d['omit'].items():
    v=d['features'][w['feature']];a,b=w['remove'],w['add'];assert a in v['members'] and b in U-set(v['members'])
    assert {a,b}&panel=={x} and not set(v['pinned'])&{a,b};cnt[label+'_omissions']+=1
 assert seen==set(Q);print(dict(cnt))
if __name__=='__main__':verify()
