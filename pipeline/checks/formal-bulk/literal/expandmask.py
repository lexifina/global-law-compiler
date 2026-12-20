from raw import *
import time
start=time.process_time();q=Path('qa');read=lambda p:json.load(open(p)); todo=defaultdict(lambda:defaultdict(list));want={};out={}
for k in ['fbspan','fbceil']:
 p=q/(k+'-deck.json');d=read(p);assert d['receipt']==read(q/'current.json')['sha256']
 for g,ls in dict(top=d['top'],**d['samples']).items():
  for n,i in enumerate(ls,1):
   v=d['rows'][i]
   if v and ('_' in v[0] or g=='top'):want[i]=k+'/'+g+'/'+str(n)
over=read(q/'overlay.json')['extra']
for line in gzip.open(q/'current.gz'):
 h=json.loads(line);i=h['id']
 if i in want:todo[h['b']][h['part'],h['unit']].append(h)
# Exact closed lexicon from kit, plus inflections
allowed=set('minutes minute sous excédant dépassant ne peut pas être doit excéder dépasser supérieur à habitants habitant membres membre habitants délai ans jours jour moins de dans jusqu jusqu’à par més mois heures ou moins plus au maximum personnes personne inférieur pas inferior a menos que habitantes habitante miembros miembro personas persona hasta días hora meno di non più superiore maggiore massimo fino anni anno mese mesi minuti minuto ore ora entro il giorni giorno inferiore lat roku do w ciągu terminie mniej niż dni dnia dniu dzień miesiąc miesiące miesięcy miesiąca godzin godzina godziny minut minuty min mieszkańców osób 일내 월이내 분 년이내 개월이내 년이하 개월미만 명이내 명이내로 명이내의 명미만 인미만 미만 명 명이내인 명이하 일이내 이내의 일 이내 인'.split())
r=re.compile(r'[^\W\d_]+');mask=lambda m:m[0] if m[0].lower() in allowed else '_'
for b,units in sorted(todo.items()):
 idx=index(b);ds={(x['part'],x['unit']):x for x in rows(b)}
 for (p,u),hs in units.items():
  rs={r[0]:r for r in facts(b,p,u,{h['fp'] for h in hs},idx)};obs,c=rows_for(ds[p,u],rs)
  for h in hs:
   i=h['id'];t,_,status,*rest=obs[h['fp']];assert status in MATCH or i in over
   out[i]=want[i],r.sub(mask,t[h['a']:h['end']])
 print(b,len(out),round(time.process_time()-start,2),flush=True)
assert set(want)==set(out)
(q/'closed.json').write_text(json.dumps(out,ensure_ascii=False,sort_keys=True))
