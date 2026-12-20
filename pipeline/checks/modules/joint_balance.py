"""Validate the disjoint allocation, receipts and archived versions against frozen manifest.
Run from detect/. With --reviewable adds secondary compacted candidate counts.
"""
from pathlib import Path
from collections import Counter as C
import sys,json,hashlib
D=Path('modules/joint');M=Path('plans/retry/manifest.json');P=D/'pilotSrc/pilot.files';units=lambda x:(x['part'],x['unit']);sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();read=lambda p:json.loads(p.read_text())
plan={units(x):x for x in read(M)['units']};sel=set(x.rsplit('/',1)[0] for x in P.read_text().splitlines());pilot={q for q,x in plan.items() if x['path'] in sel};assert len(pilot)==4103
sums={};allseen=set();tally=C();flags=C();sh=C();allrows=0;exclude=C();diff={};dx=C();drift=C();summary={};np=0;nl=C();nc=C();ents=C()
for tag,aim in [('pilot',pilot),('broad',set(plan)-pilot)]:
 b=D/(tag+'out');c=read(b/'contract.json');a=read(D/(tag+'.stats.json'));assert a['planned']==c['n']==len(aim);bad={units(r):r for r in read(D/(tag+'.errors.json'))};seen=set();rows=C();lang=C();lv=C();cc=C();hits=C();raw=C();eligible=C();g=C();e=C();qh=C();sig=0
 for f,h in c['hashes'].items():
  q={'manifest.json':M,'pilot.files':P,'tax.re':Path('tax.re')}.get(f,D/(tag+'Src')/f);assert sha(q)==h,(tag,q)
 for file in b.glob('s*.json'):
  for x in read(file):
   u=units(x);assert u not in allseen and u not in seen and u in aim
   seen.add(u);p=plan[u];cnt=sum(p['levels'].values());np+=cnt
   assert not x.get('err') and not x['fault'] and x['old']==p['sig'];act=sum(n for _,_,_,n in x['counts']);raw.update(x['hits']);country=x['cc']
   if u in bad:
    assert x==bad[u] and x['old']!=x['sig'];sig+=1;diff['/'.join(u)]=dict(cc=country,planned=cnt,staged=act,levels_changed=bool(x['diff']),hits=x['hits']);dx['planned']+=cnt;dx['staged']+=act;dx['levels_changed']+=bool(x['diff']);drift.update(x['hits']);qh.update(x['hits']);continue
   assert x['old']==x['sig'] and not x['diff'] and act==cnt
   hits.update(x['hits']);g.update(x['candidates']);e.update(x['fault'])
   for level,l,stop,n in x['counts']:
    rows[stop or 'ok']+=n
    if not stop:lang[l]+=n;lv[level]+=n;cc[country]+=n
 assert seen==aim and len(bad)==sig==a['errors'] and len(seen)-len(bad)==a['units']
 assert rows==C(a['reasons']) and lang==C(a['languages']) and cc==C(a['countries']) and lv==C(a['levels']);assert raw==hits+qh
 allseen|=seen;tally.update(rows);flags.update(hits);nl.update(lv);nc.update(cc);ents.update(lang)
 for k,y in c['checks'].items():
  r=a['checks'][k];langs=C({l:v for l,v in lang.items() if y['langs']=='*' or l in y['langs']});assert langs==C(r['languages']) and sum(langs.values())==r['scanned']==r['eligible'] and not r['errors'] and r['flags']==hits[k] and r['gated']==g[k]
  z=summary.setdefault(k,dict(family=r['family'],part=[],scanned=0,gated=0,flags=0,held=0,levels=C(),countries=C(),languages=C()))
  for h in ['scanned','gated','flags']:z[h]+=r[h]
  z['levels'].update(r['levels']);z['countries'].update(r['cc']);z['languages'].update(langs);z['part'].append(tag)
 sums[tag]=dict(planned=len(seen),stable=a['units'],receipts=sha(D/(tag+'.stats.json')),policies=rows,hits=sum(hits.values()),drift=qh)
 if '--reviewable' in sys.argv:
  rv=read(D/(tag+'.sieve.json'));assert C(rv['hits'])==hits;exclude.update(rv['excluded'])
  for k,n in rv['excluded'].items():summary[k]['held']+=n
assert allseen==set(plan) and sum(tally.values())+dx['planned']==np==53409996
for x in summary.values():
 assert x['scanned']==sum(x['levels'].values())==sum(x['countries'].values())==sum(x['languages'].values());x.update(share=x['scanned']/np)
 if '--reviewable' in sys.argv:x.update(after_hold=x['flags']-x['held'])
 else:del x['held']
out=dict(denominator=np,units=len(allseen),hashes_ok=True,manifest=sha(M),pilot_selection=sha(P),planned=dx,drift=drift,changes=diff,groups=sums,reasons=tally,levels=nl,languages=len(ents),countries=len(nc),checks=summary,flags=sum(flags.values()),held=sum(exclude.values()) if '--reviewable' in sys.argv else None)
print(json.dumps({k:x for k,x in out.items() if k not in ('changes','checks','groups')}));(D/'balance.json').write_text(json.dumps(out,ensure_ascii=False))
