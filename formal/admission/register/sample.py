# run from formal-bulk, ../../venv/bin/python -B ../proofs/register/sample.py
import sys,random
sys.path.insert(0,'.')
from raw import *
base=Path('../proofs/register');rand=random.Random(161226); eligible=defaultdict(list)
for line in gzip.open('qa/current.gz'):
 h=json.loads(line);k=h['g'].split('|')[0]
 if h['lean_ok'] and h['file_ok'] and not h['err'] and h['cross']!='conflict' and k in ('fbcal','fbweek','fbtime','fbguard','fbexcept','fbfig','fbbr','fbband','fbsum','fbduty') and not more_fps(h):eligible[k,h['hit']].append(h)
print({k:len(v) for k,v in eligible.items()},flush=True)
chosen=[];used=set();cnt=Counter()
for v in eligible.values():rand.shuffle(v)
for t in range(2):
 pool={k:v for (k,i),v in eligible.items() if i==t}
 for j in range(75):
  k=min((k for k in pool if pool[k]),key=lambda k:cnt[t,k]);v=pool[k]
  h=min(v,key=lambda h: (h['act_hash'] in used,str(h['trace']) in used,cnt[t,h['cc']]))
  v.remove(h);cnt[t,k]+=1;cnt[t,h['cc']]+=1;used.update([h['act_hash'],str(h['trace'])]);chosen.append(h)
rand.shuffle(chosen);groups=defaultdict(list)
for i,h in enumerate(chosen):groups[h['b'],h['part'],h['unit']].append(h);h['sample']=i
with (base/'sample.jsonl').open('w') as f:
 for (b,p,u),hs in groups.items():
  ds={(x['part'],x['unit']):x for x in rows(b)};rs={r[0]:r for r in facts(b,p,u,{h['fp'] for h in hs})};out,c=rows_for(ds[p,u],rs)
  for h in hs:
   fp=h['fp'];r=rs[fp]
   if fp in out and out[fp][2] in MATCH:
    t=out[fp][0];i=h['a'];j=h['end'];i=i if 0<=i<len(t) else 0;j=min(max(i,j),i+500)
    print(json.dumps(dict(h,act=r[3],prov=r[4],text=t[max(i-220,0):j+220],start=i-max(i-220,0),stop=j-max(i-220,0),text_sha=hashlib.sha256(t.encode()).hexdigest()),ensure_ascii=False),file=f,flush=True)
