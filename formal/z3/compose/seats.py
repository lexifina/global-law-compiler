"""Member-inclusion tests and attendance sensitivity. Operate on readings,
not on bare arithmetic for a supposed 'common' board across the country."""
from ir import *
import scope
from meeting import body,chair,role,inline,item,nominal,head
from prose import rx,N,num
from compose import Ask
quoted='["“‘]';end='["”’]'
inc=rx(quoted+r'member'+end+r' or '+quoted+r'member of the ('+body+r')'+end+r' includes (?:the |a )?('+chair+r')\s*[.;]')
listhead=rx(r'\bthe members of the ('+body+r') (?:shall |must |will )?(?:consist of|be composed of|comprise)\s*[-:–—]*\s*')
# Intentionally narrow. No and/or, orphan line, internal list, residual
# quantity, insertions (aa), or assumption that a plural title means 1.
who=rx('('+N+r') (?:other )?(?:persons?|members?|delegates?|representatives?)\b([^;:().]*)')
def rows(x,j):
 t=x.t;out=[]
 for letter in 'abcdefghijklmnop':
  m=item.match(t,j)
  if not m or m[1].lower()!=letter:return
  k=who.match(t,m.end())
  if not k or re.search(r'\b(?:and|or|'+N+r'|other|each|any|plus|not|more|fewer|additional|remaining)\b',k[2],re.I):return
  if k[2] and not re.fullmatch(r' who(?:, in the opinion of the [\w -]+,)? (?:is|are) representative of [\w -]+',k[2],re.I):return
  out.append((x.p.span(x.c,m.start(),k.end()),letter,num(k[1])))
  j=k.end()
  if len(out)>1 and re.match(r'\.(?: |$)',t[j:]):
   # No continuation after the period except a new numbered subsection.
   if t[j+1:].strip() and not re.match(r' +\(\d+\) ',t[j+1:]):return
   return j+1,out
  z=re.match('; +(?:and +)?',t[j:],re.I)
  if not z:return
  j+=z.end()

def joint(p,parts,pairs):
 by=defaultdict(list);ls=defaultdict(list)
 for x in parts:
  for m in inc.finditer(x.t):
   if not scope.local.search(x.t[:m.start()]):by[norm(m[1])].append((x,m))
  for m in listhead.finditer(x.t):
   if head(x.t,m.start()):ls[norm(m[1])].append((x,m))
 for name,rs in pairs.items():
  if len(rs)!=1 or len(by[name])!=1 or len(ls[name])!=1:continue
  r=rs[0];x,m=by[name][0];y,h=ls[name][0]
  # Explicit 'other': declared total = 1 chair + K. The chair
  # can be outside the members described in the list iff not included.
  t=r.source.words
  if not re.search(r'\b'+re.escape(m[2])+r' and '+N+r' other (?:persons|members)$',t,re.I) or re.search(r'vice',t,re.I):continue
  if len({x.c,r.source.clause,y.c})<2 or x.c==r.source.clause or x.c==y.c:continue
  if len({tuple(str(p.scopes[c][k]) for k in ['in_force_from','in_force_to']) for c in [x.c,y.c,r.source.clause]})>1:continue
  z=rows(y,h.end())
  if not z:continue
  j,rr=z
  def count(label):return Var(name,label,'people',frame='membership')
  tot=Var(name,'sitting members','people',frame='meeting');outside=count('chair seats outside member list')
  inside=x.atom(m,'inclusion',outside,'=',0)
  f=x.rule(m,name,'compose membership','inclusion',True,effect=inside,frame='membership')
  cap=x.atom(m,'one chair seat',outside,'<=',1);p.bg.append((f.source.label()+' single chair',cap,[x.unknown()]))
  # Relaxation: allow an individual to occupy different roles. No more
  # distinct people than listed slots plus an unlisted chair.
  src=p.span(y.c,h.start(),j);atoms=[];terms=[]
  for s,k,n in rr:
   v=count('slots '+k);terms.append((1,v));atoms.extend([p.atom(s,'number',v,'=',n),p.atom(s,'subset',tot,'>=',Linear(((1,v),(1,outside))))])
  bound=p.atom(src,'exhaustive on members; overlap allowed',tot,'<=',Linear(tuple(terms+[(1,outside)])))
  l=y.add(h.start(),j,name,'compose membership','distribution',True,effect=AND(*atoms,bound),frame='membership')
  p.seats.append((f,r,l))

def asks(p):
 for rs in getattr(p,'seats',[]):
  test=[(r.source.label(),r.effect) for r in rs]
  controls=[('without '+k,AND(*(e for l,e in test if k!=l))) for k,_ in test]
  yield Ask('roster',test,'unsat',controls,[r.id for r in rs],sum((r.open for r in rs),[]))
 yield from sensitivity(p)

def collect(p,ps,parts):
 if p.meta['lang']!='en' or scope.amend.search(p.meta.get('title') or ''):return
 pairs=defaultdict(list);p.seats=[];p.additions=[]
 for r in p.rules.values():
  if r.frame=='meeting' and r.action==role and {v.measure for v in p.vars(r.effect)}=={'sitting members'}:pairs[r.subject].append(r)
 if not pairs or any(scope.written.search(v['text']) for v in ps):return
 joint(p,parts,pairs);variants(p,parts,pairs)
# Counter-readings only, never inferred numerical additions to the ordinary roster.
# Keep total present, present voters, and eligible extra attendees distinct.
extra=rx(r'\bthe (?:chief executive officer|director[- ]general|secretary|registrar|executive director) shall be an ex[- ]officio member(?: of the ('+body+r'))?(?: (?:but|and) (shall (?:have no right to vote|not vote|not be entitled to vote))[^.]*)?\.')
coopt=rx(r'\((?P<src>\d+)\) The (?:Minister|'+body+r') may co-opt ('+N+r') other members\b[^.]{0,320}\. +\((?P<dst>\d+)\) +(?:an? )?member co-opted under subsection \((?P=src)\) shall be entitled to take part in the proceedings of the ('+body+r') but shall (?:have no vote|not (?:be entitled to )?vote)\.')
def variants(p,parts,pairs):
 by={x.c:x for x in parts}
 for r,q,tie,zero in getattr(p,'ballots',[]):
  if pairs[r.subject]!=[r] or r.source.clause==q.source.clause:continue
  x=by[r.source.clause];k=r.subject;pos=[]
  for m in extra.finditer(x.t):
   if (norm(m[1])==k if m[1] else not re.search(r'\bthe (?!'+k+r')'+body+r'\b',x.t,re.I)):pos.append((m,1,1 if m[2] else 0))
  for m in coopt.finditer(x.t):
   if norm(m[4])!=k or int(m['dst'])!=int(m['src'])+1:continue
   if re.search(r'\b(?:alternat\w*|substitute\w*|unless|otherwise|except|additional|instead|or other)\b',m[0],re.I):continue
   if len(re.findall(r'co-opt',x.t,re.I))!=2:continue
   if not re.search(r'\bthe (?!'+k+r')'+body+r'\b',x.t,re.I):pos.append((m,num(m[2]),num(m[2])))
  if len(pos)!=1:continue
  m,n,b=pos[0]
  if len(x.t[:m.start()].encode())<=r.source.end:continue
  def v(meas):return Var(k,meas,'people',frame='meeting')
  # r now constrains base seats rather than all sitting members. Represent
  # alternative text reading by making a fresh atom per substituted variable.
  present,sitting,base,slack=map(v,['members present','sitting members','base roster','not voting'])
  def remap(e):
   if isinstance(e,bool):return e
   if not isinstance(e,str):return tuple([e[0]]+[remap(o) for o in e[1:]])
   a=p.atoms[e];assert isinstance(a.value,int) and a.var==sitting
   return p.atom(a.source,'scenario: base roster',base,a.op,a.value)
  e=remap(r.effect)
  s=x.atom(m,'scenario: filled extras counted for quorum',sitting,'=',Linear(((1,base),),n))
  no=x.atom(m,'cannot vote',present,'<=',Linear(((1,base),(1,slack)),n-b))
  w=x.rule(m,k,'filled extras count for quorum','diagnostic',True,effect=AND(s,no),frame='meeting')
  p.additions.append((r,e,w,q,tie,zero))

def sensitivity(p):
 for r,e,w,q,tie,zero in getattr(p,'additions',[]):
  test=[(r.source.label()+' base',e),(w.source.label(),w.effect),(q.source.label(),q.effect)]
  ids=[r.id,w.id,q.id];issues=r.open+w.open+q.open
  for kind,ls,rs in [('meeting-extra',test,ids),('turnout-extra',test+[(tie.source.label(),AND(tie.guard,zero))],ids+[tie.id])]:
   controls=[('without '+k,AND(*(g for l,g in ls if l!=k))) for k,h in ls]
   yield Ask(kind,ls,'unsat',controls,rs,issues+tie.open)
