from pathlib import Path
p=Path('build.py');s=p.read_text();s=s.replace('claims={',"from enrich import compose\nzblind.update(tsv('more.tsv'))\nclaims={");s=s.replace("for d in rows(b/'smt.jsonl'):","for d in [*rows(b/'smt.jsonl'),*rows(b/'additional.jsonl')]:").replace("f='first:'+P(d['file']).stem","f=d.get('family','first:'+P(d['file']).stem)").replace("z(f+':'+str(d['i'])","z(f+':'+P(d['file']).stem+':'+str(d['i'])");s=s.replace('M={d[', '''for d in rows(b/'extra-waves.jsonl'):
 f=d['family'];z(f+':'+str(d['id']),f,d['formula'],d['label'],d['r']+' on supplied values only; see formula and controls.',d,['L014','L008','L018'])
M={d[''');s=s.replace('for f,rs in families.items():', '''for r in R:compose(r,json.loads(r['evidence']))
for f,rs in families.items():''').replace("dict(n=len(rs)))","dict(n=len(rs)))\n R[-1]['composition']=J(dict(directions=list(set(json.loads(x['composition']).get('direction') for x in rs)),representative_only=json.loads(rs[0]['composition'])))")
s+='''
S=[]
for series,f in [('v1','compose1.gz'),('v2','compose2test.gz'),('v2early','compose2early.gz')]:
 for d in rows(b/f):
  q=d['q'];t=q['kind'];special=''
  if series=='v2'and d['id']==[0,0]:special=' Omits (aa) and (ba) seats.'
  if series=='v1':special={[174,0][0]:' Insurer and broker roles conflated.',183:' Boy/girl disjunction and inclusive age mistranscribed.',133:' Truncated definition.'}.get(d['id'][0],'')
  family='v1:'+t;reader=zblind.get(family,'PENDING')
  if series!='v1':reader='Same join operation as v1 (reader saw v1 only): '+reader
  S.append(dict(id=series+':'+str(d['id']),family=series+':'+t,statement=J(q),reader=reader,claim='Screen for '+t,actual=str(d['both'])+' vs '+q['target']+'; open case, not a verdict.'+special,grade='hold',codes='L014'+(' L015' if d['unbound']else '')+(' L013 L002' if d['zero']else '')+(' L001' if special else ''),repair='Bind unresolved conditions; check actors and all items.',evidence=J(d)))
pq.write_table(pa.Table.from_pylist(S),b/'followup.parquet',compression='zstd');print('supplement',len(S),collections.Counter(r['family']for r in S if 'PENDING'in r['reader']))
''';p.write_text(s)
