from panel import *
import time,unicodedata,difflib
sys.path.append('..');import votes
cnt=collections.Counter;dd=collections.defaultdict

def digit_runs(s):
 out=[];a=0
 while a<len(s):
  if not s[a].isdecimal():a+=1;continue
  b=a+1
  while b<len(s) and s[b].isdecimal():b+=1
  out.append([a,b,int(s[a:b])]);a=b
 return out

def execute():
 cpu=time.process_time();dir=Path('output/custom/panel');inputs=json.load(open('inputs.json'));assert all(hashlib.sha256(Path(p).read_bytes()).hexdigest()==h for p,h in inputs['sources'].items());pairs={identifier(p):p for p in links.pairs('language')}
 flags={x['prov']:x for x in map(json.loads,gzip.open(dir/'hits.gz'))};samples=dd(list);both=cnt();n=cnt();stats=dd(cnt);ops=[];scan=[];cards=[];seen=set();digits=0
 with gzip.open(dir/'facts.gz') as f:
  for fp,i,stage,uv in map(json.loads,f):
   assert i not in seen;seen.add(i);p=pairs[i];a,b=refs(p);assert allowed(p)=='ok';cc=a['cc'];la,lb=a['lang'],b['lang'];stats[cc][stage]+=1;both[la]+=1;both[lb]+=1
   if stage not in ('compare','no_digits'):continue
   texts=[links.source(d) for d in refs(p)]
   for seq,s in zip(uv,texts):
    assert [z[:3] for z in seq]==digit_runs(s);digits+=len(seq)
   if stage=='no_digits':continue
   x,y=[[z[2] for z in v] for v in uv];test=i in flags;assert test==(x!=y)
   o=operation(uv);ops.append(o);scan.append(test);n[la]+=1;n[lb]+=1
   if not test:
    for l,j in ((la,0),(lb,1)):samples[l].append((hashlib.sha256(i.encode()+l.encode()).hexdigest(),i,j,x))
    continue
   stats[cc]['flag']+=1;h=flags[i];assert h['anchor']==o and fp==h['fp']
   changes=[]
   for tag,u,v,r,s in difflib.SequenceMatcher(a=x,b=y,autojunk=False).get_opcodes():
    if tag=='equal':continue
    changes.append([tag,u,r,x[u:v],y[r:s]])
   cards.append(dict(i=i,cc=cc,l=la+'-'+lb,score=h['score'],rule=h['rule'],changes=changes,sizes=[len(x),len(y)]))
 assert len(seen)==len(pairs) and len(cards)==len(flags)
 p=Path.cwd();os.chdir('..');out,test=votes.vote(ops);os.chdir(p);assert out==scan
 t=json.load(open(dir/'done.json'));test.update(cc=stats,provisions=len(seen),evaluated=len(scan),digits=digits,langs=n,eligible=both,flags=len(cards),scan_cpu=t['cpu'],check_cpu=time.process_time()-cpu,version=t['version'],samples={k:min(len(v),60) for k,v in samples.items()});print(len(cards),test['inputs'],test['cpu'],digits,n)
 for k,v in [('audit',test),('samples',{k:sorted(v)[:60] for k,v in samples.items()}),('cards',sorted(cards,key=lambda x:(-x['score'],x['i'])))]:
  Path(k+'.json.new').write_text(json.dumps(v)+'\n');Path(k+'.json.new').replace(k+'.json')
if __name__=='__main__':execute()
