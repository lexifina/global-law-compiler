"""Post-hoc audit of located IE docs, not admission."""
import gzip,json,re,sys,collections
from pathlib import Path as P
from reforder1 import H,scan,pair,diff,evidence
assert __debug__ and sys.argv[1:] in (['stage'],['check'])
root=P('/data/lint/corpora/ireland-law/international').resolve();cnt=collections.Counter()
def doc(d,lang,pos,area,value):
 assert d['cc']=='ie' and d['lang']==lang and d['part']=='national'
 path=(P('/data/lint')/d['file']).resolve();assert root in path.parents
 raw=path.read_bytes();assert [d['start'],d['end'],d['sha']]==[0,len(raw),H(raw)]
 a=scan(raw,lang);i,=[k for k,t in enumerate(a['nums']) if t['char']==pos]
 assert (i==0)==(area=='heading') and a['nums'][i]['value']==value
 marker,head=('art','Article') if lang=='en' else ('airteagal','Airteagal')
 assert d['prov_id']==d['act_id']+'#'+marker+':'+str(a['nums'][0]['value'])
 assert raw.splitlines()[0]==f"# {head} {a['nums'][0]['value']}".encode()
 # Real byte controls, same position, same digit width. Never touch files on disk.
 t=a['nums'][i];k=t['end']-1
 plant=raw[:k]+bytes([48+(raw[k]-47)%10])+raw[k+1:]
 stable=b'\n'+raw
 for code,blob in [('plant',plant),('stable',stable)]:
  s=scan(blob,lang);n=s['nums'][i];assert n['start']==t['start']+(code=='stable')
  assert (n['value']==value)==(code=='stable') and s['sha']!=a['sha']
  a[code]=dict(sha=s['sha'],selected=n)
 a.update(file=d['file'],selected=i);cnt['byte_offsets_differ']+=pos!=t['start'];cnt['files']+=1
 cnt['equal_relocations']+=sum(k!=i and u['value']==value for k,u in enumerate(a['nums']))
 return a

def audit(r):
 i=r['id'];hit=r['attack']['global_hit'];cnt['rows']+=1
 if r['doc']['part']=='packet':
  assert 'L018' in r['quality']['original'];cnt['packet']+=1;cnt['packet_hits']+=hit
  return dict(id=i,blocked='packet, no certified locator')
 assert r['unit']=='printed integer' and r['doc']['act_id']==r['second']['act_id']
 m=re.fullmatch(r'Candidate integer transcription for (heading|body) at character (\d+) against character (\d+), if homologous\. Accept exactly (\d+) and (\d+) respectively\. Not legal eligibility\.',r['scope']);assert m
 cnt[m[1]]+=1;v,w=map(int,m.group(4,5));assert r['rules']==dict(mode='either',a=[[v,v]],b=[[w,w]]) and hit==(v!=w)
 a=doc(r['doc'],'en',int(m[2]),m[1],v);b=doc(r['second'],'ga',int(m[3]),m[1],w)
 x,y=[[n['value'] for n in z['nums']] for z in (a,b)]
 j,k=a['selected'],b['selected'];assert x[0]==y[0]
 e=evidence(x,y,j,k);state='excluded' if e['via']!=e['opt'] else ('optional' if e['without']==e['opt'] else 'required')
 cnt[state]+=1;cnt['rank_match']+=j==k;cnt['unequal_sequences']+=x!=y
 p=pair(a,b);cross=None
 if p:
  src,dst=[[key for key,cells in p.items() if cells[side][0]==idx] for side,idx in enumerate([j,k])]
  cross=[src,dst];cnt['paired']+=1
  if src and dst and src!=dst:cnt['crossed']+=1
 cnt['located_hits']+=hit
 return dict(id=i,english=a,irish=b,lcs=e,edge=state,role_cells=p,differences=diff(p),selected_roles=cross)
rows=json.load(gzip.open('sources.json.gz'))['rows'];out=[audit(r) for r in rows];print(dict(cnt))
for name,val in [('refs.json.gz',out),('refs_counts.json',cnt)]:
 raw=(json.dumps(val,sort_keys=True,separators=(',',':'))+'\n').encode()
 if name.endswith('.gz'):raw=gzip.compress(raw,mtime=0)
 if sys.argv[1]=='stage':
  with open(name,'xb') as f:f.write(raw)
 else:assert P(name).read_bytes()==raw
