"""Capacity versus attendance for an initial meeting under a full-appointments
reading. Deliberately *not* claims that appointments are required to be filled,
that co-options never count, or that a later meeting is subject to the same floor.
Linear terms permit quota arithmetic without rounding away fractional people.
"""
from ir import *
# Called only from prose. Pass rx and number lexicon via explicit import.
import prose as L
import bounds
B,N,num,rx=L.B,L.N,L.num,L.rx
role='hold quorate meeting'
chair=r'(?:chair(?:person|man|woman)?|president)'
body=r'(?:commission|authority|board|institute|council|committee|tribunal|agency|corporation|senate|assembly)'
introduce=rx(r'\bthe ('+body+r') (?:is to |shall |must |will |is )?(?:consists? of|be composed of|be constituted (?:by|of)|comprises?(?: of)?|composed of)\b')
item=rx(r'\(([a-z])\)\s*')
nominal=rx(r'(?P<q>not more than |not less than |at least |not fewer than |up to )?(?P<how>'+N+r'|an?|the) (?P<rest>[a-z-].*)')
inline=rx(r'(?:a |the )'+chair+r'(?: of (?:the )?\w+)? and (?:a |the )?(?:vice[- ]'+chair+r' and )?(?:not more than |not less than |at least |up to )?('+N+r') (?:other )?(?:members|persons)\b')
# Avoid treating (1) (a) under a later subheading as the list.
# Reject bodies inside an object or modifier: “committee for appointments to the Board”.
def head(t,i):
 return not re.search(r"\b(?:to|for|by|with|in|of|from|between|on|and|or|than|which|through)\s+$",t[max(i-25,0):i],re.I)

def roster(x,m):
 if not head(x.t,m.start()):return
 t=x.t;s=m.end();a=t[s:s+3500];ls=list(item.finditer(a));sub=norm(m[1]);rows=[]
 def people(k):return Var(sub,k,'people',frame='meeting')
 u=people('sitting members')
 r=inline.match(a.lstrip())
 if r:
  k=norm(r[0]);v=1+int('vice' in k)+num(r[1]);op='<=' if 'more than' in k or 'up to' in k else '>=' if 'less than' in k or 'at least' in k else '='
  end=s+len(a)-len(a.lstrip())+r.end()
  if bounds.overshoot(t[end:]) or re.match(' (?:and|or) ',t[end:],re.I):return
  e=x.p.atom(x.p.span(x.c,m.start(),end),'number',u,op,v)
  x.add(m.start(),end,sub,role,'must',True,effect=e,frame='meeting');return
 if not ls or ls[0][1]!='a' or ls[0].start()>180 or re.search(r'\.|\(\d|\b(?:other|and|plus|'+chair+r')\b',a[:ls[0].start()],re.I):return
 # Don't sum over a declared cardinality. Lettered slots may themselves
 # contain lists of titles (plural or conjunctive offices) or entire bodies.
 if re.search(r'\b'+N+r' members\b',a[:ls[0].start()],re.I):return
 k=0;top=0
 for part in ls:
  if part[1]!=chr(97+k):break
  k+=1
 if k<2:return
 for n,part in enumerate(ls[:k]):
  i=part.end();j=ls[n+1].start() if n+1<k else len(a);seg=a[i:j].rstrip()
  stop=re.search(r'\.(?: |$)|\(\s*\d',seg)
  if n+1<k:
   if stop:return
  else:
   if stop:seg=seg[:stop.start()]
   elif j<len(t)-s:return
   if re.search(r';|\([a-z]\)',seg.rstrip(';')):return
   if n>1 and not re.search(r'\band\s*$',a[:part.start()],re.I):return
  # No silently omitted insertions (aa), (ba), (a1); reject nesting too.
  if re.search(r'\(\s*[a-z0-9]{1,5}\s*\)|;\s*(?!and\b)[a-z0-9]',seg,re.I):return
  if re.search(r'\b(?:each|any number|and (?:an? |the )?(?:'+N+r'|other|such)|all|one or more|such other|following|additional|plus)\b',seg,re.I) or '(' in seg and re.search(r'\([ivx]+\)',seg):return
  z=nominal.fullmatch(seg)
  if not z:return
  if z['how'].lower() in ('the','a','an') and re.search(r'\b(?:and the|staff of|membership of)\b|^(?:the|a|an) (?!.*\bof\b).{0,65}\b(?:committee|board|authority|council|staff|commission|department)\s*(?:;|,)?\s*(?:and)?$',seg,re.I):return
  if z['how'].lower()=='the' and re.search(r'\b(?:members|directors|commissioners|managers|representatives|persons|chairmen|heads|principals|officers)\b',z['rest'].split(' ')[0],re.I):return
  op='=' if not z['q'] else '<=' if 'more' in z['q'].lower() or 'up to' in z['q'].lower() else '>='
  q=1 if z['how'].lower() in ('a','an','the') else num(z['how']);top+=q
  extra=bounds.parse(z['rest'])
  if extra is False or extra and op!='>=':return
  source=x.p.span(x.c,s+part.start(),s+i+len(seg));v=people('seats in item '+part[1]);rows.append((source,op,q,v));end=s+i+len(seg)
  if extra:rows.append((source,'<=',num(extra[1]),v))
 e=[x.p.atom(src,'number',v,op,q) for src,op,q,v in rows]
 e.append(x.p.atom(x.p.span(x.c,m.start(),end),'sum',u,'=',Linear(tuple(dict.fromkeys((1,v)for _,_,_,v in rows)))))
 x.add(m.start(),end,sub,role,'must',True,effect=AND(*e),frame='meeting')
org=r'(?:of |at |for )(?:(?:the conduct of (?:the )?business (?:at |of ))?(?:(?:a |the |any |all |every )?meetings? of )?)the ('+body+r')\b'
qhead=rx(r'\bquorum '+org+r' (?:shall be |must be |is |shall comprise |shall consist of |shall not be less than |will be |is to be )')
frac=r'(?:(?:one|two|a|three)[ -])?(?:thirds?|quarters?|half)|(?:a |the |simple )?majority'
qnum=r'(?:at least |not less than |no less than )?(?:(?:the |a )?'+chair+r' and )?('+frac+'|'+N+r')\b'
level=rx(qnum)
form=r'(?:present )?(?:shall |must |will )?(?:form|constitute|be|forms|constitutes) (?:a |the )?quorum\b'
pre=rx(r'\b'+qnum+r'(?: of all| of the| of)? (?:other )?members of the ('+body+r') '+form)
pre2=rx(r'\b'+qnum+r'(?: of all| of the| of)? (?:other )?members '+form+' '+org)
post=rx(r'\bquorum (?:for |at )?(?:(?:a |any |the )?meetings? )?(?:shall |must |will |is to |is )(?:be |consist of |comprise )?'+qnum+r' members of the ('+body+r')\b')

def attendance(x):
 t=x.t
 def add(sub,raw,i,j):
  sub=norm(sub);h=norm(raw);words=t[i:j];src=x.p.span(x.c,i,j);suffix=norm(t[j:j+65])
  if re.search(r'(?:^|\s)(?:non[- ]?voting|voting)\b',suffix) or re.search('(?:not |no |less than |exceeding |at most |more than |other |of |or |and )$',t[max(0,i-20):i],re.I) and not re.match('quorum',words,re.I):return
  v=Var(sub,'members present','people',frame='meeting');u=Var(sub,'sitting members','people',frame='meeting');xs=[]
  if re.fullmatch(frac,h):
   if 'half' in h:d=2
   elif 'third' in h:d=3
   elif 'quarter' in h:d=4
   else:d=2
   n=2 if 'two' in h else 3 if 'three' in h else 1
   # v >= n*u - (d-1)*v. Integer headcount rounds upward; majority strict.
   xs.append(x.p.atom(src,'ratio',v,'>' if 'majority' in h else '>=',Linear(((n,u),(1-d,v)))))
  else:
   if re.search(r'^(?:one|two|three|four|five|six|seven|eight|nine|[,.]\d)',suffix):return
   plus=bool(re.search(chair+r' and',words,re.I))
   xs.append(x.p.atom(src,'number',v,'>=',num(h)+int(plus)))
   if plus:
    yes=Var(sub,'chair present',frame='meeting');xs.append(x.p.atom(src,'status',yes))
  subset=x.p.atom(src,'subset',v,'<=',u);x.p.bg.append((src.label()+' present subset',subset,[x.unknown()]))
  x.add(i,j,sub,role,'must',True,effect=AND(*xs),frame='meeting')
 pos=[]
 for m in qhead.finditer(t):
  z=level.match(t,m.end())
  if not z:continue
  # Reject a partial read of a qualifier.
  if isinstance(z[1],str) and re.match(r' of (?:which|whom|the (?:voting|appointed|elected))| (?:percent|per cent|more|other than)|%|[- ](?:half|third|quarter)',t[z.end():],re.I):continue
  add(m[1],z[1],m.start(),z.end());pos.append((m.start(),z.end()))
 for pat in [pre,pre2,post]:
  for m in pat.finditer(t):
   if any(i<m.end() and j>m.start() for i,j in pos):continue
   add(m[2],m[1],*m.span());pos.append(m.span())
