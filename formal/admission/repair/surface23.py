"""Private surface reading. No formula, receipt, peer field, citation coordinates or country metadata input. After v16 and v22. Not legal resolution or blind human evidence."""
import re,json,sys,hashlib,gzip
from strong import rule,add,validate
from pathlib import Path
H=lambda b:hashlib.sha256(b).hexdigest()
# Require explicitly typed, matching primary title / citation pairs. Children stricter:
# ascending unit numbering with a leading line head; local occurrence before next head.
A=r'articles?|sections?|artículos?|artigos?|artikels?|articoli|articolo|pasal|regulations?|rules?|art\.?|čl\.?|§'
C=r'subsections?|subregulations?|subrules?|subparagraphs?|paragraphs?|subclauses?|ayat|apartados?|alineas?|alinéas?|leden|lid|absatz|odsek|ust\.?|comma|bekezdés'
N=r'[1-9][0-9]{0,4}'
H1=re.compile(r'\A[\s\ufeff#]*(?P<type>'+A+r')\s+(?P<n>'+N+r')(?![\w(/-])',re.I)
H2=re.compile(r'(?m)^[ \t]*(?:\((?P<par>'+N+r')\)|(?P<seq>'+N+r')\.)(?=\s)')
RC=re.compile(r'(?<![\w-])(?:(?P<article>'+A+r')|(?P<child>'+C+r'))\s+(?P<open>\()?(?P<n>'+N+r')(?![\w/-])(?(open)\))',re.I)
# Suffix class positive only for literal sub-number/item, negative only unambiguous bare token.
SUF=re.compile(r'[ \t]*(?:\([a-z]\)|\('+N+r'\))',re.I)
def spans(t):
 title=H1.match(t);children=list(H2.finditer(t));layout=[]
 if title:
  yield 'list',title.start('type'),title.end(),dict(unit='article',label=title['n'])
 if children:
  style=bool(children[0]['par']);last=title.end()if title else 0
  for j,h in enumerate(children,1):
   n=h['par']or h['seq'];
   if h.start()<last or style!=bool(h['par'])or str(j)!=n:layout=[];break
   layout.append((h.start(),h.end(),n));last=h.end()
 for a,b,n in layout:yield 'list',a,b,dict(unit='child',label=n)
 for r in RC.finditer(t):
  start,end=r.span();n=r['n'];head=None
  if r['article']:
   unit='article'
   if not title or title.end()>=start or r['article'].casefold()!=title['type'].casefold() or title['n']!=n:continue
   head=title.start('type'),title.end()
  else:
   unit='child'
   for k,(a,b,num)in enumerate(layout):
    if n==num and b<start and (k+1==len(layout)or start<layout[k+1][0]):head=a,b
   if not head:continue
  s=SUF.match(t,end)
  if s:
   if unit=='child'and t[s.end()-2].isdigit():continue
   stop=s.end();adjacent=True
  else:
   if not re.match(r'(?:$|[.,;:]?(?:\s|$))',t[end:])or re.match(r'\s*[(\[°º-]|[.]\d',t[end:]):continue
   stop=end;adjacent=False
  yield 'reference',start,stop,dict(label=n,head=list(head),unit=unit,number_at=r.start('n'),qualified=adjacent)
def read(b):
 t=b.decode();z=rule(t,reader='surface23',scope='same printed labels, optional suffix')
 for role,a,e,v in spans(t):add(z,role,v,a,e,start_byte=len(t[:a].encode()),end_byte=len(t[:e].encode()))
 validate(z);return z
def stream():
 seen=set()
 for p in ['s23.gz']:
  for r in map(json.loads,gzip.open(p)):
   assert set(r)=={'key','text'};b=r['text'].encode();k=H(b);assert k==r['key']and k not in seen;seen.add(k)
   yield read(b)
if __name__=='__main__':
 assert __debug__;results=list(stream());print(len(results),sum(f['role']=='reference'for r in results for f in r['fields']))
 if sys.argv[1:]==['emit']:
  with gzip.GzipFile('surface23.gz','xb',mtime=0)as o:
   for r in results:o.write((json.dumps(r,ensure_ascii=False,separators=(',',':'))+'\n').encode())
 assert results==list(map(json.loads,gzip.open('surface23.gz')))
