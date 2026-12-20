"""Validate a returned archive against the frozen inventory. Compact receipt plus row-level candidates."""
from common import *
import gzip,tarfile,pyarrow as pa, pyarrow.parquet as pq,sys,subprocess
roll=Path('roll'); inputs=Path('plans/full'); reg=json.load(open('registry.json'))
plain=dict(zip(levels,['National acts','National regulations','City and local law','Constitutions','Treaties and international law','State and regional law','Mixed levels']))
label={k:v['name'] for k,v in reg.items()};label.update(other='Missing words by comparison',gap='Missing words in parallel clauses',xref='Missing local references',eu='References to inactive European law',bands='Gaps and overlaps in ranges')
release='bcd5473ff4fc149fcab82cd23dbc'
def ingest(f,force=False):
 name=f.stem;rc=roll/(name+'.json');hp=roll/(name+'.parquet');state=[f.stat().st_size,f.stat().st_mtime_ns]
 if not force and rc.exists() and hp.exists() and json.load(open(rc))['stamp']==state:return
 origin=inputs if int(name[1:])<800 else Path('plans/retry')
 catalog={(x['part'],x['unit']):x for x in json.load(open(origin/(name+'.json')))};read={};found=C.Counter();n=0;rows=[]
 schema=pa.schema([(x,pa.string()) for x in 'part unit cc version k fp act prov url lang level rule words anchor witness foreign end term'.split()]+[(x,pa.int32()) for x in ('a','b','score','count')]);w=pq.ParquetWriter(str(hp)+'.tmp',schema,compression='zstd')
 with tarfile.open(f,'r|gz',bufsize=256*1024) as tf:
  for a in tf:
   if not a.isfile():continue
   p,u,leaf=Path(a.name).parts;exp=catalog[p,u]
   if leaf=='done.json':
    d=json.load(tf.extractfile(a));assert d['version']==release and all(d[k]==v for k,v in exp.items()) and (p,u) not in read
    assert d['n']==sum(v for _,_,q,v in d['counts'] if q!='windowed');read[p,u]=d
   elif leaf=='hits.gz':
    with gzip.open(tf.extractfile(a),'rt') as stream:
     for l in stream:
      z=json.loads(l);k=z['k'];found[p,u,k]+=1;n+=1
      assert reg[k]['langs']=='*' or z['lang'] in reg[k]['langs'];z.update(part=p,unit=u,cc=exp['cc'],version=release,anchor=json.dumps(z['anchor'],ensure_ascii=False))
      for field in schema.names[:-4]:
       if z.get(field) is not None and not isinstance(z[field],str):z[field]=json.dumps(z[field],ensure_ascii=False)
      rows.append(z)
      if len(rows)>=12000:w.write_table(pa.Table.from_pylist(rows,schema=schema));rows.clear()
   else:assert leaf=='hash'
 if rows:w.write_table(pa.Table.from_pylist(rows,schema=schema))
 w.close();assert found==C.Counter({(*q,k):i for q,d in read.items() for k,i in d['hits'].items()})
 os.replace(str(hp)+'.tmp',hp);put(rc,dict(stamp=state,rows=list(read.values()),missing=[q for q in catalog if q not in read]));print(name,len(read),len(catalog),n,flush=True)

def cover(rows):
 # Keep an exact staged ledger using the shared API, with its output path re-rooted. Never modify waves.
 d=(roll/'coverage').resolve();w=(W/'coverage/cover.py').read_text();s="D = '/data/lint/work/waves/coverage/'";assert w.count(s)==1
 p=d/'cover.py';put(p,w.replace(s,f"D = '{d}/'"));put(d/'areas.json',(W/'coverage/areas.json').read_text());(d/'ledger.jsonl').unlink(missing_ok=True)
 rec=[]
 for (c,l,g,k),n in rows.items():rec.append(dict(wave=13,source='detect-rollout',method=label[k],cc=c,level=l,lang=g,stage='scan',provisions=n))
 subprocess.run([sys.executable,p,'add'],input=''.join(json.dumps(v)+'\n' for v in rec),text=True,stdout=subprocess.DEVNULL,check=True)

def tally():
 plan=json.load(open(inputs/'plan.json'));held=C.Counter();expected={};hist=C.defaultdict(C.Counter);covered=C.Counter();total=C.Counter();skips=C.Counter();flags=C.Counter();hi=C.Counter();cpu=0;ts=[];miss=[];cell=C.Counter();geo=C.Counter();per=C.Counter();vary=[];completed=set()
 revised=(roll/'b801.json').exists()
 if revised:
  manifest=json.load(open('plans/retry/manifest.json'));assert manifest['original']==plan['at']
  original=json.load(open('plans/retry/summary.json'))['rollout'];assert manifest['prior']==original['held']
  assert len(plan['units'])==len(manifest['units'])==original['planned']
  failed=set(map(tuple,json.load(open('plans/retry/exceptions.json'))['failed']));changes=0
  for x,y in zip(plan['units'],manifest['units']):
   if x==y:continue
   assert (x['part'],x['unit']) in failed and all(x[k]==y[k] for k in ('part','unit','path','region','cc'))
   changes+=x['levels']!=y['levels']
  assert changes==manifest['replaced']
  plan['units']=manifest['units']
 for x in plan['units']:
  expected[x['part'],x['unit']]=x
  for l,n in x['levels'].items():
   held[l]+=n;held[x['region']]+=n;held['all']+=n;geo[x['cc']]+=n
 def shares(row,keys):return {plain.get(z,z):row[z]/held[z] for z in keys if held[z]}
 updates={};recovered=set()
 for j in sorted(roll.glob('b*.json')):
  packet=json.load(open(j));retry=int(j.stem[1:])>=800
  if retry:
   assert all((roll/f.name).exists() for f in inputs.glob('b*.json'))
   failures=set(map(tuple,miss))
   for x in json.load(open(Path('plans/retry')/j.name)):
    q=x['part'],x['unit'];assert q in failures and q not in updates and all(x[k]==expected[q][k] for k in ('cc','levels','path','region'))
    if revised:assert x==expected[q]
    updates[q]=x
  else:miss.extend(packet['missing'])
  for d in packet['rows']:
   q=d['part'],d['unit'];assert q not in completed and d['sig']==(updates if retry else expected)[q]['sig'] and d['batch']==j.stem;completed.add(q)
   if retry:recovered.add(q)
   r=d['region'];c=d['cc'];cpu+=d['cpu'];ts.append(d['at']);flags.update(d['hits']);hi.update(d['high']);seen=C.Counter()
   for l,g,s,n in d['counts']:
    if s!='windowed':seen[l]+=n
    skips[s]+=n
    if s not in ['scanned','windowed']:continue
    if s=='scanned':
     per[c]+=n;total['all']+=n;total[l]+=n;total[r]+=n;cell[r,l]+=n
    for k,v in reg.items():
     if v['langs']!='*' and g not in v['langs']:continue
     if s=='windowed' and k!='par':continue
     m=n if s=='scanned' else -n
     for z in ('all',r,l):hist[k][z]+=m
     covered[c,l,g,k]+=m
   if seen!=C.Counter(d['levels']):vary.append([q,dict(seen),d['levels']])
 miss=[q for q in miss if tuple(q) not in recovered]
 regions=sorted(set(held)-set(levels)-{'all'});times=[min(ts),max(ts)] if ts else []
 def row(x):return dict(provisions=x['all'],share=x['all']/held['all'],by_level=shares(x,levels),by_region=shares(x,regions))
 runs={label[k]:dict(**row(hist[k]),flags=flags[k],priority=hi[k],version=reg[k]['version'],methods=reg[k]['method'],unsupported=total['all']-hist[k]['all']-(skips['windowed'] if k=='par' else 0)) for k in reg}
 den=held['all'];a=dict(**row(total),held=den,at=now(),times=times,snapshot=plan['at'],units=len(completed),planned=len(expected),missing_units=len(miss),unprocessed=den-sum(skips.values())+skips['windowed'],excluded=skips,flags=sum(flags.values()),priority=sum(hi.values()),cpu_seconds=round(cpu,2),discrepancies=len(vary),by_country={c:[per[c],n] for c,n in sorted(geo.items())},matrix=[[r,plain[l],n] for (r,l),n in cell.items()])
 if updates:
  assert not vary
  a.update(revised_units=len(recovered),revised_provisions=sum(sum(expected[q]['levels'].values()) for q in recovered),revision_note='Some indexes changed after the inventory. We scanned the newer text only where the original provision counts for each level still agree. The denominator is fixed.')
 if revised:
  assert a['held']==manifest['held'] and a['unprocessed']==sum(sum(expected[tuple(k)]['levels'].values()) for k in miss)
  a.update(original_inventory=dict(at=plan['at'],held=original['held'],provisions=original['provisions'],share=original['share'],missing_units=original['missing_units']),revision=manifest['at'],changed_units=changes,previous_count=manifest['old'],replacement_count=manifest['new'],revision_note='Revised inventory for the same set of units. Only indexes that could not be scanned on the first attempt were replaced. Both the numerator and denominator use the replacement counts. Unrelated additions since the first inventory are not included.')
 put(roll/'exceptions.json',dict(failed=miss,level_mismatch=vary,retried=sorted(recovered)));cover(covered);put(roll/'summary.json',dict(scan=runs,rollout=a));print({k:v for k,v in a.items() if k not in ('by_country','matrix','by_level','by_region')})
if __name__=='__main__':
 for f in sorted(Path('packets').glob('b*.tgz')):ingest(f)
 tally()
