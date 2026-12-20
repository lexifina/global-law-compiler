"""One-panel development diagnostic on kit packet format; no retrieval, cache or alarms.
Count ability to represent an observation. No inference about edits, strength of claim or external truth.
"""
import hashlib,json,pathlib,sys,re,collections,time
K=pathlib.Path('../kit');C=K/'cases'
# Never combine panels or releases. Exclude w03,04,06 after exploratory size/shape reads with uncertain release.
versions={i:'1.0.1' if i in (1,7,8) else '1.1' for i in (1,2,5,7,8,9,10,11,12)}
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
manifest='fa50f3d21f99f59513b8a4cb603cb98093a94e87e21f6078aa09ac6b2d127560'
assert sha(C/'SHA256SUMS')==manifest
pins={s[66:]:s[:64] for s in (C/'SHA256SUMS').read_text().splitlines()}
for f in ['__init__.py','data/practice-A.parquet']+[f'data/v11/w{i:02d}/practice-A.parquet' for i,v in versions.items() if v=='1.1']:
 assert sha(C/f)==pins[f]
sys.path.insert(0,str(K));import cases
from facts.review import reviewed
from literal import twice,heads
from units import paired
from bind import doc,grounded
import dates

def takes(q):
 s,t=q['text'],q['second_text'];l=q['doc']['lang'];m=(q['second'] or {}).get('lang');w=q['wave']
 if w==1:
  for h in reviewed(s,l):
   if h['kind']=='pair' and type(h['data'].get('numeric_equal'))==bool and not h['flags']:
    try:twice('figures',[h['raw']],l);return 'whole numeral pair'
    except (ValueError,IndexError,KeyError):pass
 elif w==7:
  ls=re.findall('(?im)^[ #\\t]*('+heads+r'\s*\d+[.º°৷]?|第[零一二三四五六七八九十百]+[条條])(?=$|\s)',s)
  if len(ls)>1:twice('labels',ls,l);return 'two or more explicit headings'
 elif w==8:
  match=re.search(r'(?<!\w)[^\W\d_]+ [^\W\d_]+(?!\w)',s)
  if match:twice('doubled',[match[0]],l);return 'adjacent alphabetic pair'
 elif w==5:
  if t and l!=m:
   a=paired(s,l)[0];b=paired(t,m)[0]
   if len(a)==len(b)==1 and a[0][0]==b[0][0]:return 'one time count each in like units'
 elif w==12:
  if t and l==m=='de':
   grounded(dates.translate(dict(id='probe',type='treaty_date',source='exercise',docs=[doc(s,'1',l),doc(t,'2',m)])))
   return 'anchored Swiss title and German reference'
 else:return 'no adapter'
 return 'no match'

if __name__=='__main__':
 out={}
 for w,v in versions.items():
  by=collections.defaultdict(collections.Counter);freq=collections.Counter();a=time.process_time()
  for q in cases.packets(w,'practice','A',version=v):
   assert q['wave']==w
   try:r=takes(q)
   except (ValueError,KeyError,IndexError,StopIteration):r='no match'
   by[q['doc']['lang']][r]+=1;freq[r]+=1
  out[w]=dict(lang=dict(by),total=sum(freq.values()),counts=freq,release=v,cpu_s=round(time.process_time()-a,6));print(w,out[w]['total'],freq,out[w]['cpu_s'])
 pathlib.Path('readiness.json').write_text(json.dumps(dict(manifest=manifest,panel='practice A',note='shape and first slot only, not localization or a comparison',waves=out),indent=2))
