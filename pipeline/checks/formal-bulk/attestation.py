"""Display sampling and proof boundaries. No credit for compositional or legal proof."""
from pathlib import Path
import json,hashlib,re
from collections import Counter
root=Path(__file__).resolve().parent
def D(p):return json.load(open(root/p))
def sha(p):return hashlib.sha256((root/p).read_bytes()).hexdigest()
def census(name='census'):
 total=Counter();langs=Counter();cpu=0;batches=0;examples=[];version=sha(name+'.py')
 for p in sorted((root/name).glob('b???.json')):
  r=D(p);a=root/'delivered'/p.stem
  if not a.exists() or r['scanner']!=version or r['receipt']!=a.read_text():continue
  total.update(r['counts']);langs.update(r['languages']);batches+=1;cpu+=r['cpu'];examples.extend(r['problems'][:3])
 if not batches:return
 return dict(version=version,plans=batches,counts=total,recall=[total['joined'],total['instances']],provision_recall=[total['covered'],total['containing']],all_spans_in_provision=[total['full'],total['containing']],flag_disagreements=total['different'],languages=dict(langs),cpu_seconds=round(cpu,3),fault_examples=examples[:10])
def apply(core):
 by={t['type']:t for t in core['types']}
 for t in core['types']:
  t['method']=['Lean REPLAYED packet' if s.startswith('Lean') else s for s in t['method']]
  t['facts_accuracy_basis']='machine sample only; arithmetic + indexed trace + source evidence; panel: held aligned sides, digit enumeration; not reader accuracy'
  t['proven_applications']=0
  if t['type']=='fbtime':t.update(quarantine='From ... to ... may reschedule a single day; require human duration reading. No alerts credited.')
  if t['type'] in ['fbweek','fbcal']:
   t['read_basis']='ranked masked source-matched operand deck, score desc then hash. Real = impossible Gregorian expression as printed; NOT source authority, legal error or cause.'
   f='review/'+t['type']+'.first';t['initial_review_sha256']=sha(f)
   t['initial_rank_window']=len(D(f))
  if not t['recall'][1]:t['recall_basis']='unmeasured, not zero recall'
 core['proof_boundary']=dict(proven_applications=0,admitted_profiles=0,z3=0,reason='No new gate-approved FILE + CARD; Lean REPLAYED packet means submitted candidate/sample operands only, NOT verified provision, extraction, legal effect, or a count of novel theorems. Includes shared/repeated statements. No SMT credit.',external_review='proof-audit 21:26 notice, independent reading 8 types, NOT a census or this ranking',external_alerts=dict(supported=33,read=60,contradicted=16),external_nonalerts=dict(supported=59,read=60),unresolved_total=12,time_reschedulings=[6,6])
 c=census()
 if c:
  c.update(of='ASCII YYYY-MM-DD with isolated boundaries (no adjacent word, slash or hyphen); Y 1600..2199, M 01..12, D 01..32. All policy-passing text incl long. Hyphen walker vs exact D spans; arithmetic month bounds vs flags. Syntactic subset only.',complete=c['plans']==core['inventory']['plans']==78)
  by['fbcal']['iso_subdomain']=c
 c=census('named')
 if c:
  c.update(of='Full month strings with space-delimited D[.] M Y, ES/PT optional de, EN also M D[,] Y. en fr es pt pl de it nl ro ru, independent lexicon and genitives in named.py. No abbreviations, ordinals, digits beside year, etc. Y 1600..2199 D 01..32. Independent year-first reverse lookup vs exact D spans and flags; counts not assumed to cover every date.',complete=c['plans']==core['inventory']['plans']==78)
  by['fbcal']['named_subdomain']=c
 if (root/'faults.json').exists():core['tree_faults']=D('faults.json')
 from certified import enrich;return enrich(core)
