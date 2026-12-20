"""Literal inventory and scalar feasibility. Only provenance-preserving span features.
The inventory is per detect act within the pinned unit, not a corpus assertion.
"""
import re,hashlib
from collections import Counter,defaultdict
from kit import engine as E
quotes=re.compile(r"[\"“«‘„「『]")
head=re.compile(r"""(?i)[\"“«‘„「『]([^\"“”’«»‘「」『』\r\n;:]{2,68})[\"”»’“」』][ \t\xa0　]{0,5}(?:[-—–:：][ \t\xa0　]{0,5})?(?:(?:means|shall mean|is defined as|refers to|désigne|signifie|s[’\x27]entend|significa|se entiende|entende-se|designa|bedeutet|bezeichnet|oznacza|означает|si intende|betekent|należy rozumieć|entende-se por|se refiere a)\b|指的是|是指|とは|という。|이란|란 )""")
number=re.compile(r"(?<!\d)[−-]?\d{1,10}(?!\d|[.,]\d)")
compat={"<=":"le","≤":"le","<":"lt",">":"gt",">=":"ge","≥":"ge"}
def fold(t):return " ".join(t.casefold().split())
def tag(x):return hashlib.blake2b(x.encode(),digest_size=12).hexdigest()
def define(s,c,t,F):
 act=c[3]
 for m in head.finditer(t):
  word=fold(m[1]);a,b=m.span(1)
  if not word[0:1].isalpha() or len(word)<2 or not word[-1].isalnum():continue
  key=tag(word);F.append(["D",a,b,key]);s.feature("definition",c)
  if act in s.block:continue
  d=s.defs[act]
  if len(d)>=256 and word not in d:
   del s.defs[act];s.block.add(act);s.skip["many_heads"]+=1;continue
  if word not in d:d[word]=[c,a,b,0,key]
  d[word][3]+=1

def uses(s,act,t):
 s.nrows[act]+=1;words=s.defs[act];u=fold(t);cjk=next(iter(words.values()))[0][2] in E.CJK
 for w,(_,_,_,n,key) in words.items():
  # count until first additional occurrence; exact folded spelling only
  if s.found[act][key]>n or w not in u:continue
  a=u.find(w)
  while a!=-1:
   b=a+len(w)
   if cjk or (not a or not u[a-1].isalnum()) and (b==len(u) or not u[b].isalnum()):
    s.found[act][key]+=1
    if s.found[act][key]>n:break
   a=u.find(w,a+1)

def finish(s):
 for act,words in s.defs.items():
  if act in s.block or s.nrows[act]<2: s.skip["incomplete_or_single"]+=len(words);continue
  for w,(c,a,b,n,key) in words.items():
   count=s.found[act][key]
   if count<n:s.skip["boundary"]+=1;continue
   use=count>n
   if len(w)<4: s.skip["short_head"]+=1;continue
   x=int(key,16);s.q("usage",c,a,b,[3,x]+([x] if use else []),not use,"literal additional occurrence",7 if s.nrows[act]>=5 and n==1 else 4,[n,count,s.nrows[act]])
   s.fcts["U"]+=1;s.stream.write(s.line(["U",c[0],a,b,key,n,count,s.nrows[act]]))

def scan(s,c,t,F):
 if quotes.search(t):s.gates["fbusage"]+=1;define(s,c,t,F)
 if not digit.search(t):return
 p=E.pack(E.loadcode(c[2]));s.gates["fbceil"]+=1;s.gates["fbspan"]+=1
 for m in number.finditer(t):
  a,b=m.span()
  if a>=2 and t[a-1] in ".,/" and t[a-2].isdecimal() or a and t[a-1] in "−-":continue
  u=p.unit.match(t,b,b+45)
  if not u:continue
  unit=u.lastgroup;duration=unit in E.TIME
  if not (duration or unit=="person"):continue
  start=max(a-44,0);pre=p.pre.search(t[start:a]);post=p.post.match(t,u.end(),u.end()+24) if p.post else None
  if pre and post:s.skip["double_marker"]+=1;continue
  marker=pre or post
  if not marker:continue
  kind=marker.lastgroup
  if kind=="sym":kind=compat.get(marker[0].strip())
  if kind not in ("within","le","lt","gt","ge"):continue
  z=int(m[0].replace("−","-"));l=start+pre.start() if pre else a;h=post.end() if post else u.end()
  if not z and m[0][0] in "−-" or "\n" in t[l:h] or l and t[l-1].isdecimal():continue
  F.append(["A",l,h,a,b,z,unit,kind]);s.feature("duration" if duration else "count",c)
  if kind in ("ge","gt"):s.skip["lower_only"]+=1;continue
  # existence of some nonnegative whole unit, not a requirement to wait a positive one
  minimum=int(kind=="lt")
  s.q("span" if duration else "ceil",c,l,h,[7,minimum,z],z<minimum,"nonnegative whole units",6,[a,b,unit,kind])
digit=re.compile(r"\d")
