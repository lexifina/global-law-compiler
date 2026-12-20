"""proofimp-z3-20261217-1105. Review originals only."""
from consumers import json,plain,probe,pc
run='proofimp-z3-20261217-1105'

def verify(e,x,y,sign):
 assert e['op']=='unique' and (e['x'],e['y'])==(x,y) and type(e['x'])==type(e['y'])==int
 f=plain(x,y);assert f is sign is e['b'] and e['answer']==('unsat' if f else 'sat')
 assert e['box']==e['erased']=='sat' and e['drops']==['sat']*3
 assert sorted(e['core'])==(sorted(['a != b',f'a == {x}',f'b == {y}']) if f else [])
 d,=e['double'];r,=e['routing'];assert d['status']==d['second']==r['attempt']==e['answer']
 assert d['drop']==d['erased']==['sat']*2 and sorted(d['core'])==(['bound0','bound1'] if f else [])
 assert d['slots']==[f'{x} == slot_0',f'{y} == slot_1']

def attack(e,x,y,f,parser):
 verify(e,x,y,f)
 for bad in [dict(e,x=x+1),dict(e,y=y+1),dict(e,op='same'),dict(e,b=not f),dict(e,b=not f,answer='sat' if f else 'unsat')]:
  try:verify(bad,x,y,bad['b'])
  except AssertionError:pass
  else:raise AssertionError('accepted mutation')
 drops=[]
 for i,(a,b) in enumerate([(y+1,y),(x,x+1),(x,y)] if f else [(x,y)]*3):
  facts=[a==x,b==y,a!=b];assert all(facts[:i]+facts[i+1:]) and facts[i]!=f
  drops.append(dict(remove=['a=x','b=y','a!=b'][i],witness=[a,b],changed=f))
 free={'left':[(y,y),(y+1,y)],'right':[(x,x),(x,x+1)],'both':[(0,0),(0,1)]}
 assert all([plain(*p) for p in seq]==[True,False] for seq in free.values())
 # Text-level tests through the pinned peer parser, not statutory readings.
 trials=[]
 for pred in [False,True]:
  for seq in [(x,x+int(not pred)),(y+int(not pred),y)]:
   t=probe(parser,seq,0);assert t['arg']==[seq] and t['decision']==pred and plain(*seq[::-1])==pred
   trials.append(dict(t,predicted=pred,reject_swapped=(t['decision']!=(not pred))))
 # Keeping the same raw labels but changing marker peer indentation or focus changes applicability.
 t=probe(parser,[x,y],0);assert t['decision']==f and t['arg']==[(x,y)]
 def hidden(text):
  r=parser(dict(kind='List numbering',offset=0,end=t['span'][1],why='('+str(x)+')',cc='',lang=''),text)
  assert not r['arguments'];return text
 excluded=[hidden(t['text'].replace('\n','\n ')),hidden(t['text'].replace('. ',') ',1))]
 return dict(drops=drops,free=free,twins=trials,synthetic=t,peer_change_no_pair=excluded,
             rejected=['x drift','y drift','wrong op','wrong sign','sign + answer changed against pinned query'])

def review(q,a,fixture,alias,links,parser):
 i=q['id'];x,y,f,anchor=fixture;phase='dev' if 'dev' in i else 'test'
 e=json.loads(a['evidence']);c=json.loads(a['composition'])
 assert 'detect:'+e['id']==i and json.loads(a['statement'])==[x,y,'unique']
 assert q['query']==[e['answer']] and c['result']==e['answer'] and c['reading']=='Supplied'
 ev=attack(e,x,y,f,parser);rep=alias.setdefault(tuple(sorted((x,y))),i)
 trace={k:links[k,pc.norm((x,y),k=='symmetric')] for k in [phase,'joint','symmetric']}
 word=(f'Both operands are {x}. A different right operand is impossible with both pins, so the duplicate bit is on. Each deletion permits a solution.' if f else
       f'The left operand is {x} and the right operand {y}. They already differ, so the duplicate bit is off. No deletion destroys that witness.')
 seen=trace['joint'];n=seen['calls_in_rows'];j=seen['single_flip_detected'];worst=seen['max_fault_flips']
 word+=f' In the pooled output test, negating this ordered key alone changes {j} of {n} containing rows. '+('It flips in the largest undetected change.' if worst else 'Even joint changes cannot hide its reversal.')
 ev.update(id=i,fixture=anchor,flag=f,background=[x,y],alias=rep,consumer=trace,words=word)
 def angle(verdict,attack,result):return dict(reviewer=run,scope=i,verdict=verdict,attempt=attack,result=result,evidence='evidence.jsonl#'+i)
 angles=dict(faithfulness=angle('block','Compare both signs with generated example; trace origin in detect/replay.py:14-28; vary peer style.',word+' Expected sign from zcheck, no independent binding. Same labels can supply no pair.'),
    reuse=angle('block','Look up op[unique] in register/credit.py:17 and quotient transposes within group.','Existing direct equality suffices; first symmetric ID '+rep+'. detect:same op0 has opposite flag.'),
    generality=angle('block','Drop each conjunct and release one/both values including zero.','Each release allows both flags. Original asks about exactly one pair.'),
    robustness=angle('changes needed','Transpose, swap controls, invert output inside actual OR groups.',f'Transpose stable, swaps detected. Pooled single inversion changes {j} rows; maximum hidden fault includes key: {worst}.'),
    scope=angle('block','Remove solver, reconstruct final consumer masks using register direct lambda.','Neither the supplied pair nor any masked output needs a solver; no reading certified.'))
 m=dict(original_id=i,new_id=None,before=q,after=q,action='retire',angles=angles,original_codes=q['original'],
   change='Route to existing plain Nat equality; attach generated fixture spans, erasures, peer controls and consumer sensitivity.',
   why='Two pinned operands and a solver-generated expectation. No independent readings or unknown legal input; missing gates stand.')
 return ev,m
