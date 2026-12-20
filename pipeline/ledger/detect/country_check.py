"""Rebuild and cross-check the per-country receipt table. Pipe in previous TSV for labels only."""
import csv,json,glob,sys
from collections import Counter,defaultdict
from align import connect
labels={r['key']:r['territory'] for r in csv.DictReader(sys.stdin,delimiter='\t')}
s=json.load(open('page/stats.json'));a=s['rollout'];reg=json.load(open('registry.json'));names={k:x['name'] for k,x in reg.items()}
names.update(other='Missing words by comparison',gap='Missing words in parallel clauses',xref='Missing local references',eu='References to inactive European law',bands='Gaps and overlaps in ranges')
assert set(names.values())==set(s['scan'])
ccs=defaultdict(Counter);flags=Counter();seen=set();eligible=Counter()
for f in sorted(glob.glob('roll/b*.json')):
 for x in json.load(open(f))['rows']:
  ident=x['part'],x['unit'];assert ident not in seen;seen.add(ident)
  cc=x['cc'];d=ccs[cc];d['units']+=1;d['raw flags']+=sum(x['hits'].values());per=Counter()
  for k,v in x['hits'].items():flags[cc,k]+=v
  for lev,lang,mode,n in x['counts']:
   d[mode]+=n
   if mode!='windowed':d['held']+=n;per[lev]+=n
   if mode=='scanned':
    for k,r in reg.items():
     if r['langs']=='*' or lang in r['langs']:d[names[k]]+=n;eligible[cc,lev,lang,names[k]]+=n
   if mode=='windowed':d[names['par']]-=n;eligible[cc,lev,lang,names['par']]-=n
  assert per==Counter(x['levels'])
assert len(seen)==a['units']==a['planned'] and set(labels)==set(ccs)==set(a['by_country']) and len(labels)==227
assert dict(eligible)=={(r['cc'],r['level'],r['lang'],r['method']):r['provisions'] for r in map(json.loads,open('roll/coverage/ledger.jsonl'))}
assert flags==Counter({(cc,k):n for cc,k,n in connect().execute("select cc,k,count(*) from 'roll/b*.parquet' group by 1,2").fetchall()})
for c,d in ccs.items():assert a['by_country'][c]==[d['scanned'],d['held']]
t=sum(ccs.values(),Counter());assert t['raw flags']==a['flags'] and t['held']==a['held']
for k,n in a['excluded'].items():assert t[k]==n
for k,name in names.items():assert t[name]==s['scan'][name]['provisions'] and sum(v for (c,h),v in flags.items() if h==k)==s['scan'][name]['flags']
cols=['units','raw flags','held','scanned','tax','personal','empty','long','windowed',*s['scan']];out=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n');out.writerow(['territory','key','unit pass',*cols]);
for c,d in sorted(ccs.items()):out.writerow([labels[c],c,'complete',*[d[k] for k in cols]])
