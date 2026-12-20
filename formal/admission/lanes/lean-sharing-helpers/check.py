from controls import *
import os
E=P(os.environ.get('RESULTS','evidence'))
assert __debug__
for line in (E/'olean.hash').read_text().splitlines():
 h,f=line.split();assert sha((E/f).read_bytes())==h
for line in (E/'dependencies').read_text().splitlines():
 h,f=line.split()
 if f.endswith('.lean') or f=='inputs':assert sha((D/f if f!='inputs' else P(f)).read_bytes())==h
assert (E/'kernel.log').read_text().splitlines()==['replaying '+m for m in 'Apps Calendar Steps Week Civil'.split()]
assert not any(re.search(r'\b(unsafe|sorry|admit|axiom|native_decide|ofReduceBool|implemented_by|extern)\b',s.read_text()) for s in D.glob('*.lean'))
axlines=re.findall(r"'([^']+)' depends on axioms: \[([^\]]*)\]",(E/'ax').read_text())
assert [n for n,_ in axlines]==ax and len(ax)==125
for n,l in axlines:assert set(re.split(r',\s*',l))<={'propext','Classical.choice','Quot.sound'}
assert (E/'native').read_bytes()==(E/'raw').read_bytes()
observed=(E/'raw').read_text().splitlines();assert len(observed)==len(cases)==888
for c,v in zip(cases,observed):
 exp=c['expected']
 if c['mode']=='sign':exp+=str(int(c['cert']))+str(int(c['h']))
 assert v==exp,(c,v)
signs=[c for c in cases if c['mode']=='sign']
assert len([c for c in signs if c['cert'] and c['h'] and c['expected']=='1'])==2
for h in ['h','cert']:
 assert sum(c[h] and c['expected']=='0' for c in signs)==2
cells=[c for c in cases if c['label'].startswith('cell')]
assert [x['label'] for x in cells if not x['domain']]==['cell1','cell67']
assert [x['label'] for x in cells if x['expected']!='-1']==['cell0','cell28','cell59','cell65']
held=[c for c in cases if c['label']=='held'];assert [int(c['expected']) for c in held]==[r['bit'] for r in rows]
assert len({tuple(c['args'][:3]) for c in held})==114
assert sum(int(c['expected']) for c in held)==4
for i in range(114):
 c,f,g,j=cases[4*i:4*i+4]; assert f['expected']=='0' and g['expected']=='1' and j['expected']==c['expected']
# Validate every variant against its expected scope and check unchanged controls.
changes={};vectors={}
for name,mode in dict(key='pick',upper='pick',passed='pick',forget='tree',merge='tree',shift='date',swapped='date',stable='date',invert='trace',noLimit='date').items():
 values=(E/(name+'.out')).read_text().splitlines();assert len(values)==len(cases)
 altered=[i for i,(a,b) in enumerate(zip(observed,values)) if a!=b]
 assert all(cases[i]['mode']==mode for i in altered)
 assert bool(altered)==(name!='stable')
 changes[name]=dict(total=len(altered),held=sum(cases[i]['label']=='held' for i in altered),first0=altered[:1]);vectors[name]=values
for i,c in enumerate(cases):
 if c['mode']=='date':
  if c['label']=='held':assert vectors['noLimit'][i]==observed[i]
  if c['label']=='clean':assert vectors['shift'][i]=='1'
  if c['args']==[1,2,30,0]:assert observed[i]=='-1' and vectors['noLimit'][i]!='-1'
assert any(c['expected']!=str(c['last']) for c in cells)
summary=dict(historical=len(ids),retired=len(ids),candidate='Transition.calendar',counted=0,checked_outputs=len(cases),axiom_reports=len(axlines),examples=len(rows),flags=sum(x['bit'] for x in rows),applications=len(set(x['key'] for x in rows)),mutants=changes,cellNoneEmpty=2,cellNoneNonempty=62,cellSome=4,controls=collections.Counter(c['mode'] for c in cases),strikes=collections.Counter(x['outcome'] for v in strikes.values() for x in v),scores='v3 history only')
print(json.dumps(summary))
