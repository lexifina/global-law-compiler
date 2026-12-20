"""Lexical and table checks. A missing path is not evidence of missing law."""
import re,hashlib,json
from collections import defaultdict,Counter
from functools import lru_cache
from kit import engine as E
import graph
letters=re.compile(r'(?iu)(?<!\w)([^\W\d_]{2,32})[ \t\u00a0]{1,6}(?=[^\W\d_]{2,32}(?!\w))')
# Test both agreeing and differing token pairs, sample full clauses only for repeated pairs.
double=re.compile(r'(?iu)(?<!\w)([^\W\d_]{2,32})[ \t\u00a0]{1,6}(\1)(?!\w)')
exempt=set('had that ha de la en le les des du da di a to do was as for so very by on que un el es et dan il oder die der sie in im is an und mit zu za na ni no ko al del es sa na o'.split())
q=re.compile(r'''["“‘«„「『]([^\n\r;:："“”‘’«»„「」『』]{2,70})["”’»“」』]''')
openers=re.compile(r'''["“‘«„「『]''')
intro=re.compile(r'(?i)^\s*(?:[-–—:：]\s*)?(?:(?:means|shall mean|denotes|is defined as|is to be construed as|refers to|désigne|signifie|s[’\x27]entend|significa|se entiende|entende-se|designa|bedeutet|bezeichnet|oznacza|означает|si intende|betekent|należy rozumieć|se refiere a)\b|指的是|是指|とは|という。|이란|란 )')
use=re.compile(r'(?i)^\s*,?\s*(?:as defined (?:in|by) this (?:Act|Ordinance|Regulation|section)|has the meaning (?:given|assigned) (?:to it )?(?:in|by) this (?:Act|section)|as defined (?:above|below|herein)|tel que défini ci-dessus|como se define (?:anteriormente|en esta [Ll]ey))\b')
digit=re.compile(r'\d');num=re.compile(r'(?<![\w/])([−-]?\d{1,10})(?!\d|[.,]\d)')
units=re.compile(r'(?i)\s*(kg|mm|km|ha|cm|m²|m³|km/h|kwh|mg|kw|kg/m²|tonnes?|metres?|litres?|kilograms?)\b')
ops={'<=':'le','<':'lt','>':'gt','>=':'ge','≤':'le','≥':'ge'}
child=re.compile(r'(?m)^(?:[ \t\u00a0]{0,12})(?:\(([1-9][0-9]{0,2}|[a-z])\)|([1-9][0-9]{0,2}|[a-z])[.)])(?=[ \t\u00a0]+\S)')
head=re.compile(r'(?i)(art|sec|par):([a-z]?\d{1,7}(?:[.-]\d{1,6}){0,3}[a-z]?)')
rootlabel=re.compile(r'(?i)[a-z]?\d{1,7}(?:[.-]\d{1,6}){0,3}[a-z]?')
def ordn(v):return int(v) if v.isdecimal() else ord(v)-96
@lru_cache(120000)
def headkey(p):
 m=head.fullmatch(p);return m[2].lower() if m else None
@lru_cache(50000)
def children(t):
 d=defaultdict(list)
 for m in child.finditer(t):
  v=m[1] or m[2];ds=d[(v.isdecimal(),bool(m[1]),m[0][-1])];ds.append((v,m.start(),m.end()))
 return [g for g in d.values() if len(g)>=2]
matchpair=re.compile(r'(?iu)(?<!\w)(([^\W\d_])[^\W\d_]{1,31})[ \t\u00a0]{1,6}(\2[^\W\d_]{1,31})(?!\w)')
def code(w):return int.from_bytes(w.casefold().encode(),'big')
def joins(s,c,t,F):
 if len(t)>60000:s.skip['lex_length']+=1;return
 s.gates['fbrepeat']+=1
 for m in matchpair.finditer(t):
  if len(m[1])<4 or len(m[1])!=len(m[3]) or m[1].casefold() in exempt or m[1].isupper() or m[3].isupper():continue
  x,y=map(code,(m[1],m[3]));bad=x==y
  if bad and (m.start()<5 or m[1]!=m[3] or '\t' in m[0] or not m[1].islower() or m.start(3)-m.end(1)!=1):s.skip['repeat_layout']+=1;continue
  # Exclude table cells and marginal labels. No operand text stored, only hashes.
  if '|' in t[max(0,m.start()-32):m.end()+32]:continue
  h,j=[int(graph.token(w.casefold()),16) for w in (m[1],m[3])];assert (h==j)==bad
  F.append(['P',*m.span(),h,j]);s.q('repeat',c,*m.span(),[4,h,j],bad,'two adjacent tokens',min(9,len(m[1])),[m.end(1),m.start(3)])
 if not digit.search(t):return
 p=E.pack(E.loadcode(c[2]));s.gates['fbtick']+=1;s.gates['fbscalar']+=1
 for m in num.finditer(t):
  a,b=m.span();u=p.unit.match(t,b,b+37) or units.match(t,b,b+37)
  if not u:continue
  unit=u.lastgroup or u[1].lower();duration=unit in E.TIME
  if unit in ('symbol','percent','currency'):continue
  z=int(m[1].replace('−','-'));base=max(0,a-46);pre=p.pre.search(t[base:a]);hi=u.end();post=p.post.match(t,hi,hi+25) if p.post else None
  if pre and post:continue
  op=pre or post;kind=op.lastgroup if op else None
  if kind=='sym':kind=ops.get(op[0].strip())
  if a and (t[a-1] in '−-–' or a>1 and t[a-1] in '.,/ ' and t[a-2].isdecimal()):continue
  if not duration and kind not in ('ge','gt','le','lt','within'):continue
  if kind in ('ge','gt','from','to') or kind=='before':continue
  if z<=0 and (m[1][0]=='-' or not kind or not z and m[1][0]=='−'):continue
  l=base+pre.start() if pre else a;r=post.end() if post else hi
  if '\n' in t[l:r] or (l and t[l-1].isdecimal()):continue
  # A reported magnitude must be nonnegative. A strict upper bound also excludes zero at 0.
  lo=int(kind=='lt');bad=z<lo
  F.append(['T' if duration else 'S',l,r,a,b,unit,kind,z]);s.q('tick' if duration else 'scalar',c,l,r,[7,lo,z],bad,'magnitude or nonnegative upper domain',7,[a,b,unit,kind])

class Sites:
 def __init__(self,x,src):
  self.index=graph.Index(x,src);self.by={};self.gloss=defaultdict(set);self.need=[]
 def add(self,s,c,t,path,F):
  if self.index.q:
   v=self.index.remember(c,t,path)
   if path and len(path)==1 and isinstance(path[0],str) and (x:=headkey(path[0])):
    k=(c[3],x);self.by[k]=v if k not in self.by else 0
  if openers.search(t):
   s.gates['fblexicon']+=1;p=E.pack(E.loadcode(c[2]))
   for m in q.finditer(t):
    w=E.FOLD(m[1]);a,b=m.span(1)
    if len(w)<3 or not w[0].isalpha() or not w[-1].isalnum():continue
    tag=graph.token(w);v=int(tag,16);u=t[m.end():m.end()+90]
    if intro.match(u) or p.markers['definition'].match(u.lstrip()):
     self.gloss[c[3]].add(v);F.append(['H',a,b,tag])
    elif use.match(u):self.need.append((c,a,b,v));F.append(['G',a,b,tag])
  joins(s,c,t,F)
 def read(self,s):
  for c,a,b,v in self.need:
   g=self.gloss[c[3]];bad=v not in g
   if len(g)>250:s.skip['large_glossary']+=1;continue
   s.q('lexicon',c,a,b,[3,v,*sorted(g)],bad,'exact quoted head in projected act',5,[len(g)])
  if not self.index.q:return
  idx=self.index;ids=idx.ids;vs=idx.v;fc=s.fcts;skip=s.skip;seen=set();last=None
  for i,a,b,raw,act,j,path,r,grammar in graph.joined(idx.q,ids):
   fc['import']+=1
   if not path or len(path)>8 or not path[0] or not a or a<0 or not b or not raw or r not in ('self','resolved','not_found_in_act'):continue
   if not (u:=ids.get(i)):continue
   c,t=vs[u];act=act or (c[3] if r=='self' else None)
   if not act:continue
   if t[a:b]!=raw:
    skip['citation_span']+=1;s.faults.write(json.dumps([c[0],'citation_span',a,b])+'\n');continue
   if not (w:=self.by.get((act,path[0].lower()))):skip['no_unique_head']+=1;continue
   dest,body=vs[w]
   if j and ids.get(j) and ids[j]!=w:skip['resolver_conflict']+=1;continue
   if str(path[0]).casefold() not in E.FOLD(raw).replace(' ',''):skip['nonliteral_root']+=1;continue
   if last!=u:seen.clear();last=u
   if (a,b,w) in seen:continue
   seen.add((a,b,w));s.gates['fblocus']+=1
   # The head must not be a standalone deletion marker. Nested matches are separate events.
   bad=w in idx.deleted;op=[4,w]+([w] if bad else []);childInfo=None
   if not bad and len(path)>1 and path[1] and re.fullmatch('[1-9][0-9]{0,2}|[a-z]',path[1]) and len(body)<60000:
    v=path[1];ds=[g for g in children(body) if g[0][0].isdecimal()==v.isdecimal()];x=ordn(v)
    if len(ds)==1 and v in raw and len(ds[0])<=120:
     ns=[ordn(z[0]) for z in ds[0]]
     if ns[0]==1 and ns==sorted(set(ns)) and x<=ns[-1] and (x in ns or len(path)==2 and x-1 in ns and x+1 in ns and len(ns)>=5 and ns[-1]==len(ns)+1):
      bad=x not in ns;op=[3,x,*ns];childInfo=[v,[list(z[1:]) for z in ds[0]]];fc['child']+=1
   fc['head']+=1;s.q('locus',c,a,b,op,bad,'unique held head or listed child',8 if childInfo else 6,[dest[0],w,path[0],childInfo,r])
   s.stream.write(json.dumps([c[0],'J',a,b,dest[0],path[0],childInfo[0] if childInfo else None,r,len(path),bad],separators=(',',':'))+'\n')
  children.cache_clear()
