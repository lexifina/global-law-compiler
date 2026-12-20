"""Negative identity evidence. We can veto unsafe joins, not certify the rest."""
from ir import *
amend=re.compile(r'\b(amend(?:ing|ments?|s|ed)?|repeal|modificaci[oó]n|altera[çc][aã]o|modifiant|Änderung\w*|\w+änderung\w*|изменени\w*|تعديل|zmiani\w*)\b',re.I)
local=re.compile(r'(?:in|for (?:the )?purposes of) this (?:part|paragraph|chapter|schedule|section|division)|(?:unless|except) (?:in |as )?(?:section|part|division) \d+',re.I)
written=re.compile(r'\b(?:substitut(?:ing|e|ed) (?:the following|for)|is (?:hereby )?amended|for the words|delet(?:ing|e) (?:the words|the definition)|inserting (?:the following|after|before)|principal act)\b',re.I)
# Conservative boundary for a restrictive relative clause: do not bind complements of another head.
lead=re.compile(r'(?i)(?:^|\s)(?:no|every|each|any|the|an?)\s*$')
prep=re.compile(r'(?i)\b(?:on|in|for|under|at|over|of|to|by|from|with|into|as|against|before|and|or|than|to which|whose|without|between|within)\s+(?:(?:an?|the|every|each|any)\s+)?$')
ambig=re.compile(r'\b(?:later|after|previously|subsequent|before|time of|formerly|until|originally|immediately|remains|continues|becomes|ceases|ceased|ceasing|despite|notwithstanding|deemed|appointed (?:by|under)|whether or not|unless|other than)\b',re.I)
qual=re.compile(r'\s+(?:as|or|to|in|for|with|under|at|by|of|on|during|but|from|within|before|after|since|and|without|not)\b',re.I)
def admissible(x,m,j):
 t=x.t;left=t[max(0,m.start()-70):m.start()];near=t[max(0,m.start()-95):j+85]
 if not lead.search(left) or prep.search(left):return False
 if qual.match(t,j) or ambig.search(near):return False
 return True

def screen(p,ps):
 out=set();title=p.meta.get('title') or '';bad=amend.search(title) or any(written.search(v['text']) for v in ps)
 byid={v['prov_id']:v for v in ps}
 defs=defaultdict(list);meet=defaultdict(list);mod=defaultdict(list)
 for r in p.rules.values():
  if r.frame in ('genus','schedule'):continue
  if r.mode in ['definition','alias']:defs[r.subject].append(r)
  if r.frame=='meeting':meet[r.subject].append(r)
  if r.frame=='modal':mod[r.group()].append(r)
 def block(r):out.add(r.id)
 # Don't insert a dubious definition into global background. Retain it as a lexical record only.
 def detach(r):r.mode='term-fragment';block(r)
 for v,rs in defs.items():
  r=rs[0];t=byid[r.source.clause];txt=t['text'];pre=txt.encode()[:r.source.start].decode()
  if bad or len(rs)!=1 or local.search(pre) or re.search(r'\b(?:deleted|repealed|omitted)\b',pre[-240:],re.I) or local.search(t.get('heading') or ''):
   for r in rs:detach(r)
 for r in p.rules.values():
  if r.frame=='lexicon' and r.mode=='application':
   ds=defs[r.subject];v=byid[r.source.clause]
   if len(ds)!=1 or ds[0].id in out or local.search(v['text'][:500]):block(r)
   elif not temporal(p,[r,ds[0]]):block(r)
   elif not {s.measure for s in p.vars(ds[0].guard)}&{s.measure for s in p.vars(r.guard) if s.measure!='is '+r.subject}:block(r)
 for name,rs in meet.items():
  if bad or len(rs)!=2 or not temporal(p,rs) or len({v.measure for r in rs for v in p.vars(r.effect)})<2:
   for r in rs:block(r)
  elif name in ['committee','commission','board','council','panel','court']:
   names=set()
   for r in rs:
    v=byid[r.source.clause];h=v.get('heading') or ''
    if name in h.lower():names.add(norm(h))
   if len({n for n in names if any(s in n for s in ['constitution','composition','membership','establishment'])})>1:
    for r in rs:block(r)
 for rs in mod.values():
  if not any(r.mode=='must-not' or r.links for r in rs):continue
  if bad or not temporal(p,rs) or len(rs)>4:
   for r in rs:block(r)
   continue
  for r in rs:
   s=r.source;txt=p.text[s.clause].encode();prior=txt[:s.start].decode().rstrip();after=txt[s.end:].decode().lstrip()
   # Demand complete local sentence; no silent cut before the modal or after the object.
   if len(r.action.split())<2 or (prior and prior[-1] not in '.!)—:;') or (after and after[0] not in '.;') or ambig.search(s.words):block(r)
 if out:p.drop['identity gate']+=len(out)
 p.blocked=out

def temporal(p,rs):
 return len({tuple(str(p.scopes[r.source.clause][k]) for k in ['in_force_from','in_force_to']) for r in rs})==1
