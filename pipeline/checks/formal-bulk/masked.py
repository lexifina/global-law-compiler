"""Private held-token audit, no open vocabulary; run with cwd's interpreter and imports."""
from raw import *
import time
name=Path.cwd().name
if name=='broad':
 import graph
 langs=dict(fborder='fr pl es it',fbgrid='pl pt fr',fbwalk='en it',fblink='fr it es pl')
 side='edge'
elif name=='literal':
 import extra
 langs=dict(fbusage='en ko ja it',fbspan='fr pl it ko',fbceil='ko fr es')
 side='inventory'
else:raise AssertionError
read=lambda f:json.load(open('qa/'+f+'.json'))
ver=hashlib.sha256(Path(__file__).read_bytes()).hexdigest();clock=time.process_time()
cache=Path('qa/mask-cache.json');prev=json.load(cache.open()) if cache.exists() else {}
receipt=read('current')['sha256'];select=read('selection');groups=read('languages');over=read('overlay');test=read(side)
assert test['receipt']==receipt and over['receipt']==receipt
chosen={k+'|'+l for k,val in langs.items() for l in val.split() if groups.get(k+'|'+l,{}).get('machine_gate')=='machine'}
by={};good=set();rank=defaultdict(list);lev=Counter();rev={};todo=defaultdict(lambda:defaultdict(dict));out={}
for line in gzip.open('qa/current.gz'):
 h=json.loads(line);g=h['g'];i=h['id'];k,l=g.split('|')
 if k not in langs or groups[g]['machine_gate']!='machine':continue
 assert i not in by
 if i in over['extra']:h['file_ok']=True
 ok=bool(h['lean_ok'] and not h['err'] and h['file_ok'] and h['cross']!='conflict')
 if k in ('fblink','fbwalk','fbusage'):ok=ok and test['checks'].get(i)=='matched'
 by[i]=h
 if ok:
  good.add(i)
  if h['hit']:rank[k].append(i);lev[g]+=1
S={g:select[g] for g in sorted(chosen)}
R={k:sorted(rank[k],key=lambda i:(-by[i]['score'],i))[:100] for k in langs};stats=Counter()
for i in set().union(*S.values(),*R.values()):
 h=by[i];j=ver+':'+i+':'+h['fp'];rev[i]=[h['g'],h['act_hash']]
 if i not in good:out[i]=None;continue
 if j in prev:out[i]=prev[j];continue
 todo[h['b']][h['part'],h['unit']][i]=h
print(name,len(by),len(good),len(S),{k:len(v) for k,v in rank.items()},len(rev),flush=True)
# Strict surface whitelist; keep punctuation and quantities. Hide unrecognized words.
keep=set(('article art article articles articoli articolo section sections sec s artículo artículos artykuł paragraphe paragrafo paragraf comma commi comma of the this that and et or del della presente stesso codice legge decreto regolamento regulation act as defined in shall have meaning given see used by referred to under any from on di al apply applicable ai al alla cui bis ter au de cette du présent présente le ce la el en nel un uno e dello oltre da dei il à abrogato abrogé omitted repealed revoked '+
'between entre od do von bis depuis from to a and i y jusqu jusquà fra jusqu’au da hasta through até w okres okresie an ans año años année années lata dni lat dniu dzień dniem roku rok r semaine semaines jour jours mois meses mes años hora heures heures mois horas km kg euro euros km kwh kw min mg ha m l zł zl por na pour par au x n no złotych personas jours da dni roboczych días dias horas ans mois '+
'dans les plazo dentro plazo de w terminie niż ciągu od più entro termine délai maximum inférieur égale égal ne pas excéder plus moins heures osoby osób personnes personas anni giorni meses mesi mois mois heures mois osób osób mniej najmniej lat inférieur égal supérieur per nie więcej maksymalnie personnes personne personas persona').split())
# Hangul numerals and qualifiers; do not export any novel words
ko=set('년 개월 월 일 주 시간 이내 이하 미만 명 인 연 개 일간 일의 일에 일까지 일이내 이내에 에 후 이전 이내로 년이하 년이내 일내 그 이하의 이내의 이상의 명이하 명미만'.split())
word=re.compile(r'[^\W\d_]+')
def cleanq(s):
 def f(m):
  v=m[0];return v if v.lower() in keep or v in ko else '_'
 return ' '.join(word.sub(f,s).replace('\n','↵').split())
def pathno(r):
 path=r[6];return '/'.join(re.findall('[0-9]+',str(path))) or '?'
def display(h,ds,rs):
 k,l=h['g'].split('|');m=h['extra'];z=h['op'];p=h['fp'];t=ds[p][0];a,b=h['a'],h['end'];frag=t[a:b]
 if k=='fbusage':
  q=extra.head.match(t,a-1)
  if not q or q.span(1)!=(a,b) or extra.tag(extra.fold(q[1]))!=('%024x'%z[1]):return None
  return [t[a-1]+'X'+t[b:q.end()],len(frag),*m]
 if k in ('fbceil','fbspan'):
  return [cleanq(frag),*m[2:],z[2],cleanq(t[max(a-8,0):a]),cleanq(t[b:b+6])]
 if k=='fborder':
  return [cleanq(t[max(a-9,0):a]),cleanq(frag),cleanq(t[b:b+6]),m[-1],z[1:]]
 if k=='fbgrid':
  return [cleanq(t[max(a-9,0):a]),cleanq(t[a:m[1]]),cleanq(t[m[1]:m[2]]),cleanq(t[m[2]:b]),m[-1],z[1:]]
 if k=='fblink':
  return [cleanq(frag)[:50],pathno(rs[m[0]]),rs[m[0]][3]==rs[p][3],bool(graph.dead.fullmatch(ds[m[0]][0]))]
 if k=='fbwalk':
  kind,path,pairs,end=m
  if kind=='end' and graph.dead.fullmatch(ds[end[0]][0]):term=cleanq(ds[end[0]][0]);termno=pathno(rs[end[0]])
  elif kind=='ring':term='ring';termno=pathno(rs[p])
  else:return None
  return [[[pathno(rs[f]),cleanq(ds[f][0][max(i-13,0):i]),cleanq(ds[f][0][i:j])[:38],cleanq(ds[f][0][j:j+26])] for f,i,j in pairs],termno,term]
 raise AssertionError(k)
for b,units in sorted(todo.items()):
 idx=index(b);ds={(x['part'],x['unit']):x for x in rows(b)}
 for (p,u),hs in units.items():
  need={h['id']:{h['fp'],*more_fps(h)} for h in hs.values()};wanted=set.union(*need.values())
  rs={r[0]:r for r in facts(b,p,u,wanted,idx)};obs,c=rows_for(ds[p,u],rs);stats+=c
  for i,h in hs.items():
   ck=ver+':'+i+':'+h['fp']
   if any(fp not in obs or obs[fp][2] not in MATCH and i not in over['extra'] for fp in need[i]):out[i]=None;continue
   out[i]=prev[ck]=display(h,obs,rs)
 tmp=cache.with_suffix('.new');tmp.write_text(json.dumps(prev,ensure_ascii=False));tmp.replace(cache)
 print(b,len(out),round(time.process_time()-clock,2),flush=True)
for k in langs:
 ids=set(R[k]).union(*(v for g,v in S.items() if g.split('|')[0]==k));res=dict(receipt=receipt,version=ver,queue_size=len(rank[k]),by_group={g:n for g,n in lev.items() if g.split('|')[0]==k},top=R[k],samples={g:v for g,v in S.items() if g.split('|')[0]==k},rows={i:out[i] for i in ids},meta={i:rev[i] for i in ids})
 assert sum(res['by_group'].values())==res['queue_size']
 path=Path('qa/'+k+'-deck.json');tmp=path.with_suffix('.new');tmp.write_text(json.dumps(res,ensure_ascii=False,sort_keys=True));tmp.replace(path)
print(len(out),stats,time.process_time()-clock)
