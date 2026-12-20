# from formal-bulk, not used for parsing. recover approved paths at row level, then re-anchor independently
import sys
sys.path.insert(0,'.');import raw
from raw import *
base=Path('../proofs/register');groups=defaultdict(list);seen={};rv={int(l.split('\t')[0])for l in open(base/'review.tsv')}
for h in map(json.loads,open(base/'sample.jsonl')):
 if h['sample']in rv:groups[h['b'],h['part'],h['unit']].append(h)
def watch(p,*args):
 res=readfile(p,*args);seen[res[0]]=p;return res
raw.readfile=watch
c=Counter()
with open(base/'anchors.jsonl','w')as f:
 for (b,p,u),hs in groups.items():
  ds={(x['part'],x['unit']):x for x in rows(b)};rs={r[0]:r for r in facts(b,p,u,{h['fp'] for h in hs})};out,_=rows_for(ds[p,u],rs)
  for h in hs:
   t,_,s,(sha,a,z)=out[h['fp']];file=seen[sha];data=file.read_bytes();digest=lambda v:hashlib.sha256(v).hexdigest();assert digest(data)==sha==h['sources'][h['fp']][1][0] and digest(t.encode())==h['text_sha']
   txt=h['text'][h['start']:h['stop']];near=b'\n'.join(data.split(b'\n')[a-1:z]) if a and z else data
   prefix=len(b'\n'.join(data.split(b'\n')[:a-1]))+1 if a and z and a>1 else 0
   def variants(st):return [st.encode(),st.replace('\n','\r\n').encode()]
   hits=set()
   for env in variants(h['text']):
    if near.count(env)!=1:continue
    start=prefix+near.index(env);before=h['text'][:h['start']];before=before.replace('\n','\r\n')if b'\r\n'in env else before
    l=start+len(before.encode());q=l+len((txt.replace('\n','\r\n')if b'\r\n'in env else txt).encode());assert data[l:q].decode().replace('\r\n','\n')==txt;hits.add((l,q))
   c[s,len(hits)]+=1
   if len(hits)==1:
    l,q=hits.pop();print(json.dumps(dict(id=h['sample'],path=str(file),sha=sha,start=l,end=q,span=digest(data[l:q]),prov=h['prov'],act=h['act'],cc=h['cc'],trace_method=s),ensure_ascii=False),file=f,flush=True)
print(c)
