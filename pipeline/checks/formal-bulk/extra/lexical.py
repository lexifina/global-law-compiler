"""Narrow V4 blinded review, show head delimiters and following cue + local token identities, not actual names."""
import raw as R,inspectq
from pathlib import Path
import re,json,gzip,hashlib,unicodedata,time
from collections import Counter,defaultdict
read=lambda k:json.loads(Path('qa/'+k+'.json').read_bytes());sel=read('selection');gate=read('languages');over=read('overlay');rec=read('current')['sha256'];assert rec==over['receipt']
K='fbalias';tab={};freq=Counter();rank=[];start=time.process_time()
gs=sorted((g for g in gate if g.startswith(K+'|') and gate[g]['machine_gate']=='machine'),key=lambda g:(-gate[g]['questions'],g))[:5];samples={g:sel[g] for g in gs};need={i for a in samples.values() for i in a};assert len(need)==300
for line in gzip.open('qa/current.gz'):
 if b'fbalias|' not in line:continue
 h=json.loads(line);g=h['g'];i=h['id']
 if not g.startswith(K+'|') or gate[g]['machine_gate']!='machine':continue
 hit=h['hit'] and not h['err'] and h['lean_ok'] and h['cross']=='agree' and (h['file_ok'] or i in over['extra'])
 if hit:freq[g]+=1;rank.append((-h['score'],i))
 if hit or i in need:tab[i]=h
top=[i for _,i in sorted(rank)[:100]];need.update(top);queue=defaultdict(lambda:defaultdict(list));meta={};show={i:None for i in need}
for i in need:
 h=tab[i];meta[i]=[h['g'],h['act_hash']]
 if h['err'] or not h['lean_ok'] or h['cross']!='agree' or not(h['file_ok'] or i in over['extra']):continue
 queue[h['b']][h['part'],h['unit']].append(h)
cue=re.compile(r'''["”»’“」』]\s{0,4}(means|shall mean|is defined as|désigne|signifie|s'entend|significa|se entiende|entende-se|designa|bedeutet|bezeichnet|oznacza|означает|si intende|betekent)\b''',re.I)
def view(t,h):
 words={};r=[]
 for x,y in h['extra']:
  word=' '.join(unicodedata.normalize('NFC',t[x:y]).casefold().split());m=cue.match(t,y)
  if not m or x<1 or t[x-1] not in '"“«‘„「『':return
  k=words.setdefault(word,len(words)+1);r.append(t[x-1]+str(k)+m[0].replace('\n',' '))
 return ' '.join(r) if len(r)<=18 else None
for b in sorted(queue):
 idx=R.index(b);ds={(x['part'],x['unit']):x for x in R.rows(b)}
 for (p,u),hs in queue[b].items():
  want={h['fp'] for h in hs};rs={r[0]:r for r in R.facts(b,p,u,want,idx)};out,_=R.rows_for(ds[p,u],rs)
  for h in hs:
   if h['fp'] not in out:continue
   assert inspectq.check(h,rs,out)[1]=='agree';show[h['id']]=view(out[h['fp']][0],h)
d=dict(receipt=rec,version=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),queue_size=len(rank),by_group=freq,top=top,samples=samples,rows=show,meta=meta)
p=Path('qa/fbalias-deck.json');assert not p.exists();p.write_text(json.dumps(d,ensure_ascii=False,sort_keys=True));print(len(rank),list(samples),sum(v is None for v in show.values()),time.process_time()-start)
