"""Bounded, explicit UK original-to-original amendment relationships; never infer a missing edition."""
import re
from collections import defaultdict

def norm(s):return ' '.join(s.casefold().split())
class Titles:
 def __init__(self,items):
  self.dest=defaultdict(set);self.max=0
  for k,title in items:
   t=norm(title).removeprefix('the ');self.dest[t].add(k);self.max=max(self.max,len(t))
 def get(self,s):
  s=norm(s);out=set()
  for m in re.finditer(r'\b(?:regulations|order|rules) (?:19|20)\d\d\b',s):
   for i in range(m.end()-1,max(-1,m.end()-self.max-1),-1):
    if i and (s[i-1].isalnum() or s[i-1] in '-_'):continue
    key=s[i:m.end()]
    if key in self.dest:out.update(self.dest[key])
  return out
quiet=r'[^“”"\n]{2,150}'
unit=r'(regulation|article|rule)\s+(\d{1,4}[a-z]?)(?:\s*\(\d{1,3}\)(?:\([a-z]\))?)?'
# The act name may contain parenthesised territory. No crossing into a later instruction.
qual=r'(?:\s+of\s+(?:the\s+)?(?!(?:article|regulation|rule|section)\b)[^.,;“”"\n]{2,160}?\s+(?:Regulations|Order|Rules)\s+(?:19|20)\d\d(?:\(\d+\))?)?'
repl=re.compile(r'(?i)\bin\s+'+unit+qual+r'\s*,?\s*for\s+(?:the words?\s+)?[“"]('+quiet+r')[”"]\s*,?\s*substitute\s+(?:the words?\s+)?[“"]('+quiet+r')[”"]')
modify=re.compile(r'(?i)\bafter\s+'+unit+r'\s*,?\s*insert\s+(?:the\s+)?(?:following\s+)?(?:new\s+)?(?:\1\s*)?[:—–-]?\s*[“"]\s*(\d{1,4}[a-z])(?:[.\s—–-])')
def ops(s):
 for m in repl.finditer(s):
  t,n,x,y=map(norm,m.groups())
  if x==y or not re.search('[a-z]',x) or len(x)<4:continue
  yield t,n,x,y,m.span()
def add(s):
 for m in modify.finditer(s):
  t,n,h=map(norm,m.groups())
  if n+'a'==h:yield t,n,h
def state(x,y,s):
 s=norm(s);a,b=[len(re.findall(r'(?<!\w)'+re.escape(z)+r'(?!\w)',s)) for z in [x,y]]
 return 'both' if a and b else 'repeated' if max(a,b)>1 else 'old' if a else 'new' if b else 'missing'
def adjacent(t,n,h,s):
 if not n.isdecimal():return False
 s=norm(s)
 for m in re.finditer(r'\b'+t+r's\s+(\d{1,4}[a-z]?(?:(?: *, *|,? (?:and|or) )\d{1,4}[a-z]?){1,15})(?!\w)',s):
  nums=re.findall(r'\d+[a-z]?',m[1]);p=str(int(n)+1)
  if h not in nums and n in nums and p in nums and nums.index(n)+1==nums.index(p) and len(set(nums))==len(nums):return True
 return False
