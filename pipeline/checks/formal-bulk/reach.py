"""Language gates on actual sampled question recall, not just machine recall."""
import json,sys,os
from pathlib import Path
from collections import defaultdict

def update(core):
 root=Path(__file__).resolve().parent
 sys.path.insert(0,str(root/'broad/blind'))
 import rate as r
 r.root=root/'broad/blind'
 D=lambda p:json.loads((root/p).read_text())
 B=core['blind'];U=B['union'];cls=U['classes'];T={t['type']:t for t in core['types']}
 A={i:s for i,s in r.labels()[0].items() if 'X' not in s}
 J=r.get('joins.json');deck=r.get('deck.json');Q={};layers=[D(x+'/qa/union.json') for x in ('extra','literal')]
 for i in A:
  q=set(deck[i-1]['questions'])|set(J['questions'].get(str(i),[]))
  for z in layers:q.update(z['question'][str(i)])
  Q[i]=q
 gs={}
 for f in [Path('.'),Path('broad'),Path('literal'),Path('extra')]:
  for g,v in D(f/'qa/languages.json').items():
   assert g not in gs;gs[g]=v
 for k,t in T.items():
  if k=='fblang':continue
  gr={g.split('|',1)[-1]:v for g,v in gs.items() if g.startswith(k+'|')}
  mg={l for l,v in gr.items() if v['machine_gate']=='machine'}
  rg=set(t.get('reader_facts',{}).get('n60_pass',[]));assert rg<=mg
  if k in cls:
   family=cls[k];obs=lambda gate:{i:{family} if k in q and deck[i-1]['lang'] in gate else set() for i,q in Q.items()}
   for key,gate in [('machine',mg),('reader',rg)]:
    rec=r.conf(A,obs(gate),family)['recall'];t[key+'_lang_recall']=rec
   t['abstain_when_applies']=round(1-t['share'],5) if t.get('share') is not None else None
  t['lang_filter']={'machine_only_pass':sorted(mg-rg),'insufficient_or_failed_machine':sorted(set(gr)-mg),'reader_and_machine_pass':sorted(rg),'questions_in_passing_languages':sum(gr[l]['questions'] for l in rg)}
  if 'reader_facts' in t and not t.get('review_decisions'):
   t['review_decisions']={'supported':t['real'],'hold':t['read']-t['real']}
 def combine(key):
  obs={}
  for i,qs in Q.items():
   lang=deck[i-1]['lang'];f=set()
   for k in qs:
    if k not in cls:continue
    if key and not any(lang in T[k]['lang_filter'][z] for z in key):continue
    f.add(cls[k]);
    if k=='fbwindow':f.add('T')
   obs[i]=f
  return {x:r.conf(A,obs,x) for x in r.types}
 assert combine([])==U['post']
 U['post_machine_languages']=combine(['machine_only_pass','reader_and_machine_pass'])
 U['post_reader_languages']=combine(['reader_and_machine_pass'])
 core['acceptance']='Counts before filters unless specified. Reader+machine: both >=57/60; unreviewed and small groups OUT. lang_recall is panel question coverage after language exclusion but BEFORE individual source/reading exclusions; all-language denominators. Reader accuracy = masked operand, NOT interpretation. facts_accuracy includes all machine sample groups, including failures. abstention is over all screened; 1-share only when known is abstention among applicable provisions. No individual alert approved by group membership.'
 core['cheapest_next']='Bind local section aliases and paragraph paths to actual destinations, then retest the 284 missed reference provisions on a fresh draw.'
 return core
if __name__=='__main__':
 import judgments
 c=update(judgments.apply(json.load(open('bulk.json')))); print({x:v['recall'] for x,v in c['blind']['union']['post_reader_languages'].items()})
