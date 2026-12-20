"""Attach actual source-backed alarms to independent named syntax; no new census, no surname/body tokens."""
from raw import *
import time
get=lambda p:json.load(open(p))
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
receipt=get('qa/current.json')['sha256'];gate=get('qa/languages.json');start=time.process_time()
c=get('bulk.json')['types'][0];assert c['type']=='fbcal' and c['named_subdomain']['version']==sha('named.py')
s=Path('named.py').read_text();exec(s[s.index('lexicon='):s.index('def unit(')])
read={r[0]:r for r in get('review/fbcal.json')};slots={};todo=defaultdict(lambda:defaultdict(dict));counts=Counter();verified={}
for line in gzip.open('qa/current.gz'):
 if b'fbcal|' not in line:continue
 h=json.loads(line);i=h['id'];g=h['g'];l=g.split('|')[-1]
 if not (g.startswith('fbcal|') and h['hit']):continue
 counts['all_hit']+=1
 if l not in lookup or h['rule'] not in ('date dmy','date mdy'):continue
 counts['possible']+=1
 if not h['file_ok'] or h['err'] or not h['lean_ok'] or h['cross']=='conflict':continue
 assert h['sources'][h['fp']][0] in MATCH
 todo[h['b']][h['part'],h['unit']][i]=h;counts['source_qa']+=1
assert counts['all_hit']==c['flags']
for b,units in sorted(todo.items()):
 I=index(b);ds={(x['part'],x['unit']):x for x in rows(b)}
 for (p,u),hs in units.items():
  wanted={h['fp'] for h in hs.values()};rs={r[0]:r for r in facts(b,p,u,wanted,I)};rds,_=rows_for(ds[p,u],rs)
  for i,h in hs.items():
   fp=h['fp'];l=h['g'].split('|')[-1]
   if fp not in rds:counts['no_current']+=1;continue
   t,_,method,n=rds[fp]
   if [method,n]!=h['sources'][fp]:counts['source_changed']+=1;continue
   a,z=h['a'],h['end'];assert clean(t[a:z])==h['trace'] and h['op'][0]==5
   coords=(a,z,*h['op'][1:]);counts['replicated']+=1
   if coords not in walk(t,l):continue
   assert impossible(*coords[2:]) and any(tuple(q[1:6])==coords for q in rs[fp][-1] if q[0]=='D' and q[-1]!='iso')
   if i in read:assert read[i][1:3]==[l,t[a:z]]
   counts['exact_named']+=1;verified[i]=[l,fp,n[0],list(coords),method,h['score'],i in read]
 print(b,counts,round(time.process_time()-start,1),flush=True)
rank=sorted((i for i in verified if i in read),key=lambda i:(-verified[i][5],i));assert rank==[i for i in read if i in verified]
result=dict(code=sha('caljoin.py'),source=sha('named.py'),frame=sha('review/fbcal.json'),qa=receipt,verified=verified,totals=counts,rank=rank,cpu=round(time.process_time()-start,2))
q=Path('review/named-join.json');tmp=q.with_suffix('.new');tmp.write_text(json.dumps(result));tmp.replace(q)
print('OK',sha(q),len(rank),result['cpu'])
