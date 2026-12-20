"""Development: explicit local qualifiers only. Test visible labels, not applicability or legal status."""
from collections import Counter,defaultdict
from functools import lru_cache
import re,graph,json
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
# References without a local deictic cue are not guessed. Use a full word boundary on both sides.
num=r'([1-9][0-9]{0,6})';tail=r'(?![\w-])';local={
 'en':r'\b(section|regulation|article)\s+'+num+r'\s+of\s+this\s+(?:act|code|ordinance|instrument|order|regulation|law)',
 'pt':r'\b(art(?:igo|\.)?)\s*'+num+r'\.?[º°]?\s+(?:d[ae](?:sta|ste)|d[ao]\s+presente)\s+(?:lei|regulamento|código|decreto|portaria|diploma|resolução)',
 'es':r'\b(art(?:ículo|\.)?)\s*'+num+r'\.?[º°]?\s+(?:de\s+(?:la\s+presente|est[ae])|del\s+presente)\s+(?:ley|código|reglamento|decreto|orden)',
 'fr':r'\b(article)\s+'+num+r'\s+(?:du\s+présent|de\s+la\s+présente)\s+(?:loi|décret|arrêté|code|ordonnance|règlement)',
 'pl':r'\b(art\.)\s*'+num+r'\s+niniejsze(?:j|go)\s+(?:ustawy|rozporządzenia|uchwały)'}
local={k:re.compile('(?i)'+p+tail) for k,p in local.items()}
internal=re.compile(r'(?i)\b(subsection|paragraph|subparagraph|clause|subregulation)\s*\(([1-9][0-9]{0,2}|(?-i:[a-z]))\)\s+of\s+this\s+(section|article|regulation)\b')
key=re.compile(r'(art|sec|reg):([1-9][0-9]{0,6})')
# Exclude text reporting editorial replacements and explicit cross-document incorporation.
edit=re.compile(r'(?i)\b(?:substitut\w*|omit\w*|insert\w*|amend\w*|renumber\w*|repeal\w*|supprim\w*|remplac\w*|abrog\w*|modifi\w*|alterad\w*|redação|revog\w*|derog\w*|wezwanie|brzmieni\w*)\b')
def typ(n):return 'sec' if n.lower()=='section' else 'reg' if n.lower()=='regulation' else 'art'
def interior(ns,x):
 # A single internal skipped label with both neighbours; endpoints cannot trigger.
 return len(ns)>=5 and ns[-1]-ns[0]==len(ns) and x-1 in ns and x+1 in ns
class Sites:
 def __init__(self,x,src):
  self.heads=defaultdict(dict);self.all=Counter();self.need=[];self.used=Counter()
 def add(self,s,c,t,path,F):
  fp,_,l,act,i,_=c
  if l not in local:return
  self.all[i]+=1
  h=key.fullmatch(path[0]) if path and len(path)==1 and isinstance(path[0],str) else None
  if h:
   v=int(h[2]);heads=self.heads[act,l,h[1]];heads[v]=None if v in heads or not i or len(t)<100 and graph.dead.fullmatch(t) else (fp,i)
  if not i or not h or len(t)>60000:return
  if l=='en' and 'this' in t.lower() and '(' in t:
   for m in internal.finditer(t):
    if typ(m[3])!=h[1]:continue
    s.gates['fbinside']+=1;v=m[2];num=v.isdecimal();x=ordn(v);a,b=m.span()
    F.append(['C',a,b,x,num]);self.need.append((c,'inside',a,b,x,t,h[1],int(h[2]),num))
  for m in local[l].finditer(t):
   ty=typ(m[1]);x=int(m[2]);a,b=m.span();s.gates['fbhome']+=1
   F.append(['A',a,b,x,ty]);self.need.append((c,'home',a,b,x,t,ty,int(h[2]),h[1]))
 def read(self,s):
  for c,f,a,b,x,t,ty,orig,aux in self.need:
   fp,_,l,act,i,_=c;kind=ty if f=='inside' else aux;g=self.heads[act,l,kind]
   if self.all[i]!=1 or g.get(orig)!=(fp,i):s.skip['ambiguous_source']+=1;continue
   if edit.search(t):s.skip['editorial']+=1;continue
   if f=='inside':
    ds=[d for d in children(t) if d[0][0].isdecimal()==aux]
    if len(ds)!=1 or len(ds[0])>120:s.skip['no_single_list']+=1;continue
    ns=[ordn(z[0]) for z in ds[0]]
    if ns[0]!=1 or ns!=sorted(set(ns)):s.skip['list_order']+=1;continue
    witness=[ty,aux,[[i,j] for _,i,j in ds[0]]]
   else:
    # Require same head-level root shape (no single-title guesses in composite acts).
    if ty!=kind or x==orig:s.skip['different_level_or_same']+=1;continue
    # Window membership is equivalent for x. A present but unusable x never counts as a gap.
    ns=[v for v in range(max(1,x-6),x+7) if g.get(v) and self.all[g[v][1]]==1]
    if x in g and x not in ns:s.skip['duplicate_or_marker']+=1;continue
    witness=[ty,orig,[g[v][0] for v in ns]]
   bad=x not in ns
   if bad and not interior(ns,x):s.skip['unsupported_miss']+=1;continue
   op=[3,x,*ns];s.q(f,c,a,b,op,bad,'explicit local pointer within visible labels',7,witness)
   s.fcts['operand']+=1;s.stream.write(json.dumps([fp,'Q',f,l,a,b,x,bad,witness[2][ns.index(x)] if not bad else None],separators=(',',':'))+'\n')
  children.cache_clear()
