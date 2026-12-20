"""Private held-token audit, no open vocabulary; run with cwd's interpreter and imports."""
from raw import *
import time
name=Path.cwd().name
import graph,route7
assert name=='transit'
langs={k:'' for k in ('fbpin','fbwritten','fbchange','fbyear','fbexpiry','fbhead','fbsteps','fbcorridor')};side='edge'
read=lambda f:json.load(open('qa/'+f+'.json'))
ver=hashlib.sha256(Path(__file__).read_bytes()).hexdigest();clock=time.process_time()
cache=Path('qa/mask-cache.json');prev=json.load(cache.open()) if cache.exists() else {}
receipt=read('current')['sha256'];select=read('selection');groups=read('languages');over=read('overlay');test=read(side)
assert test['receipt']==receipt and over['receipt']==receipt
chosen=set()
by={};good=set();rank=defaultdict(list);lev=Counter();rev={};todo=defaultdict(lambda:defaultdict(dict));out={}
for line in gzip.open('qa/current.gz'):
 h=json.loads(line);g=h['g'];i=h['id'];k,l=g.split('|')
 if k not in langs or groups[g]['machine_gate']!='machine':continue
 assert i not in by
 if i in over['extra']:h['file_ok']=True
 ok=bool(h['lean_ok'] and not h['err'] and h['file_ok'] and h['cross']!='conflict')
 if k in ('fbpin',):ok=ok and test['checks'].get(i)=='matched'
 by[i]=h
 if ok:
  good.add(i)
  if h['hit']:rank[k].append(i);lev[g]+=1
for k in langs:
 qualified=[g for g,v in groups.items() if g.startswith(k+'|') and v['machine_gate']=='machine']
 ordered=sorted(qualified,key=lambda g:(-lev[g],-groups[g]['questions'],g))
 chosen.update(ordered[:6])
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
keep.update("at within months year years week weeks minutes days day month hours hour minutes minute seconds january not exceed greater shall than more less exceed including over calendar working below least longer before after between period first dies mois jour semaine année années semaines minutes mois heures binnen dagen jaar jaren maanden jahre jahren monat monaten wochen tagen tage stunden semana semanas meses día días horas minutos segundos anos anos horas meses quilogramas kilometros metri km peso litres tonnes kg mm cm ha m kwh mg kw kg metres litres kilograms tonne tonnen gramy miesięcy godzin tygodni dniom latach latami lata dni год лет дней для дней суток месяцев месяцев дней дней недель года anno anni mesi ore giorni di settimane giorni anni giorni kg não puede superiore a pas au plus tard au-delà de inférieur moins de da limite non supérieur à avant un total pari ne exceeding dépassant kilogramos semaines supérieur above superior oltre sino ok acht inner halb innerhalb einem zahl bis nach il giorni massimo máximo superar exceder máximo máximo shall no each legislativo vigente anno successivi o dentro termini uguale dal die legge land".split())
keep.update("means shall mean has meaning defined refers désigne signifie entend significa entiende designa bedeutet bezeichnet oznacza intende betekent increase increased increases increasing raised reduced lowered decreased decreases decreasing decrease decreasing durations prior until after before working consecutive natural clear".split())
word=re.compile(r'[^\W\d_]+')
def cleanq(s):
 def f(m):
  v=m[0];return v if v.lower() in keep or v in ko else '_'
 return ' '.join(word.sub(f,s).replace('\n','↵').split())
def pathno(r):
 path=r[6];return '/'.join(re.findall('[0-9]+',str(path))) or '?'
def display(h,ds,rs):
 k,l=h['g'].split('|');m=h['extra'];z=h['op'];p=h['fp'];t=ds[p][0];a,b=h['a'],h['end'];frag=t[a:b]
 from kit import engine as E
 if k=='fbpin':return [cleanq(frag),z[2],m[0]]
 if k=='fbhead':
  # Never display the term itself, including on a matching digest.
  def shape(p,a,b):
   s=ds[p][0];tail=s[b:b+33];end=route7.cue.search(tail)
   return [cleanq(s[max(0,a-12):a]),len(s[a:b]),cleanq(tail[:end.end()]) if end else '?']
  return [shape(p,a,b),shape(*m) if m else '-']
 if k in ('fbsteps','fbcorridor','fbchange'):return [cleanq(frag),z[1:],cleanq(t[max(a-9,0):a]),cleanq(t[b:b+8])]
 if k=='fbwritten':
  # Only a kit single-numeral match, no novel term
  rx,d=route7.witnesses(E.loadcode(l));q=rx.fullmatch(frag);return [cleanq(t[max(a-18,0):a]),q[1],cleanq(frag[len(q[1]):]),z[1:],m[0]]
 if k=='fbyear':return [frag,t[m[1]:m[2]],cleanq(t[b:b+10])]
 if k=='fbexpiry':return [frag,z[1:]]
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
