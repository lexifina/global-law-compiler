"""Mechanical GN diagnostics ONLY.
Receipt-selected, post-inspection. No independent readings and no admission.
"""
import collections,re,sys,json,hashlib,gzip
from pathlib import Path
import pyarrow as pa,pyarrow.parquet as pq
sys.path.insert(0,'../tools')
from address_panel1 import parse
from reforder1 import H
assert __debug__
pa.set_cpu_count(1);pa.set_io_thread_count(1)
base=Path('/data/lint/corpora/guinea-law').resolve(strict=True)
scope=re.compile(r'Literal joint endpoints at characters (\d+):(\d+); require x at least (\d+) and at most (\d+), one subject and origin\. Nonnegative; above (\d+) fails cap\. No other tests or alternatives\. If inverted, fractions cannot help\.')
# Compare byte matches of maximal digit runs with the complete selected character slice.
# Do not assume that receipt-relative character positions are file displacements.
expr=re.compile(r'([0-9]+)( (?:ans? )?à | heures et )([0-9]+) (ans|mois|Conseillers|heures)\b')
units={'ans':'years','mois':'months','Conseillers':'one common printed unit, whole ticks','heures':'hours'}
def file(q):
 d=q['doc'];p=(Path('/data/lint')/d['file']).resolve(strict=True)
 assert base in p.parents and d['cc']=='gn' and d['part']=='national'
 raw=p.read_bytes();s,e=d['start'],d['end'];assert 0<=s<e<=len(raw) and H(raw)==d['sha']
 def pin(a,b):
  assert s<=a<b<=e
  return dict(span=[a,b],sha=H(raw[a:b]))
 return raw,s,e,pin,dict(path=d['file'],full=d['sha'],body=pin(s,e),label=d['prov_id'])

def controls(raw,s,e,a,b):
 # Change the final digit and insert a multi-byte space before the body; relocate by byte delta.
 assert s<=a<b<=e
 tok=raw[a:b];edit=raw[:b-1]+bytes([48+(raw[b-1]-47)%10])+raw[b:];gap='\u2002'.encode()
 moved=raw[:s]+gap+raw[s:];c=a+len(gap);d=b+len(gap)
 for blob,i,j in [(raw,a,b),(edit,a,b),(moved,c,d)]:
  assert re.fullmatch(rb'[0-9]+',blob[i:j]) and not blob[i-1:i].isdigit() and not blob[j:j+1].isdigit()
 assert int(tok)!=int(edit[a:b]) and moved[c:d]==tok and moved[a:b]!=tok
 return dict(plant_sha=H(edit),changed=int(edit[a:b]),stable_sha=H(moved),relocated=[c,d])

def citation(q):
 raw,s,e,pin,rec=file(q);a,k,f,key=parse(q);refs=[]
 for m in re.compile(rb'(?i)\barticle ([0-9]+)\b').finditer(raw,s,e):
  if m[1].decode()!=key:continue
  i,j=m.span(1);refs.append(dict(**pin(i,j),cue=pin(*m.span()),**controls(raw,s,e,i,j)))
 assert len(refs) in [1,2]
 return dict(**rec,kind='reference only',candidates=refs,value=key,feature_unbound=f,prefix_unbound=k)

def literal(q):
 raw,s,e,pin,rec=file(q);body=raw[s:e].decode();m=scope.fullmatch(q['scope']);assert m
 x,y,u,v,h=map(int,m.groups());assert 0<x<y<len(body) and body[x-1].isspace()
 n=expr.match(body,x);assert n and n.end(3)==y and units[n[4]]==q['unit']
 def at(j):return s+len(body[:j].encode())
 a,b=at(x),at(y);t=at(n.end()); assert raw[a:b].decode()==body[x:y]
 nums=[]
 for i,d in enumerate(re.compile(rb'(?<![0-9])[0-9]+(?![0-9])').finditer(raw,a,b),1):
  l,r=d.span();assert (l,r)==tuple(map(at,n.span(2*i-1)))
  nums.append(dict(**pin(l,r),value=int(d[0]),**controls(raw,s,e,l,r)))
 assert [z['value'] for z in nums]==[u,v]
 assert q['domain']==[0,h] and q['rules']=={'rows':[[u,h],[0,v]]}
 assert (u>v)==(n[4]=='heures') and h==max(u,v)+1
 assert raw[s+x:s+y]!=raw[a:b]
 context=None
 if n[4]=='heures':
  prefix='Ils sont interdits entre ';assert body[:x].endswith(prefix)
  context=pin(at(x-len(prefix)),t)
 return dict(**rec,kind='lexical only',operands=nums,selected=pin(a,b),relative_chars=[x,y],
     wrong_as_bytes=[s+x,s+y],unit=pin(at(n.start(4)),t),suffix=n[4],expression=pin(a,t),
     connector=pin(at(n.start(2)),at(n.end(2))),context=context,synthetic_box=[0,h])

def main():
 ids=json.load(open('batch.json'))['ids'];source={x['id']:x for x in json.load(gzip.open('sources.json.gz'))['rows']}
 rows=pq.read_table('../../../register/audit.parquet',filters=[('id','in',ids)],columns=['id','evidence'],use_threads=False).to_pylist()
 qs={r['id']:json.loads(r['evidence'])['record']['question'] for r in rows};assert len(rows)==len(qs)==len(ids)
 stats=collections.Counter();docs=set();positions=set();addresses=set()
 for i in ids:
  q=qs[i];r=source[i];assert all(q['doc'][k]==v for k,v in r['doc'].items()) and all(r[k]==q[k] for k in ('domain','unit','rules','twin'))
  z=(citation if q['unit']=='table row' else literal)(q);docs.add(z['full']);stats[z['kind']]+=1
  if 'selected' in z:positions.add((z['full'],*z['selected']['span']))
  nums=z.get('operands',z.get('candidates'));stats['changed and relocated']+=len(nums)
  addresses.update((z['full'],*n['span']) for n in nums)
  print(json.dumps(dict(id=i,**z),sort_keys=True,separators=(',',':')))
 print(dict(stats),len(docs),'files',len(positions),'expressions',len(addresses),'token addresses',file=sys.stderr)
if __name__=='__main__':main()
