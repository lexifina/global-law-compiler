"""Synthetic two-revision CLI test. No live index, findings, registry or refresh."""
from common import *
import tempfile,gzip,subprocess,pyarrow as pa,pyarrow.parquet as pq
pa.set_cpu_count(1);pa.set_io_thread_count(1)
def test(root):
 def revision(i):
  r=root/str(i)/'law';r.mkdir(parents=True)
  acts=['abc','def','private','fiscal'];lv=['acts','local','local','acts']
  titles=['Sample locations','Sample roads','Private Act','Tax Act']
  def store(t,**kw):pq.write_table(pa.table(kw),r/(t+'.parquet'))
  store('levels',act_id=acts,level=lv)
  store('acts',act_id=acts,title=titles,language=['en']*4,corpus_path=['law']*4,official_url=['https://example.org/'+str(i)]*4)
  dup='The the record shall be retained.';changed=['The three (4) records shall be held.', 'The three (3) records shall be held.'][i]
  ids=['abc','abc','def','private','fiscal','def','abc'];txt=[dup,dup,changed,dup,dup,'','Any paper shall be held.']
  if i==1:txt[-1]='On Tuesday 14 June 2020, the fund shall expire.'
  store('provisions',act_id=ids,prov_id=['sec:1','sec:1','sec:2','p','t','s','n'],text=txt)
  x=dict(part='sample',cc='xx',unit='u',path='law',levels=dict(C.Counter(lv[acts.index(k)] for k in ids)))
  put(r.parent/'plan.json',dict(units=[x]));return x
 x=revision(0);y=revision(1)
 def run(i,out,prev=None):
  r=root/str(i);cmd=['./bin/detect','--release','next','--plan',str(r/'plan.json'),'--data',str(r),'--out',str(root/out),'--recheck']
  if prev:cmd+=['--previous',str(root/prev)]
  subprocess.run(cmd,check=True,capture_output=True,timeout=40)
  p=root/out/'sample/u';v=json.load(open(p/'done.json'));hits=gzip.open(p/'hits.gz','rb').read();h=(p/'hash').read_bytes()
  assert v['n']==7 and (p/'hash').stat().st_size==64
  counts=C.Counter();sizes=C.Counter()
  for lev,lang,k,n in v['counts']:counts[k]+=n;sizes[lev]+=n
  assert counts==dict(tax=1,personal=1,empty=1,scanned=4) and sizes==C.Counter(v['levels'])
  assert sum(v['hits'].values())==len(hits.splitlines()) and all(json.loads(row)['url'].endswith('/'+str(i)) for row in hits.splitlines())
  return v,hits,h
 b,h,_=run(0,'base');c,k,ck=run(1,'next','base');d,m,dk=run(1,'cold')
 assert ck==dk and m==k and k!=h and c['hits']==d['hits'] and b['reused']==d['reused']==0 and c['reused']==2
 # A different inventory of levels invalidates even the identical texts.
 j=dict(y,levels=dict(y['levels'],mixed=0));put(root/'1/plan.json',dict(units=[j]));e,a,bh=run(1,'scope','base')
 assert e['reused']==0 and a==k and bh==ck
 assert c['version']==d['version']==b['version']
 return dict(at=now(),release=c['version'],source_hash=hashlib.sha256(Path('daily_test.py').read_bytes()).hexdigest(),before=b['hits'],after=c['hits'],clean_hits_sha256=hashlib.sha256(m).hexdigest(),counts=c['counts'],reused=c['reused'],changed_levels_no_reuse=e['reused'])
if __name__=='__main__':
 with tempfile.TemporaryDirectory(dir='.') as tmp:v=test(Path(tmp));put('logs/daily_test.json',v);print(v)
