"""Reachability of an express tie-breaker in the ordinary quorate meeting.
The two-way vote abstraction leaves abstention/non-participation possible.
We never infer 'everyone has to vote' from someone's right to vote.
The full-turnout counterfactual is not a restriction on the legal question.
"""
from ir import *
from prose import rx
import scope
even=rx(r'\b(?:equality of (?:the )?votes|equal division of (?:the )?votes|tie in (?:the )?votes|votes (?:are |being )?equally divided|equal number of votes)\b')
casting=rx(r'\b(?:shall (?:also )?(?:have|exercise)|may (?:also )?(?:have|exercise)|has|is to have|have) (?:an? |the )?(?:second (?:or|and) )?casting vote\b')
actor=rx(r'(?:chair(?:man|person|woman)?|person (?:acting as chair(?:man|person)|presiding)|presiding (?:member|officer)|president)\b')
bad=rx(r'\b(?:subject to|notwithstanding|unless|deemed|standing orders|regulations|in respect of|sub-?committee|other than|appointing|election of|ballot for|only in|elected by|electing|first meeting)\b')
body=rx(r'\b(?:meetings? of (?:the )?|before the |by the |of the )(agency|authority|board|commission|committee|corporation|assembly|council|senate|tribunal|institute)\b')

def collect(p,parts):
 if p.meta['lang']!='en':return
 rs=defaultdict(list);by={x.c:x for x in parts}
 for r in p.rules.values():
  if r.frame=='meeting' and r.id not in p.blocked:rs[r.subject].append(r)
 for name,group in rs.items():
  if len(group)!=2 or group[0].source.clause==group[1].source.clause:continue
  def talks(r,w):return any(v.measure==w for v in p.vars(r.effect))
  r,q=group
  if not talks(q,'members present'):r,q=q,r
  if not (talks(r,'sitting members') and not talks(r,'members present') and talks(q,'members present')):continue
  x=by[q.source.clause];t=x.t
  if len({norm(m[1])for m in body.finditer(t)}-{name}):continue
  # Require the vote provision within the same procedure article as the quorum.
  cm=list(casting.finditer(t));em=list(even.finditer(t))
  if len(cm)!=1 or len(em)!=1:continue
  c,e=cm[0],em[0]
  if c.start()<e.end() or c.start()-e.end()>155 or re.search('[.;]',t[e.end():c.start()]):continue
  i=max(0,e.start()-240);j=min(len(t),c.end()+80)
  prior=t[i:e.start()];i+=1+max(prior.rfind('. '),prior.rfind('; '))
  j=min([v+1 for z in '.;' if (v:=t.find(z,c.end(),j))>=0]+[j]);start=i
  if not actor.search(t[i:c.start()]) or bad.search(t[i:j]):continue
  if abs(q.source.start-len(t[:e.start()].encode()))>2400:continue
  uu=Var(name,'sitting members','people',frame='meeting');vv=Var(name,'members present','people',frame='meeting')
  def votes(s):return Var(name,s,'people',frame='meeting')
  yes,no,out=votes('for before casting'),votes('against before casting'),votes('not voting')
  # The domain relation encodes a two-option show of hands (not proxy or weighted votes).
  src=x.p.span(x.c,i,j)
  if any(w in t.lower() for w in ['multiple votes','weighted votes','by proxy','votes for each','not entitled to vote','shall not vote','non-voting']):continue
  rel=p.atom(src,'partition',vv,'=',Linear(((1,yes),(1,no),(1,out))))
  p.bg.append((src.label()+' two options, one ordinary vote per voter, nonvoters allowed',rel,[x.unknown()]))
  eq=x.atom(e,'tie',yes,'=',no);one=p.atom(src,'at least one initial voter on each side',yes,'>=',1)
  # A positive split; 0:0 is not studied. Abstention is the explicit complement.
  tie=x.add(i,j,name,'cast deciding vote','diagnostic',AND(eq,one),frame='meeting')
  zero=p.atom(src,'scenario only: all present vote',out,'=',0)
  if not hasattr(p,'ballots'):p.ballots=[]
  p.ballots.append((r,q,tie,zero))

def asks(p):
 from compose import Ask
 for r,q,tie,zero in getattr(p,'ballots',[]):
  parts=[(t.source.label(),t.effect if t!=tie else t.guard) for t in (r,q,tie)]
  controls=[('without '+k,AND(*(g for l,g in parts if l!=k))) for k,h in parts]
  ids=[r.id,q.id,tie.id];issues=r.open+q.open+tie.open
  # A direct feasibility test; no binary vote restriction when the binding is not read.
  yield Ask('split',parts,'unsat',controls,ids,issues)
  # Full participation removes the slack. Require non-vacuity by checking
  # deletion of EACH of the three sources AND the scenario restriction.
  full=parts+[(tie.source.label()+' assuming all present vote',zero)]
  cc=[('without '+k,AND(*(g for l,g in full if l!=k))) for k,h in full]
  yield Ask('turnout',full,'unsat',cc,ids,issues)
