# Changed two attributions, not the formal decisions.
from pathlib import Path as P
exec(P('proofs/register/ledger52.py').read_text().split('for k in [')[0]);a={r['origin']:r for r in rows if r['status']=='official' and r['wave']==5 and r['scope']=='law'}
f=R/'ledger52.json'; z=json.loads(f.read_bytes());assert z['sha256']==digest
w=base['credit'][-1]['checks']; C=collections.Counter;new={};c=C()
for r in w:
 x=a[r['id']];assert r['alarm']==('Z3'in x['nominated']) and 'Z3' not in x['found']
 assert x['found']==r['other'] or x['found']==[k for k in r['other'] if k!='model'];c.update(x['found']);new[r['id']]=x['found']
assert len(new)==len(a)==10
z.update(w5=new,counts=c);print(c);f=R/'ledger52b.json';assert not f.exists();f.write_text(json.dumps(z,indent=1))
