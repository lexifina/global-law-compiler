import re,json,gzip,pathlib,hashlib,collections
P=pathlib.Path('/data/lint/corpora/portugal-law');seen=set();C=collections.Counter();D={};J=collections.defaultdict(list)
for x in map(json.loads,gzip.open('cross.p2.jsonl.gz')):
 if x['cc']!='pt':continue
 a=x['act'];J[a].append(x)
with gzip.open('dateproof.gz','wt') as out:
 for a,rows in J.items():
  assert re.fullmatch('legislacao/[a-z-]+/[0-9]{4}/[a-z0-9-]+',a)
  p=P/a
  if not (p/'record.json').exists():C['missing']+=1;continue
  r=json.load(open(p/'record.json'));title=r['summary'] or ''
  if re.search(r'(?i)\btribut|fisc|\bimpost|aduan|direitos de importa|orçamento|taxas|tarif|contribuiç|selo|\bIVA\b|\bIRS\b|\bIRC\b|nomeaç|exoner|nacion[ao]li[zd]',title):C['policy']+=1;continue
  t=(p/'texto.md').read_text();sha=r['source_sha256'];h=[test for test,txt in [('literal',t),('strip',t.strip()),('lf',t.strip()+'\n'),('body',t.split('\n',1)[-1].strip())] if hashlib.sha256(txt.encode()).hexdigest()==sha];C[str(h)]+=1
  ok=[s['words'] in t and s['url']==r['source'] for s in rows];C['matched']+=sum(ok);C['missed']+=len(ok)-sum(ok)
  D[a]={k:r.get(k) for k in ('published','publication','series','pages','source','pdf','checked_on','source_sha256','text_status')};D[a].update(raw_hash_check=h,all_text=all(ok),title=title[:260]);print(json.dumps([a,D[a]],ensure_ascii=False),file=out)
print(C,len(J),len(D))
