"""Post-inspection tuple checks only. No independent law or admission review."""
import sys,json
sys.path.insert(0,'../tools')
import natpanel1 as panel
from credit import direct
plain=direct()
run='proofimp-z3-20261217-0920'
widths=(8,16,32,64)

def verify(x,y,e,expected):
 f=plain(x,y);assert panel.flag(x,y)==f;result='unsat' if f else 'sat'
 assert type(e['x'])==type(e['y'])==int and e['op']=='same' and (e['x'],e['y'])==(x,y)
 assert f is expected is e['b'] and e['box']==e['erased']=='sat' and result==e['answer']
 assert e['drops']==['sat']*3 and sorted(e['core'])==(sorted(['a == b',f'a == {x}',f'b == {y}']) if f else [])
 d,=e['double'];r,=e['routing'];assert d['status']==d['second']==r['attempt']==result
 assert d['drop']==d['erased']==['sat']*2 and sorted(d['core'])==(['bound0','bound1'] if f else [])
 assert d['slots']==[f'{x} == slot_0',f'{y} == slot_1']
 return f

def audit(q,a,example,first,regions):
 x,y,expected,anchor=example;i=q['id'];e=json.loads(a['evidence']);c=json.loads(a['composition'])
 assert 'detect:'+e['id']==i and json.loads(a['statement'])==[x,y,'same']
 f=verify(x,y,e,expected);assert q['query']==[e['answer']] and c['result']==e['answer'] and c['reading']=='Supplied'
 # Remove one conjunct at a time. Also exhibit both polarities on each unbound side.
 drops=[]
 for j,(u,v) in enumerate([(y,y),(x,x),(x,y)]):
  truth=[u==x,v==y,u==v];assert all(truth[:j]+truth[j+1:]) and truth[j]!=f
  drops.append(dict(remove=['a=x','b=y','a=b'][j],witness=[u,v],remaining_sat=True,answer_changed=f))
 free={'left':[(y,y),(y+1,y)],'right':[(x,x),(x,x+1)],'both':[(0,0),(1,0)]}
 assert all([panel.flag(*p)for p in l]==[False,True] for l in free.values())
 # Change one operand, keeping the other unchanged. Check predicted response including swapped twins.
 trials=[]
 for side,t in enumerate([y,x]):
  for pred in (False,True):
   p=[x,y];p[side]=t+(1 if pred else 0);obs=panel.flag(*p)
   assert obs==pred==panel.flag(*p[::-1]);trials.append(dict(side=side,inputs=p,predict=pred,observed=obs,swapped=not pred,swap_rejected=obs!= (not pred)))
 # Corrupt relation, expected value, copied value, and simultaneous labels.
 attacks=[dict(e,b=not f),dict(e,op='unique'),dict(e,x=x+1),dict(e,y=y+1),dict(e,b=not f,answer='sat' if f else 'unsat')]
 for bad in attacks:
  try: verify(x,y,bad,not f if bad['answer']!=e['answer'] else expected)
  except AssertionError:pass
  else:raise RuntimeError(i)
 pair=tuple(sorted((x,y)));alias=first.setdefault(pair,i)
 masks={str(w):panel.mask(1<<w,x,y) for w in widths}
 mismatch=f'The left value {x} differs from {y}; locking both leaves no equal pair, so the discrepancy flag is on.' if f else f'Both values are {x}. The equal pair is feasible, so the discrepancy flag is off; deleting a requirement cannot remove that witness.'
 ev=dict(id=i,fixture=anchor,background=[x,y],flag=f,words=mismatch,drops=drops,free=free,twins=trials,
         rejected=['wrong flag','different relation','left drift','right drift','coordinated flag and answer reversal'],masks=masks,alias=alias)
 def review(verdict,attempt,result):return dict(reviewer=run,scope=i,attempt=attempt,result=result,verdict=verdict,evidence='evidence.jsonl#'+i)
 angles=dict(faithfulness=review('block','Trace sign and guard via method.py and enrich.py; compare held fixture.',mismatch+' The same supplied tuple generates the example. No independent legal inputs.'),
  reuse=review('block','Search register/credit.py op[same] and group by unordered pair.','Direct x != y already implemented; first symmetric representative '+alias),
  generality=review('block','Remove each binding and the equality; erase values.','Both signs recoverable. '+('Each conjunct necessary for contradiction.' if f else 'No deletion changes SAT.')),
  robustness=review('changes needed','Transpose, reverse labels, narrow either input.','Transpose invariant; swaps caught. '+str(sum(v.count('1') for v in masks.values()))+' of 24 synthetic narrowing changes visible.'),
  scope=review('block','Can a fresh error be distinguished from a correct transcription?','No; keep computation as regression only.'))
 manifest=dict(original_id=i,new_id=None,action='retire',before=q,after=q,angles=angles,original_codes=q['original'],
    change='Use direct Nat discrepancy, retain fixture spans, polarity controls and width response; no solver admission.',
    why='A fixed comparison of a single supplied pair cannot verify its own extraction. Expected sign derived from solver; neither legal binding nor solver search.')
 for w,v in masks.items():
  for k in ['all','dev' if 'dev' in i else 'test']:regions[k][w].append(v)
 return ev,manifest
