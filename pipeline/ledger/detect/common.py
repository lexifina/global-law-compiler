from pathlib import Path
import os,re,json,collections as C,hashlib,glob,time,itertools
from datetime import datetime,timezone
R=Path('/data/lint'); W=R/'work/waves'; D=Path('.')
levels='acts secondary local constitution international subnational mixed'.split()
wave=['Exploration','Numbers and dates','Dead references','Wrong references','Gaps in coverage','Language differences','Constitutional questions','List numbering','Wording','Contradictions','Local powers','European rules','Treaties']
kind={'extraWord':'Repeated word','figureSlip':'Numbers and dates','punctuation':'Punctuation','duplicateDesignation':'List numbering','refToInactive':'Dead references','staleName':'Outdated name','expired':'Past expiry','failedAmendment':'Unapplied change','wrongReference':'Wrong references'}
methods='script tree Z3 Lean comparison reading records'.split()
tax=re.compile(open('scope.re').read().strip())
def uid(s): return hashlib.sha256(str(s).encode()).hexdigest()[:28]
def lines(p):
 with open(p) as f:
  for l in f:
   if l.strip():yield json.loads(l)
def put(p,s):
 t=str(p)+'.tmp';open(t,'w').write(s if isinstance(s,str) else json.dumps(s,ensure_ascii=False));os.replace(t,p)
def now():return datetime.now(timezone.utc).isoformat(timespec='seconds')
def folder(part,u):return R/('' if part=='national' else part)/'index'/u
