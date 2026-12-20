"""No annotations passed to the checkers. The tags and reported text may be short and
redacted. A rejection can be important even if no second parser recognises the text.
"""
from align import *
from score import interval
import rules as r
from families import family
from itertools import combinations
import unicodedata as U
kinds=['Wording','Wrong references','Gaps in coverage','Language differences','Staff totals','Contradictions','European rules','Local powers','Treaties','Constitutional questions']
root=Path('bench');out=root/'extension.json'
def rows():
 clips={}
 for f in ('dec16/picked','dec16/picked2','full/picked2'):
  for x in json.load(open(f'rank/{f}.json')):
   if x['verified']:clips[x['tag']]=x['clip']
 for b in ('r01','r02'):
  for x in json.load(open(f'readlead/{b}/index.json')).values():
   if not x['control']:
    for t in x['tags']:clips[t]=x['clip']
 d=connect();d.execute('''create temp table pot as select a.key,a.kind,a.status,a.words,a.cc,a.lang,a.part from 'ledger/all.parquet' a where a.scope='law' and not a.ambiguous and a.kind in (select unnest(?)) and a.status in ('copy','official','rejected')''',[kinds]);
 rec=d.execute('''with votes as (select i.key, v.tag, v.batch, v.status from 'ledger/decisions.parquet' v join 'ledger/identity.parquet' i using(source) where v.verified and not(v.ambiguous or v.excluded) and v.batch in ('dec16','full','r01','r02')) select p.*,v.tag from pot p left join votes v on p.key=v.key and p.status=v.status where v.tag is not null or p.part in ('research','bulk') qualify row_number() over(partition by p.key order by md5(v.tag))=1 order by md5(p.key)''').fetchall()
 print('cohort',len(rec),'all unambiguous',d.execute('from pot select count(*)').fetchone()[0]);d.close()
 for key,k,status,q,c,l,part,tag in rec:
  t=(clips[tag] if tag else q) or '';ls=re.split('[ /_,-]',l or '');lang=ls[0].lower()
  yield uid(key),k,status,t,c,lang,bool(tag)

# English fixed pairs from application language. No frequency tuning.
pair=re.compile(r'\b(?:in accordance|in compliance|consistent)\s+(?P<a>the|this|that|a|any|section|regulation|paragraph)\b|\b(?:subject|pursuant|relating|without prejudice|in addition|with respect|having regard)\s+(?P<b>the|this|that|a|any|section|regulation|paragraph)\b|\b(?:for the purpose(?:s)?|by virtue|in respect|in lieu|on behalf|in pursuance|in excess|in accordance with the provisions)\s+(?P<c>the|this|that|a|any|section|regulation|paragraph)\b|\b(?:shall|may|must)\s+(?P<d>is|are|was|were|entitled|deemed|liable|required|permitted|considered|made)\b',re.I)

def wording(t,c,l,review):
 t=t.split(' | ',1)[1] if review else t
 pos=t.find('¦');t=t.replace('¦','');at=lambda a:pos<0 or abs(a-pos)<=1
 ok=l=='en' and bool(t.strip());comp=l in r.registry['other']['langs'] and bool(t) and len(c)==2
 return {'script':any(at(m.start(m.lastgroup)) for m in pair.finditer(t)) if ok else None,
 'tree':any(at(v['a']) for v in r.gaps(t,l)) if ok else None,
 'comparison':any(at(v['a']) for v in r.abroad(t,l,c)) if comp else None}

def translation(t):
 # Number-preserving translation necessary only for like references. Bag vs nested sequences.
 a=t.split(' | ')
 if len(a)!=2:return dict(script=None,tree=None)
 def parse(u):return [tuple(re.findall(r'\d+|[a-z]',x)) for x in re.findall(r'\d+(?:\s*\(\s*(?:\d+|[a-z])\s*\))*',u.lower())]
 nums=[re.findall(r'\d+',x) for x in a];groups=list(map(parse,a));ok=all(nums)
 return dict(script=sorted(nums[0])!=sorted(nums[1]) if ok else None,tree=groups[0]!=groups[1] if ok else None)

def reference(t,review):
 seg=t.split(' | ');missing=dict(script=None,tree=None)
 if not review or len(seg)!=3:return missing
 ref,labels,_=seg;m=re.search(r'\b\d{1,4}\b',ref)
 if not m or not labels.strip() or '…' in labels:return missing
 n=int(m[0]);series=C.defaultdict(list)
 for x in labels.split():
  if f:=re.fullmatch(r'(\(?)(\d{1,4})([.)])',x):series[f[1],f[3]].append(int(f[2]))
 def peer(xs):return len(xs)>=3 and xs[0]==1 and xs==sorted(set(xs)) and min(xs)<n<max(xs)
 return dict(script=n not in [v for vs in series.values() for v in vs] if series else None,
 tree=any(peer(vs) and n not in vs for vs in series.values()) if series else None)

def counts(t,l,review,staff):
 if review:t=t.split(' | ',1)[1].replace(' / ','\n')
 t=U.normalize('NFKC',t);digits=len(re.findall('[0-9]+',t));flat=None;tree=None
 if staff:
  col=[];checks=[]
  for line in t.splitlines():
   if m:=re.search(r'([0-9]{1,10})\s*$',line):
    if re.search(r'(?i)\btotal[e]?\b',line):
     if len(col)>=2:checks.append(sum(col)!=int(m[1]))
     col=[]
    else:col.append(int(m[1]))
  for m in re.finditer(r'(?<!\d)(\d{1,10}(?:\s*\+\s*\d{1,10})+)\s*=\s*(\d{1,10})\b',t):checks.append(sum(map(int,m[1].split('+')))!=int(m[2]))
  if checks:flat=any(checks)
  if r.add.search(t) or len(r.cell.findall(t))>=4:tree=bool(list(r.totals(t,l)))
 else:
  spans=[(int(a),int(b)) for a,b in re.findall(r'\b(\d{1,10})\s*(?:[-–—]|to|a|à|au)\s*(\d{1,10})\b',t) if int(a)<int(b)]
  if len(spans)>=2:flat=any(z!=y+1 for (_,y),(z,_) in zip(spans,spans[1:]))
  if len(r.band.findall(t))>=4:tree=bool(list(r.bands(t,l)))
 return dict(script=flat,tree=tree)

def check(k,t,c,l,review):
 if k=='Wording':return wording(t,c,l,review)
 if k=='Wrong references':return reference(t,review)
 if k=='Language differences':return translation(t)
 if k in ('Staff totals','Gaps in coverage'):return counts(t,l,review,k=='Staff totals')
 return {} # no operative pair plus controlling law supplied in benchmark format

def run():
 data=[]
 for key,k,status,t,c,l,review in rows():
  scores=check(k,t,c,l,review);assert all(v in (True,False,None) for v in scores.values())
  data.append(dict(key=key,fingerprint=uid((t,c,l)),lang=l,kind=k,status=status,review=review,scores=scores))
 assert len(data)==len(set(x['key'] for x in data));return data

def summarise(data):
 groups=C.defaultdict(list);result=[]
 for x in data:groups[x['kind'],x['status']!='rejected'].append(x)
 for (kind,pos),ls in sorted(groups.items()):
  n=len(ls);methods={};pairs={};statuses=C.Counter(x['status'] for x in ls)
  for name in ls[0]['scores']:
   c=C.Counter(x['scores'][name] for x in ls)
   if c[None]==n:continue
   count=c[True] if pos else n-c[True];methods[name]=dict(count=count,no_input=c[None],aligned_no_alarm=c[False],interval=interval(count,n),by_verdict={k:sum(x['scores'][name] is True for x in ls if x['status']==k) for k in statuses})
  for l,r0 in combinations(methods,2):
   masks=[[bool(x['scores'][j]) for j in [l,r0]] for x in ls];pairs[l+' + '+r0]=dict(both_flag=sum(map(all,masks)),either_flags=sum(map(any,masks)))
  result.append(dict(type=kind,family=family[kind],sample=n,positive=pos,copy=statuses['copy'],official=statuses['official'],rejected=statuses['rejected'],methods=methods,combinations=pairs,unaligned=sum(not any(v!=None for v in x['scores'].values()) for x in ls),clips=sum(x['review'] for x in ls)))
 return result

def add(s):
 f=json.load(open(out));ls=summarise(f['rows']);assert ls==f['summary']
 for row in ls:
  if not row['methods']:continue
  k=row['type'];m=row['methods'];key='would_catch' if row['positive'] else 'would_reject';assert k not in s[key]
  s[key][k]=dict(sample=row['sample'],**{a:b['count'] for a,b in m.items()})
  s['intervals'][key][k]=dict(population=row['sample'],excerpt_only=row['sample'],unaligned=row['unaligned'],methods=m)
  s['combinations'][key][k]=row['combinations']
 s['excerpt_tests']=dict(rows=ls,note='Retrospective check on verified, settled cases in further types. Some formats inspected beforehand. These are selected excerpts, not a blind test. Matching an apparent gap in a clip is not proof. No legal conclusion from a single side of a conflict. Omitted methods had no suitable input. Non-alarms include missing inputs, not judgments of innocence. The last column by verdict counts alarms, even on rejections.')
 s['replay_note']+=' Additional excerpt checks are retrospective. See excerpt tests for sample, verdict and missing inputs.'
if __name__=='__main__':
 import sys
 data=run();ls=summarise(data)
 print([(x['type'],x['positive'],x['sample'],[(k,v['count'],v['no_input']) for k,v in x['methods'].items()]) for x in ls])
 if '--freeze' in sys.argv:
  assert not out.exists();put(out,dict(timestamp=now(),inputs=json.load(open('ledger/readers.json')),rows=data,summary=ls,digests={p:hashlib.sha256(Path(p).read_bytes()).hexdigest() for p in ('bench/extension-plan.json','extend.py','rules.py','deps/pairs.json')}))
