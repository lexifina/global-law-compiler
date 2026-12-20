"""Secondary reading of redacted source traces from inspectq, not reclassification."""
from pathlib import Path
import json,gzip,hashlib,re
from collections import Counter
import rules
r=lambda f:json.load(open('qa/'+f+'.json'))
sel=r('selection');gate=r('languages');receipt=r('current')['sha256'];over=r('overlay');assert receipt==over['receipt']
priority={k:[] for k in 'fbref fbband fbsum fbbr fbseq fbfig'.split()};samples={};lev=Counter();keep={}
for k in priority:
 groups=sorted((g for g in gate if g.startswith(k+'|') and gate[g]['machine_gate']=='machine'),key=lambda g:(-gate[g]['questions'],g))[:4]
 for g in groups:samples[g]=sel[g];assert len(sel[g])==60
need={i for q in samples.values() for i in q}
for a in gzip.open('qa/current.gz'):
 h=json.loads(a);g=h['g'];k,l=g.split('|');i=h['id']
 if k not in priority or gate[g]['machine_gate']!='machine':continue
 rank=h['hit'] and h['lean_ok'] and not h['err'] and (h['file_ok'] or i in over['extra']) and h['cross']!='conflict'
 if rank:priority[k].append((-h['score'],i));lev[g]+=1
 if rank or i in need:keep[i]=h
def display(h):
 if h['err'] or not h['lean_ok'] or not(h['file_ok'] or h['id'] in over['extra']) or h['cross']=='conflict':return
 k,l=h['g'].split('|');q=h['trace'];n=h['op'][1:];rule=h['rule']
 if not q:return
 if k=='fbref':
  if rule=='local paragraph':return 'local '+str(re.findall(r'\d+',q[0]))+' in '+str(q[1])
  if not all(type(x)==int for x in q):return
  return rule+' '+'>'.join(map(str,q))
 if k=='fbsum':return '+'.join(map(str,q[:-1]))+'='+str(q[-1])+' :'+rule
 if k=='fbband':return '|'.join(re.sub(r'[^0-9-–àa to|]','_',v) for v in q)+':'+str(n)
 if k=='fbseq' and re.fullmatch(r'[0-9() .:\-º°]+',q):return q+':'+','.join(map(str,n))
 if k=='fbbr' and set(q)<=set('()'):return q
 if k=='fbfig':
  m=re.fullmatch(r'\s*(\d+)\s*\(\s*([^()]+)\s*\)\s*',q)
  if m and m[2].lower() in rules.num[l]:return q+':'+str(n)
for k,A in priority.items():
 top=[i for _,i in sorted(A)[:100]];s={g:q for g,q in samples.items() if g.startswith(k+'|')};ids=set(top).union(*s.values());res=dict(receipt=receipt,version=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),queue_size=len(A),by_group={g:n for g,n in lev.items() if g.startswith(k+'|')},top=top,samples=s,rows={i:display(keep[i]) for i in ids},meta={i:[keep[i]['g'],keep[i]['act_hash']] for i in ids})
 p=Path('qa/'+k+'-deck.json');assert not p.exists();p.write_text(json.dumps(res,ensure_ascii=False,sort_keys=True));print(k,len(A),list(s),sum(v is None for v in res['rows'].values()))
