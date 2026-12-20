"""Named rows. `+` repeats a whole group, `*` repeats a whole row. Types denote normalized units, NOT raw typography."""
from catalogue import T
from logic import require,typecheck
import re,datetime as dt
layouts='''labels label:key+
skipped label:int+
doubled token:word+
omission shorter:word+|parallel:word+
brackets marks:parens
destination promised:key|supplied:key
pinpoint cited:key|available:key+
locator cited:key|witness:key
amendment requested:key|possible:key+
figures words:int|digits:int
calendar written:ymd
weekday date:date|weekday:index
year year:digits
totals total:int|item:int+
direction old:int|new:int
interest opening:int numerator:int denominator:nat periods:nat stated:int
bands first:int last:int|lower:int upper:int+
impossible lower:int upper:int+
feasibility choice:literal+*
clocks event:id base:id maximum:int+
allocation claims:nat|slots:nat
missing instrument:key|register:key+
ended applied:day|start:day end:day
name called:key|accepted:key+
sunset today:day|last:day
extension newstart:day|nextday:day
replacement source:id destination:id|from:id to:id+
parallel first:key|second:key
polarity first:mode|second:mode
ceiling permitted:nat|required:nat
eligibility local:key+|higher:key+
constitutional printed:key|authoritative:key
overlap lower:int upper:int+
duties first:mode|second:mode
precedence rank:int effect:sign+
recursion depends:id on:id+
solutions equation:rhs+
powers subject:key|granted:key+
wages permitted:nat|required:nat
fine permitted:nat|required:nat
fees permitted:nat|required:nat
federal first:key|second:key
implementation domestic:key+|union:key+
minimum domestic:key+|required:key+
eu_date cited:date|registry:date
treaty permitted:nat|required:nat
neither stateA:bit|stateB:bit
both stateA:bit|stateB:bit
treaty_date cited:date|registry:date
body count:nat
record_date heading:date|registry:date'''
L={k:v for k,v in (s.split(' ',1) for s in layouts.splitlines())}
assert set(L)=={k for k in T if T[k]['op'] not in ['record','reader']}

def fmt(k):return [([tuple(p.split(':')) for p in s.rstrip('+*').split()],'+' in s,'*' in s) for s in L[k].split('|')]
def roles(k,sizes):
 out=[];forms=fmt(k)
 require(len(forms)==len(sizes) or forms[0][2] and len(sizes)>0,'wrong row count')
 for i,n in enumerate(sizes):
  group,many,more=forms[min(i,len(forms)-1)]
  require(n and (n==len(group) or many and n%len(group)==0),'need groups of '+str(len(group)))
  out.append(group*(n//len(group)))
 return out

def value(t,s):
 require(type(s)==str and re.fullmatch(r'[^\s;/<>]{1,128}',s) and s.isprintable(),'bad atom')
 if t=='key':require(re.fullmatch(r'[\w.:-]+',s) and s.lower() not in ('none','tbd','unknown','null'),'name the item')
 elif t=='word':require(s.isalpha())
 elif t=='parens':require(set(s)<=set('()'))
 elif t=='mode':require(s in ('must','forbid'))
 elif t=='sign':require(s in ('1','-1'))
 elif t=='bit':require(s in ('0','1'))
 elif t=='rhs' and s in ('T','F'):pass
 elif t=='digits':require(re.fullmatch('[0-9]+',s))
 elif t in ('date','ymd'):
  require(re.fullmatch('[0-9]{4}-[0-9]{2}-[0-9]{2}',s))
  if t=='date':dt.date.fromisoformat(s)
 else:
  require(re.fullmatch('0|-?[1-9][0-9]{0,12}',s),'integer notation')
  if t in ('rhs','literal'):require(int(s)!=0)
  elif t=='index':require(0<=int(s)<=6)
  elif t=='day':dt.date.fromordinal(int(s))
  elif t in ('id','nat'):require(int(s)>=0)
  else:require(t=='int')
 return s

def cast(k,rows):
 shape=roles(k,[len(r) for r in rows]);typecheck(T[k]['op'],rows)
 for fs,r in zip(shape,rows):
  for (_,t),s in zip(fs,r):value(t,s)
 # screen vacuous comparisons, not the target predicates
 if k=='feasibility':require(all(not any(str(-int(x)) in c for x in c) for c in rows),'tautological clause')
 if k=='replacement':require(rows[0][0]!=rows[0][1],'same source and destination')
 if k=='omission':require(len(rows[1]) in (len(rows[0]),len(rows[0])+1),'unrelated lengths')
 if k=='precedence':require(len(rows[0])>=4,'no competing rules')
 if k=='totals':require(len(rows[1])>=2,'only one item')
 if k=='interest':require(int(rows[0][3])>0 and int(rows[0][0])>0,'empty accrual')
 return shape
