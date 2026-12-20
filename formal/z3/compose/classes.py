"""Membership on a common referent. Bind a genus only in an explicit definition;
use once at a qualified/restricted occurrence elsewhere. Projections remain open.
No UNA or disjointness from differences of names. No global converse from 'means'
when its tail is only partly read. No inventions about legislative priority.
"""
from ir import *
import scope
from prose import rx,dfn,norm,stop
ignore=rx(r'\b(?:or|and|any|may|shall|be|on|in|of|for|with|to|only|before|after|repealed|old|prior|from|existing|former|proposed|current|past|substituted|includes?|new|act|person|appointed|prescribed|specified|section|regulation|previous|last|means|as|this|said|every|other|it|that|first|where|either|at|effective|there|above|same|all|with|if|has|upon|such|any|no|not|previously)\b')
extra=rx(r'\b(?:or|but|except|includes?|excluding|instead|other than|whether|unless|before|former|used to be|previous|prior|subsequent|previously|repealed|once|was|ceases|deemed|at any time|after|in relation to|in respect of|may be|as defined in|has been|formerly|when|at the time|immediately|shall be|purpose[s]? of|outside)\b|—|\s-\s|:')
lead=rx(r'^(?:who |that |which )?(?:is (?:not )?(?:an? |the )?|(?:registered|appointed|issued|established|authorised|constituted|certified|incorporated|designated|created|formed|made|granted|licensed|approved|providing|engaged|carrying|having|employed|operating|referred|recognised|regulated|conducting|admitted|assigned|performing|establishing|described|employing|provides|holding|holds|employs|owned|acting|recognized)\b)')
join=r'\s+(?P<link>(?:(?:who|which|that) (?:is not|is))|(?:other than|except|excluding|but not|or))\s+(?:an? |the |any )?'
anchors=rx(r'\b(?:an?|each|every|the|no|any)\s+$')
enduse=rx(r'^(?:[.,;:)]|$|\s+(?:shall|must|may|can|is|has|does|and shall|and may|under this Act)\b)')
frame='genus';sub='same instance';act='classified case'

def collect(p,parts):
 if not parts or parts[0].lang!='en':return
 if scope.amend.search(p.meta.get('title')or'') or any(scope.written.search(x.t) for x in parts):return
 table=defaultdict(list);matches=[]
 for x in parts:
  for m in dfn.finditer(x.t):
   a=norm(m['term'])
   if len(a)<3 or ignore.search(a) or not a[0].isalpha() or re.search(r'\d',a):continue
   table[a].append((x,m))
 if not 2<=len(table)<=500:return
 facts={k:t[0]for k,t in table.items() if len(t)==1 and not scope.local.search(t[0][0].t[:t[0][1].start()])}
 if len(facts)<2:return
 keys='|'.join(map(re.escape,sorted(facts,key=len,reverse=True)));head=rx(r'('+keys+r')\b');edge={}
 for a,(x,m) in facts.items():
  i=m.start('rhs');v=x.t[i:i+410];h=head.match(v)
  if not h:continue
  b=norm(h[1]);tail=v[h.end():];end=re.search(r'[.;]',tail)
  if h[1]!=facts[b][1]['term'] or a==b or not end or extra.search(v[:h.end()+end.start()]):continue
  if tail[:end.start()].strip() and not lead.match(tail.lstrip()):continue
  edge[a]=(b,x,m,i+h.end(),i+h.end()+end.start())
 if not edge:return
 # Keep only acyclic paths, and only paths actually used in a restriction.
 def chain(a):
  seq=[]
  while a in edge:
   if a in seq or len(seq)>=8:return []
   seq.append(a);a=edge[a][0]
  return seq+[a]
 def connect(a,b):
  u,v=chain(a),chain(b)
  for i,z in enumerate(u):
   if z in v:return u[:i]+v[:v.index(z)]
  return []
 use=rx(r'\b(?P<first>'+keys+r')'+join+r'(?P<second>'+keys+r')\b')
 for x in parts:
  t=x.t
  for m in use.finditer(t):
   a,b=norm(m['first']),norm(m['second']);op=norm(m['link']);left=t[max(0,m.start()-80):m.start()]
   if m['first']!=facts[a][1]['term'] or m['second']!=facts[b][1]['term']:continue
   if a==b or not anchors.search(left) or not enduse.search(t[m.end():m.end()+50]):continue
   if scope.local.search(t[:m.start()]) or scope.ambig.search(left) or re.search('means |includes |referred to as |\\bof |\\bfor |\\bto |\\bwith |\\bfrom ',left[-18:],re.I):continue
   if re.search(r'\b(?:practi[sc](?:ing|ed|e) as|desirous of|intends? to|qualify as|becoming|appointed as|applying for)\b',left,re.I):continue
   if not any(x.c!=facts[z][0].c for z in (a,b)):continue
   seq=connect(a,b)
   if not seq:continue
   kind='alternative' if op=='or' else 'qualification' if op.endswith(' is') else 'restriction'
   matches.append((x,m,a,b,kind,seq))
 if not matches:return
 p.class_pairs=[]
 built={}
 def fact(x,s,z):return p.atom(s,'term',Var(sub,'is '+z,frame=frame))
 for x,m,a,b,kind,seq in matches:
  clauses=[x.c]+[facts[z][0].c for z in [a,b,*seq]]
  if len({tuple(str(p.scopes[c][k]) for k in ['in_force_from','in_force_to']) for c in clauses})!=1:continue
  if len({x.c,*[facts[z][0].c for z in seq]})<2:continue
  for z in seq:
   if z in built:continue
   y,v,t,j,k=edge[z];i=t.start('rhs');src=v.p.span(v.c,t.start(),k)
   lhs=fact(v,p.span(v.c,*t.span('term')),z);rhs=fact(v,p.span(v.c,i,j),y)
   # Interpret a necessary genus by extending with an arbitrary missing condition.
   # Existential closure over residual R in A <=> (B & R) is exactly A -> B.
   if j!=k or t['is'].lower()=='means':
    r=p.atom(src,'residual',Var(sub,'further conditions on '+z,frame=frame));rhs=AND(rhs,r)
   built[z]=v.add(t.start(),k,sub,act,'definition',rhs,lhs,frame=frame)
  first,second=map(lambda z:fact(x,p.span(x.c,*m.span(z)),norm(m[z])),['first','second'])
  pieces=AND(first,NOT(second)) if kind=='restriction' else OR(first,second) if kind=='alternative' else AND(first,second)
  use_rule=x.add(*m.span(),sub,act,'diagnostic',pieces,frame=frame)
  p.class_pairs.append((kind,use_rule,[built[z]for z in seq],first,second))

def asks(p):
 from compose import Ask
 for kind,r,defs,a,b in getattr(p,'class_pairs',[]):
  src=r.source.label();ids=[r.id]+[d.id for d in defs];issue=r.open[:]
  label='definition' if kind=='restriction' else 'entailment'
  for key,l,h in [('L',a,b)]+([] if kind=='restriction' else [('R',b,a)]):
   test=[(src+' '+key,l),(src+' outside other',NOT(h))];controls=test+[(src+' other',h)]
   yield Ask(label,test,'unsat',controls,ids,issue,[d.source.label()for d in defs])
