"""Literal only: local subline numbers and leading unit titles, no inference of a relationship.
Isolated whole-document input; cross-check after previous rounds. No reading of receipts here."""
import re
from surface23 import rule,add,validate,H,gzip,json,sys
D=r'[1-9][0-9]{0,4}'
U=r'art(?:icles?|ículos?|igos?|icol[oi]|ikels?|ículos?|iculo|\.?)|sections?|sec\.?|regulations?|rules?|pasal|čl\.?|чл\.?|điều|§'
L=r'sub-?(?:regulations?|sections?|rules?|paragraphs?|clauses?|article)|paragraphes?|paragraphs?|apartados?|alineas?|alíneas?|alinéas?|alin\.?|absatz|abs\.?|l[i]d|leden|uste?\.?|odsek|ods\.?|comma|ayat|khoản|ал\.?|al\.?|bekezdés'
SP=r'[^\S\n]'
DOT=r'(?:(?:\.)?[°º])?'
# Confine untyped heads to document start (optionally after one title) with leading layout marker.
TITLE=re.compile(r'\A[\s\ufeff#]*(?P<u>'+U+r')'+SP+r'*(?P<n>'+D+r')'+DOT+r'(?=\s|\.(?![\d/])|:|$|\[\^)',re.I)
BARE=re.compile(r'\A[\s\ufeff]*(?:#+'+SP+r'+|(?:#+'+SP+r'+)?[^\n\d]{1,120}\n\s*)?(?P<n>'+D+r')(?P<mark>\.?(?=\s)|\.(?=[—(]))')
SUB=re.compile(r'(?m)^'+SP+r'*(?P<h>\((?P<x>'+D+r')\)|(?P<y>'+D+r')\.|(?P<z>'+D+r')°)(?=\s)')
INLINE=re.compile(r'[^\S\n]*(?:[—–-][^\S\n]*)?(?P<h>\((?P<x>'+D+r')\))(?=\s)')
REF=re.compile(r'(?<![\w-])(?:(?P<u>'+U+r')|(?P<l>'+L+r'))(?:(?<=\.)|(?<=§)|'+SP+r')'+SP+r'*(?P<o>\()?(?P<n>'+D+r')'+DOT+r'(?(o)\))',re.I)
QUAL=re.compile(SP+r'*\((?:(?P<k>'+D+r')|[a-z])\)',re.I)
END=re.compile(r'(?:\s|$|[,.:;](?!\w)|[’”»]|\)(?!\w))')
JOIN=re.compile(r'\s*(?:[(\[°º/-]|\.\d)')
def norm(u):
 u=u.casefold().rstrip('.')
 if u.startswith('art'):return 'art'
 if u in ('§','sec','section','sections'):return 'section'
 return u.removesuffix('s')
def heads(t):
 h=TITLE.match(t);parent=None
 if h:parent=(h.start('u'),h.end(),h['n'],norm(h['u']))
 else:
  h=BARE.match(t)
  if h and (h['mark'] or '#'in h[0] or '\n'in h[0]):parent=(h.start('n'),h.end(),h['n'],'numbered')
 subs=[];m=list(SUB.finditer(t))
 if parent:
  if m and m[0].start('h')<parent[1]:m=m[1:]
  j=INLINE.match(t,parent[1])
  if j:m.insert(0,j)
 seq=None
 for j,f in enumerate(m,1):
  k=next(p for p in ['x','y','z'] if f[p]);n=f[k]
  if (seq and k!=seq)or int(n)!=j:subs=[];break
  seq=k;subs.append((*f.span('h'),n,k))
 return parent,subs
def spans(t):
 h,m=heads(t)
 if h:yield 'list',h[0],h[1],dict(unit='article',label=h[2])
 for a,b,n,k in m:yield 'list',a,b,dict(unit='child',label=n)
 for r in REF.finditer(t):
  i,j=r.span();n=r['n'];s=QUAL.match(t,j)
  if s:
   if r['l']and s['k']:continue
   j=s.end()
  elif JOIN.match(t,j) or not END.match(t,j):continue
  if r['l']:
   unit='child';where=int(n)-1
   if not where<len(m)or m[where][1]>=i or where+1<len(m) and m[where+1][0]<=i:continue
   p=m[where]
  else:
   unit='article'
   if not h or n!=h[2]or h[1]>=i:continue
   if h[3]=='numbered':
    if norm(r['u'])not in ['section','rule','regulation','art']:continue
   elif h[3]!=norm(r['u']):continue
   p=h
  yield 'reference',i,j,dict(label=n,head=list(p[:2]),unit=unit,number_at=r.start('n'),qualified=bool(s),style=p[3])
def read(b):
 t=b.decode();z=rule(t,reader='surface28',scope='same printed labels, optional suffix')
 for role,a,e,v in spans(t):add(z,role,v,a,e,start_byte=len(t[:a].encode()),end_byte=len(t[:e].encode()))
 validate(z);return z
def stream():
 seen=set()
 for p in ['s28.gz']:
  for r in map(json.loads,gzip.open(p)):
   assert set(r)=={'key','text'};b=r['text'].encode();k=H(b);assert k==r['key']and k not in seen;seen.add(k)
   yield read(b)
if __name__=='__main__':
 assert __debug__;results=list(stream());print(len(results),sum(f['role']=='reference'for r in results for f in r['fields']))
 if sys.argv[1:]==['emit']:
  with gzip.GzipFile('surface28.gz','xb',mtime=0)as o:
   for r in results:o.write((json.dumps(r,ensure_ascii=False,separators=(',',':'))+'\n').encode())
 assert results==list(map(json.loads,gzip.open('surface28.gz')))
