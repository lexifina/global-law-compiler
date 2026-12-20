"""Form 2. Bind translated values to evidence and the reader's exact card, not an assertion that fields agree.
The caller still has to authenticate reader identity and receipts. For external text retain the input verbatim."""
import re
from words import literally,plain
from catalogue import T
from logic import require,typecheck

lexical={'labels','skipped','doubled','omission','locator','calendar','figures','bands','overlap','brackets','body','pinpoint'}
# Tests for the grammar, not prompts. Each negative is a known well-formed twin; each positive changes the indicated symptom.
canaries={
 'labels':('es',['Artículo 1','Artículo 2','Artículo 3'],['Artículo 1','Artículo 2','Artículo 2']),
 'skipped':('ja',['第一条','第二条','第三条'],['第一条','第三条']),
 'doubled':('fr',['dans la loi'],['dans la la loi']),
 'omission':('es',['no se aplica']*2,['se aplica','no se aplica']),
 'calendar':('fr',['29 février 2024'],['29 février 2023']),
 'locator':('en',['Article 8','Article 8'],['Article 9','Article 8']),
 'figures':('pt',['10 (dez)'],['11 (dez)']),
 'brackets':('en',['(1)'],['(1))']),
 'body':('en',['A'],[' ']),
 'pinpoint':('en',['Article 3','Article 2','Article 3'],['Article 4','Article 2','Article 3'])}

def row(a,b):return f'a) 3 (três) Vereadores, nos Municípios de mais de {a}.000 (x) habitantes e de até {b}.000 (y) habitantes;'
for k,c in [('bands',4),('overlap',2)]:canaries[k]=('pt',[row(1,3),row(3,5)],[row(1,3),row(c,5)])

def controls(k):
 from literal import twice
 from fast import solve,replay
 l,a,b=canaries[k];checks=[]
 for i,ts in enumerate((a,b)):
  r,s=twice(k,ts,l);op=T[k]['op'];u=typecheck(op,r)
  require(solve(op,u)==replay(op,u,sum(map(len,s)))==bool(i),'canary failed');checks.append(r)
 require(checks[0]!=checks[1],'constant question')
 return checks

def prepare(d):
 from route import text,digest
 from literal import twice
 k=d['type'];require(k in lexical,'need grounded evidence')
 ts=d['texts'];l=d['lang'];require(type(ts)==list and all(isinstance(s,str) for s in ts) and text(l))
 a,b=twice(k,ts,l)
 require(k!='omission' or len(a[1]) in [len(a[0]),len(a[0])+1],'not a plausible alignment')
 name,gen=d['source'],d.get('change')
 require(text(name) and text(d['id']))
 if 'parts' in d:
  require(digest(d['parts'])==d['origin_sha'],'bad origin receipt')
  if not gen:require(ts==[p['text'] for p in d['parts']],'altered extract')
  else:require(d['changed_sha']==digest(ts),'untraced experimental change')
 else:require(not gen and d['source']=='direct','origin evidence needed')
 rb=literally(k,a)
 card=dict(texts=ts,readback=rb)
 return dict(type=k,id=d['id'],source=name,purpose='copy',profile='literal',extractor='grammar',second_by='scan or kit',rows=a,second=b,quotes=ts,
   evidence=d,reader_card=card,receipt=digest(card),scope='Literal symptom only; no claim of correct unit, complete list, internal target, operative text or legal error.',controls=controls(k))

def verify(c):
 from route import digest,text,identity
 a=prepare(c['evidence']) if c['profile']=='literal' else grounded(c['evidence'])
 approval=c['approval'];require(digest(a)==digest({k:v for k,v in c.items() if k!='approval'}),'cannot reproduce draft')
 require(identity(approval['reader']) not in (identity(a['extractor']),identity(a['second_by'])) and approval['faithful'] is True and approval['receipt']==a['receipt'],'need separate blind approval on this card')
 require(a['type']==c['type'] and a['purpose']==c['purpose']);return c

def grounded(d):
 from bridge import grounded as run
 return run(d)
