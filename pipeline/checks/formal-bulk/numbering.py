"""Strict within-provision, line-anchored numeric children, no free joins."""
import gzip,re,json,collections as C
from rules import h

def register(r):
 r.reg('fbseq','Adjacent numeric designation',1,'*','tree Lean','One duplicate or one single jump within an uninterrupted numeric sibling run')
# One alphabet. Explicit opener/terminator must agree. No alpha-order, Roman or branch assumptions.
lab=re.compile(r'(?m)^([ \t]{0,15})(\(?)([1-9][0-9]{0,2})([.)])([ \t]{1,6})(?=[^\W\d_])')
noise=re.compile(r'(?i)[\f|“”«»„"…\uFFFD]|\.{3}|\b(?:amend\w*|inserted|substitut\w*|repeal\w*|reserved|revoke\w*|omitted|section|schedule|page|abrog\w*|modifi\w*|dodaje|brzmieni\w*|uchyl\w*|zmian\w*|strona|załącznik|table\w*|chap\w*|annex\w*|art\.?|anexo|revog\w*|derog\w*|gestrichen|aufgehoben)\b|§|[\r\n][ \t]*\d+[ \t]*[\r\n]')
def extract(t):
 if t.count('\n')<3 or len(t)>60000 or (')' not in t and '.' not in t):return
 matches=list(lab.finditer(t))
 if not 4<=len(matches)<=80:return
 a=matches[0];style=a[1],a[2],a[4]
 if a[3]!='1' or a[2] and a[4]!=')' or any((m[1],m[2],m[4])!=style for m in matches):return
 ns=[int(m[3]) for m in matches];ends=[m.start() for m in matches[1:]]+[len(t)]
 if any(not 10<=j-m.end()<=1300 for m,j in zip(matches,ends)):return
 if noise.search(t):return
 # One item per physical line, no wrapped hidden labels/page splits. Require distinct bodies.
 bodies=[t[m.end():j].strip() for m,j in zip(matches,ends)]
 if any('\n' in b for b in bodies) or len(set(bodies))!=len(ns):return
 defects=[j for j,(x,y) in enumerate(zip(ns,ns[1:])) if y!=x+1]
 if defects:
  if len(defects)!=1:return
  i=defects[0];x,y=ns[i:i+2]
  if not 1<=i<=len(ns)-3 or y-x not in [0,2]:return
  if y>x and re.search(r'(?<!\d)'+str(x+1)+r'(?!\d)',t):return
  if len(bodies[i])<15 or len(bodies[i+1])<15:return
  if bodies[i][:15]==bodies[i+1][:15]:return
  if not all(b[-1] in ';,:.；' for b in bodies[:-1]):return
 # Reconstruct the physical tokens independently at offsets, not just parser ordinals.
 raw=[t[m.start():m.end()].strip() for m in matches]
 assert raw==[a[2]+str(v)+a[4] for v in ns]
 yield [m.start() for m in matches],ns,a[2]+a[4],bool(defects)
class Session:
 files=['labels.gz']
 def __init__(self,p,x):
  self.log=gzip.open(p/self.files[0],'wt',compresslevel=2);self.hits=[];self.n=C.Counter();self.count=0
 def add(self,key,k,l,a,i,t,url):
  for starts,ns,style,bad in extract(t):
   self.n[l]+=1;self.count+=len(ns);row=[key.hex(),k,l,a,i,starts,ns,style,bad]
   self.log.write(json.dumps(row,ensure_ascii=False,separators=(',',':'))+'\n')
   if bad:
    # No body text leaves the checker. raw held index, codepoint offsets
    end=starts[-1]+len(t[starts[-1]:].split()[0])+len(t[starts[-1]:])-len(t[starts[-1]:].lstrip())
    self.hits.append(h('fbseq',starts[0],end,'repeat' if len(set(ns))<len(ns) else 'skip',ns,7+int(style=='()')+int(len(ns)>=7),fp=key.hex(),level=k,lang=l,act=a,prov=i,words=style,url=url))
 def finish(self):self.log.close();return self.hits
 def stats(self):return dict(scored=self.n,rows=self.count)
