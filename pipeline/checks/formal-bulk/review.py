"""Compact decks of date operands, never a document passage. Only grammar-known words.
Counts accuracy and findings separately. Flag queue deterministic score desc then ID hash.
"""
import rules,datetime,sys,unicodedata
from summarize import *
review=Path('review');review.mkdir(exist_ok=True)
lang=D('qa/languages.json');selection=D('qa/selection.json');rev=D('qa/current.json')
over=D('qa/overlay.json')
if over['receipt']!=rev['sha256']:over={}
selected={i for vs in selection.values() for i in vs};read=D('qa/read.json');top=defaultdict(list);picks=defaultdict(list);tot=Counter();exclude=Counter()
def show(h):
 k=K(h['g']);l=L(h['g']);q=h['trace'];op=h['op'][1:];
 if not isinstance(q,str) or len(q)>68 or len(re.findall('[0-9]',q))>8:return
 if h['rule'].endswith('iso') and k=='fbcal':
  if not re.fullmatch('[0-9]{4}-[0-9]{2}-[0-9]{2}',q):return
 else:
  if l not in rules.dates:return
  words=set().union(*rules.dates[l])|{'de','er','th','rd','st','nd','º','del','of','den','г','r'}
  if any(w not in words for w in re.findall(r'[^\W\d_]+',q.lower())):return
  if re.search(r'[^\w .,\t/–-]',q):return
 try:expected=datetime.date(*op[:3]).strftime('%a')
 except ValueError:expected='x'
 return [h['id'],l,q,'/'.join(map(str,op)),expected,h['score'],h['act_hash'],h['hit']]
with gzip.open('qa/current.gz') as f:
 for line in f:
  if b'fbcal' not in line and b'fbweek' not in line:continue
  h=json.loads(line);g=h['g'];k=K(g)
  if k not in ('fbcal','fbweek'):continue
  if h['id'] in over.get('extra',{}):h['file_ok']=True
  z=show(h);approved=good(h) and lang.get(g,{}).get('machine_gate')=='machine'
  if h['hit']:
   tot[k]+=1
   if not approved:exclude[k+'_ungated']+=1
   elif not z:exclude[k+'_mask']+=1
   else:top[k].append(z)
  if z and h['id'] in selected and good(h):picks[g].append(z)
for k,rows in top.items():
 rows.sort(key=lambda r:(-r[5],r[0]));save('review/'+k+'.json',rows)
 print(k,tot[k],len(rows),exclude[k+'_ungated'],exclude[k+'_mask'],Counter(x[1] for x in rows[:100]).most_common(10),len(set(x[2] for x in rows[:100])))
print('full samples',sum(len(v)==60 for v in picks.values()));save('review/samples.json',picks)
