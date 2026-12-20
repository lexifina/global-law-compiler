"""Quarantine only. Hard deny pending an independent v1 receipt.
No passing path, even for fixture cases with all local checks successful.
"""
from ir import digest,dump,leaves

def pending(p,q,idx):
 bg=[p.bg[j] for j in idx]
 tests=q.test+q.controls+q.contrast+[(n,e)for n,e,_ in bg]
 ids=set(q.issues+[i for _,_,o in bg for i in o]);ids.update(t for _,e in tests for t in leaves(e))
 key=dict(meta=p.meta,source=digest(dump([p.text,p.scopes],sort_keys=True)),query=q,bg=bg,rules={r:p.rules[r]for r in q.rules},atoms={i:p.atoms[i]for i in sorted(ids)})
 k=q.kind.split(':')[0]
 profile={'special':'time','service':'time','medium':'search','voyage':'consistency','turnout':'population','split':'population','turnout-extra':'population','roster':'population','meeting-extra':'population','support':'population'}.get(k,'unassigned')
 return dict(version='v1',id='compose:projection:'+digest(dump(key,sort_keys=True)),q=0,excellent=False,failed=['audit','missing independent checks'],proposed=profile,area='diagnostic only',admitted=False)
