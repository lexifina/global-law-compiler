"""Rejoin date disagreement edges and verify provenance; no text except the grammar itself."""
from frame import *
import argparse,sys,datetime as dt
A=argparse.ArgumentParser();A.add_argument('cc',nargs='+');opt=A.parse_args()
reg=json.loads(Path('reg.json').read_text());R=reg['reg'];want=reg['hash'];manifest=ROOT/'manifest.json'
assert sha('reg.json')=='4eb1146b7070ae7f59edf21d01be473256f939d25c9c1b20185899e60a09e2dc'
rows={};dest=Path('pilot1');data=json.loads(manifest.read_text())['units']
for cc in opt.cc:
 q=json.loads((dest/(cc+'.json')).read_text());o=dest/(cc+'.gz');assert q['out']==sha(o) and q['manifest']==sha(manifest)
 assert all(sha(k)==v for k,v in q['version'].items()); assert cc==q['cc']
 bad=[v for v in map(json.loads,gzip.open(o,'rt')) if v.get('verdict')=='different']
 assert len(bad)==q['counts'].get('different',0);rows[cc]=bad
subset={v['celex'] for r in rows.values() for v in r};h=hashlib.sha256();controls={}
# Compare CELLAR date against the date of the cited instrument on the title line, separately from register date.
rx=re.compile(r'(?i)\bof\s+(\d{1,2})\s+([A-Za-z]{3,10})\s+((?:19|20)\d\d)\b');monthnum={k.lower():i for i,k in enumerate(__import__('calendar').month_name)}
for i,b in enumerate(sys.stdin.buffer):
 if i>=40852:continue
 h.update(b);x=json.loads(b);k=x['celex']
 if k not in subset:continue
 assert k in R and hashlib.sha256(b).hexdigest()==R[k][2]
 t=x['title'];assert not screen(t);m=rx.search(t[:265]);tdate=None;kind={'L':'directive','R':'regulation'}[k[5]]
 if m and m[2].lower() in monthnum:
  tdate=dt.date(int(m[3]),monthnum[m[2].lower()],int(m[1])).isoformat()
 a=str(int(k[6:]));y=k[1:5];yy=y[-2:];nums=[y+'/'+a,yy+'/'+a] if k[5]=='L' else [y+'/'+a] if int(y)>=2015 else [a+'/'+y,a+'/'+yy]
 title_num=bool(re.search(r'\b(?:'+'|'.join(nums)+r')\b',t[:m.start() if m else 125])) and kind in t.lower()[:100]
 controls[k]=dict(title_date=tdate,title_number=title_num,register_sha=R[k][2],target_sha=R[k][1])
assert h.hexdigest()==want and set(controls)==subset
for cc,edges in rows.items():
 out=dest/(cc+'.audit.json');found=[];tracks=co.defaultdict(list);fltr=set()
 for e in edges:tracks[(e['aid'],*e['src'])].append(e);fltr.add(e['aid'])
 if not edges:continue
 x,=[x for x in data if x['part']=='national' and x['cc']==cc and x['unit']==cc];p=unit(x);assert p
 pool,tab=allowed(x,p);acts={a:H(a) for a in tab if H(a) in fltr};count=Counter()
 for b in j.pq.ParquetFile(p/'provisions.parquet').iter_batches(columns=['act_id','prov_id','text'],batch_size=4096,use_threads=False):
  clear()
  for i,a in enumerate(b.column('act_id').to_pylist()):
   if a not in pool:continue
   count[pool[a][0]]+=1
   if a not in acts:continue
   pr=b.column('prov_id')[i].as_py();s=b.column('text')[i].as_py()
   if not s or not pr:continue
   for e in tracks.get((acts[a],H(pr),H(s)),[]):
    lv,l,t,u=tab[a];lo=e['start'];hi=e['end'];raw=s[lo:hi];k=e['celex'];m=eu.citation.match(raw)
    assert m and eu.attr.fullmatch(raw,m.end()) and eu.resolve(m)==k and len(raw)<300 and e['adopted']==R[k][0] and e['observed']!=e['adopted']
    assert lv==e['level'] and l==e['lang'] and submit(None,x,a,t,u,s[max(0,lo-120):hi+120])
    found.append(dict(**e,**controls[k],clip=raw,url_sha=H(u)))
 assert j.stamp(p)==x['sig'] and count==Counter(x['levels'])
 def ky(e):return(e['aid'],*e['src'],e['start'],e['end'])
 assert Counter(map(ky,found))==Counter(map(ky,edges))
 tmp=out.with_suffix('.new');tmp.write_text(json.dumps(found));tmp.replace(out)
 print(cc,len(found),'number',sum(e['title_number'] for e in found),'same date',sum(e['title_date']==e['adopted'] for e in found),'other',sum(e['title_date']==e['observed'] for e in found),sha(out),flush=True)
 for e in found[:7]:print(e['celex'],e['adopted'],e['title_date'],e['title_number'],e['relation'],' '.join(e['clip'].split()),flush=True)
