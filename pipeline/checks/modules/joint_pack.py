"""Aggregate disjoint shards, export gzip family files, collect errors and level denominators."""
from pathlib import Path
import sys,collections,gzip,json,os,hashlib
C=collections.Counter
assert len(sys.argv)==2
dirs=list(map(Path,sys.argv[1:]));name=sys.argv[1];contract=None;group={};tot=C();alln=0;countries=C();coverage=C();cnt=C();bad=[];diff=[];seen=set();hits=C();fault=C();rows=C();candidates=C();sigs=0;missing=[];cc_lang=C();lv_lang=C()
for d in dirs:
 c=json.loads((d/'contract.json').read_text())
 if contract is None:
  contract=c
  for key in c['versions']:
   import importlib
   for k in importlib.import_module(key).CHECKS:
    if k in c['checks']:group[k]=key
  assert set(c['checks'])==set(group),set(c['checks'])-set(group)
 else:assert contract['checks']==c['checks']
for d in dirs:
 for j in range(contract['shards']):
  f=d/f's{j:04}.json'
  if not f.exists():missing.append(f.name);continue
  for r in json.loads(f.read_text()):
   if 'err' in r or r['fault'] or r['diff'] or r['sig']!=r['old']:
    bad.append(r)
    if r.get('diff'):diff.append([r['part'],r['unit']])
    sigs+=r.get('sig')!=r.get('old')
    continue
   uid=(r['part'],r['unit']);assert uid not in seen,uid;seen.add(uid)
   if r['diff']:diff.append(uid)
   sigs+=r['sig']!=r['old'];hits.update(r['hits']);fault.update(r['fault']);candidates.update(r['candidates'])
   for lv,l,reason,n in r['counts']:
    tot[reason or 'ok']+=n;alln+=n
    if reason:continue
    countries[r['cc']]+=n;coverage[lv]+=n;cnt[l]+=n;cc_lang[r['cc'],l]+=n;lv_lang[lv,l]+=n
print('units',len(seen),'changed',sigs,'level-diff',len(diff),'faults',len(bad),'missing shards',len(missing),'rows',alln,'counts',dict(tot),'languages',len(cnt),'countries',len(countries),'flags',sum(hits.values()),flush=True)
tags={'pilotout':'pilot','broadout':'broad'};tag=tags.get(name,name)
meta=dict(units=len(seen),planned=contract['n'],changed=sigs,diff=diff,errors=len(bad),missing=missing,total=alln,reasons=tot,countries=countries,levels=coverage,languages=cnt,checks={})
for k,desc in sorted(contract['checks'].items()):
 helps=lambda l:desc['langs']=='*' or l in desc['langs']
 lang={l:n for l,n in cnt.items() if helps(l)};dest=meta['checks'][k]=dict(family=group[k],flags=hits[k],errors=fault[k],eligible=sum(lang.values()),scanned=sum(lang.values())-fault[k],gated=candidates[k],languages=lang,cc=C(),levels=C())
 for by,idx in [('cc',cc_lang),('levels',lv_lang)]:
  for (u,l),n in idx.items():
   if helps(l):dest[by][u]+=n
 print(k,dest['family'],dest['scanned'],candidates[k],hits[k],fault[k])
Path(tag+'.stats.json').write_text(json.dumps(meta,ensure_ascii=False));Path(tag+'.errors.json').write_text(json.dumps(bad,ensure_ascii=False))
if os.environ.get('STATS'):sys.exit()
outs={g:gzip.open(g+'.'+tag+'.jsonl.gz.new','wb',compresslevel=2) for g in set(group.values())}
for d in dirs:
 for f in sorted(d.glob('s*.json')):
  expected={(r['part'],r['unit']):C(r['hits']) for r in json.loads(f.read_text()) if (r['part'],r['unit']) in seen}
  for b in gzip.open(f.with_suffix('.gz'),'rb'):
   a=json.loads(b)
   key=a['part'],a['unit']
   if key not in expected:continue
   expected[key][a['k']]-=1
   assert a['evidence'][a['position']:a['position']+len(a['words'])]==a['words']
   k=a['k'];outs[group[k]].write(b);rows[k]+=1
  assert not any(any(c.values()) for c in expected.values())
for g,f in outs.items():f.close()
assert rows==hits,(rows-hits,hits-rows)
for g in outs:
 p=g+'.'+tag+'.jsonl.gz';os.replace(p+'.new',p)
print('exported',dict(rows))
