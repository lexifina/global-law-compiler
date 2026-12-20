from refine import *
import pyarrow as pa,pyarrow.parquet as pq,pyarrow.compute as pc
old=duckdb.connect('../sczh1218/errors.duckdb',read_only=True,config={'threads':2})
cs=tuple(json.load(open('lane.json')));seen=set(old.execute(f'select cc,act,prov,kind from findings where cc in {cs}').fetchall());out=C.defaultdict(list);sig=set();sample=C.defaultdict(list)
for f in glob.glob('nd-rtl-*-18.json'):
 for x in json.load(open(f)):seen.add(tuple(x[j] for j in ['cc','act','prov','kind']))
for c in cs:
 if not Path(c+'.raw').exists():continue
 raw=json.load(open(c+'.raw'))[1];ids=pa.array([x['prov'] for x in raw if x['r']=='balance' and x['prov']],type=pa.string());texts={}
 if len(ids):
  for b in pq.ParquetFile('index/'+c+'/provisions.parquet').iter_batches(columns=['prov_id','act_id','text']):
   for z in b.filter(pc.is_in(b.column('prov_id'),value_set=ids)).to_pylist():texts[z['act_id'],z['prov_id']]=z['text']
 for x in raw:
  if x['r'] not in ['balance','word'] or not x['prov'] or x['level'] not in 'acts secondary constitution'.split() or x['lang'] not in ['ar','fa','ur','ps']:continue
  if x['r']=='balance':
   x['body']=texts[x['act'],x['prov']];assert sha(x['body'])==x['fp']
  k=refine(x)
  if not k:continue
  kind='Repeated word' if k=='word' else 'Punctuation';det='rtl-'+k
  place=(c,x['act'],x['prov'],kind);w=x['words'];h=(c,x['fp'],kind);q=(kind,' '.join(x['ctx'].split())[:88])
  if place in seen or h in sig or q in sig:continue
  sig.update([h,q]);seen.add(place);key=det+':'+sha(str((place,w,x['i'])))[:32]
  row={j:x[j] for j in 'cc unit lang act prov words url title level'.split()}
  row.update(words=w,key=key,part='national',kind=kind,why=f"{x['r']} at codepoint {x['i']} in logical order",first=None,checked=[],found_by=['script'],status='flag',evidence=sha(w),detector=det,version=sha(''.join(Path(n+'.py').read_text() for n in ['native','refine','preview']))[:20],also=[])
  out[k].append(row);sample[k].append([key,c,x['ctx'].replace('\n',' ')])
for k,v in out.items():
 print(k,len(v),C.Counter(x['cc'] for x in v));json.dump(v,open('trial-'+k+'.json','w'),ensure_ascii=False)
 for key,c,t in sorted(sample[k],key=lambda x:sha('1218'+x[0]))[:25]:print(c,t)
