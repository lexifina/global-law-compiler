"""V6 inventory, extension and panel reconciliation. cwd broad, never change historical readers."""
from pathlib import Path
import os,sys,json,hashlib
root=Path(__file__).resolve().parent
D=lambda p:json.loads((root/p).read_bytes())
def extend(core,broad):
 extend_layer(core,broad,'locus')
 from subst.bind import apply;apply(core)
 if core['anchor']['plans'].get('v7')==78:
  extend_layer(core,broad,'transit')
  from transfer.bind import apply;apply(core)
 if (root/'confirm/ready').is_file():
  from confirm.assess import compare;core['fresh']=compare(core,7 if 'transit' in core else 6)
 core['cheapest_next']='Join missing subparagraph and local section aliases to unique live destinations on the existing fact table, then measure exact reference matches on another untouched draw.'
 core['scope']+=' V2-V7 cover the same units, not six independent populations. Full recall for named syntax only. [0,0] or null share means unmeasured. See fresh for untouched short-text provision co-location; this is not exact instance recall.'
 core['run_totals']={k:sum(t[k] for t in core['types']) for k in ('questions','flags','hits_checked','hits_verified','machine_n60_hits')}
 core['run_totals']['basis']='Overlapping questions. Checked means source attempt, verified means machine evidence, machine n60 is before readers. Neither flags nor verified counts are legal findings.'
 core['scope_index']={'relative_to':'/data/lint/work/formal-bulk','countries':'anchor/countries.json','routes':'anchor/map_scope.json','frames':'anchor/frame/bNNN.{units,acts,rows}.gz','schema':'anchor/scope.json'}
 pins={'links/jp.json':'89bd356379942cf5b671891ac6f0756dd2ead1396ea14cd91ce24bd8df442b4d','links/tally.json':'1eecfdf97be8ad15b6b932e2b4cc3108ac59de80ee6d84d70816a38e7eca8eea','links/panel.json':'81661c84018ca6dfe898bd2e74ecc2ccb9c6f984ced7d63b9450e702f8e7e67d','links/topology.json':'378c7e20a6ca73ca0641bcd5ebf36b83ff910d2efa2dcdd90d2cf09409c88246','alias8/pilot.json':'c0a338c9c7c6ca06479815a38eb1aa7dd688b4bb42bf477fa3cdf44ea6ae37d2','alias8/tree_faults.jsonl':'b83e9d62d8b192b4d1a3f1f31f7873a0cc34f09733c6228abd643db825eefb65'}
 for f,h in pins.items():assert hashlib.sha256((root/f).read_bytes()).hexdigest()==h,f
 a=D('links/tally.json');z=D('links/topology.json')
 for k in ('countries','languages','plans'):a[k+'_keys']=len(a.pop(k))
 z['jp']=z.pop('countries')['jp']
 core['reference_diagnosis']=dict(sha256=pins,jp_probe=D('links/jp.json'),imports=a,development=D('links/panel.json'),topology=z,scope='Frozen V3 accounting only. Language keys are raw metadata, not tested languages. No added coverage.')
 core['reference_dev']=D('alias8/pilot.json')
 core['cheapest_next']='Separate Japanese headings from references by layout and validate local targets with independent readers before expanding the check.'
 return core

def extend_layer(core,broad,layer):
 six=layer=='locus';title='V6' if six else 'V7' 
 base=Path.cwd();os.chdir(root/layer)
 try:T,V=broad()
 finally:os.chdir(base)
 assert V['plans']==V['qa']['checked_plans']==78 and V['units']==26724 and V['provisions']==core['facts']['provisions'] and all(t['qa_complete'] for t in T)
 for name in ('edge','overlay'):assert D(layer+'/qa/'+name+'.json')['receipt']==D(layer+'/qa/current.json')['sha256']
 import judgments
 judgments.apply({'types':T})
 core['types'].extend(T);core[layer]=V;core['facts']['rows']+=V['rows'];core['facts']['definition']+=' plus '+title+' event rows; layers overlap on both cases and roles.'
 V['sample_cpu_note']='Incremental audit log + last Lean, overlay & edge check; excludes previous incremental replay/edge cache fill and deck generation.'
 V['controls']={'local_positive_twin_pairs':5 if six else 8,'lean_agreements':10 if six else 23,'not_a_kit_pass':True}
 import rate as r
 r.root=root/'broad/blind';Q={};A={i:s for i,s in r.labels()[0].items() if 'X' not in s}
 J=r.get('joins.json');deck=r.get('deck.json');layers=[D(x+'/qa/union.json') for x in (('extra','literal','locus')+(() if six else ('transit',)))];ext=layers[-1]
 for i in A:
  q=set(deck[i-1]['questions'])|set(J['questions'].get(str(i),[]))
  for z in layers:q.update(z['question'][str(i)])
  Q[i]=q
 gs=D(layer+'/qa/languages.json');cls=ext['classes']
 for t in T:
  k=t['type'];gr={g.split('|',1)[-1]:v for g,v in gs.items() if g.startswith(k+'|')};mg={l for l,v in gr.items() if v['machine_gate']=='machine'};rg=set(t.get('reader_facts',{}).get('n60_pass',[]));assert rg<=mg
  t['lang_filter']={'machine_only_pass':sorted(mg-rg),'insufficient_or_failed_machine':sorted(set(gr)-mg),'reader_and_machine_pass':sorted(rg),'questions_in_passing_languages':sum(gr[l]['questions'] for l in rg)}
  t.update(real=t.get('top100',{}).get('real',0),read=t.get('top100',{}).get('read',0));t.update(cpu_s_million_screened=V['cpu_seconds_per_million_screened'],facts_accuracy_basis='machine operand & file gate over all samples; masked reading separate',proven_applications=0,review_decisions=dict(supported=t['real'],hold=t['read']-t['real']))
  if k not in cls:t['recall_basis']='unmeasured';continue
  x=cls[k];v=ext['stats'][k];t.update(**v,abstain_when_applies=round(1-v['share'],5),of='tuned short-panel provisions with '+r.names[x]+'; co-location only; '+ext['note'])
  for key,gate in [('machine',mg),('reader',rg)]:
   t[key+'_lang_recall']=r.conf(A,{i:{x} for i,q in Q.items() if k in q and deck[i-1]['lang'] in gate},x)['recall']
 U=core['blind']['union'];by={t['type']:t for t in core['types']};C={**(U['classes'] if six else core['locus']['union']['classes']),**cls}
 def combine(keys=(),include=True):
  obs={}
  for i,qs in Q.items():
   lang=deck[i-1]['lang'];f=set()
   for k in qs:
    if k not in C or not include and k in cls:continue
    if keys and not any(lang in by[k]['lang_filter'][z] for z in keys):continue
    f.add(C[k]);
    if k=='fbwindow':f.add('T')
   obs[i]=f
  return {x:r.conf(A,obs,x) for x in r.types}
 assert combine(include=False)==(U['post'] if six else core['locus']['union']['pre_gates'])
 V['union']=dict(pre_gates=combine(),machine=combine(['machine_only_pass','reader_and_machine_pass']),reader=combine(['reader_and_machine_pass']),classes=C,note=ext['note']+' G uses are not definitions; co-location only. A separate sensitivity estimate omits V6/7 (blind.union).')
 V['remaining']=dict(of='all submitted questions in '+title,entered=sum(t['questions'] for t in T),after_literal_or_index=0,smt=0,unsupported=V['abstentions'])
 core['anchor']=D('anchor/scope.json');assert core['anchor']['plans']['v6']==78
 if (root/'anchor/joined.json').exists():core['anchor']['trees']=D('anchor/joined.json')
 return core
