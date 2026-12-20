"""Round-trip interface checks, NOT a test of extraction accuracy or independent readers."""
import json
from bridge import *
from route import lock,run_locked,keys
from theory import assess
from copy import deepcopy

def mkdoc(ref,s,lang='en'):return dict(ref=ref,text=s,sha=sha(s),lang=lang)
def mock(k,i=1):
 rows=controls(k)[i];shape=cast(k,rows);docs=[];groups=[];grid=[];refs=[]
 for j,(g,r) in enumerate(zip(shape,rows)):
  left=[];right=[]
  for a,((name,t),s) in enumerate(zip(g,r)):
   prefix='' if k in ('body','brackets') else 'Test § '+name+': '
   n=len(docs);docs.append(mkdoc('synthetic record '+str(n),prefix+s))
   left.append(dict(role=name,at=[n,len(prefix),len(prefix+s)],quote=s,read='as-is'))
   right.append([name,s,n,len(prefix.encode()),len((prefix+s).encode())]);refs.append(n)
  groups.append(left);grid.append(right)
 basis=dict(refs=refs,because='Postulated for the test only.')
 common=dict(task=k,record=digest(docs),scope=T[k]['requires'],basis=basis,units='test units',open=[])
 a=dict(by='simulated index',groups=groups,**common);b=dict(by='simulated writer',grid=grid,**common)
 d=dict(type=k,source='synthetic test',id='demo',docs=docs,annotation=a,transcript=b)
 if k in joined:
  facts=dict(zip(keys,['worker','report','arrival','port','2025-03-01','hour','cargo']));facts.update(code='7')
  cond=[[['code','>=','1']]];block=[[['code','!=','0']]];restore=[[['code','=','7']]]
  def node(c,*a):return dict(when=c,unless=list(a),basis=basis)
  w=dict(facts=facts,support=dict.fromkeys(facts,basis),possible=cond,feasibility=basis,open=[],priority=basis,orders=[],sides=[])
  trace=dict(facts=facts,possible=cond,open=[],orders=[],rules=[])
  for r in (refs[1::2] if k=='precedence' else [0,len(rows[0])]):
   ends=['2025-02-28','2025-03-01'];event={f:facts[f] for f in keys}
   side=dict(event=event,source=r,version='v1',authority='authority',guard=node(cond,node(block,node(restore))),terms=basis,coverage=basis,binding=basis,force=basis,**{'from':ends[0],'to':ends[1]})
   w['sides'].append(side);trace['rules'].append([list(event.values()),'v1','authority',r,*ends,[[restore,0],[block,1],[cond,1]]])
  a['world']=w;b['trace']=trace
 return json.loads(canonical(d))

def receipt(c):return dict(reader='simulated card reader',receipt=c['receipt'],faithful=True)
def mustfail(d):
 try:grounded(d)
 except Exception:return
 raise AssertionError('accepted broken translation')

def test(k):
 for i in (0,1):
  d=mock(k,i);c=grounded(d);l=lock(dict(c,approval=receipt(c)))
  assert run_locked(l)['check_result']==bool(i)
  for action in ('role','offset','value','anchor','hash','author','scope','basis','open','alias'):
   s=deepcopy(d);a=s['annotation'];b=s['transcript'];v=b['grid'][0][0]
   if action=='role':v[0]+='X'
   if action=='offset':v[-1]+=1
   if action=='anchor':a['groups'][0][0]['at'][1]+=1
   if action=='value':v[1]+='0'
   if action=='hash':s['docs'][0]['text']+=' '
   if action=='alias':b['by']=a['by'].upper()+' '
   if action=='author':b['by']=a['by']
   if action=='scope':b['scope']=''
   if action=='basis':a['basis']['refs']=[-1]
   if action=='open':a['open']=['unclear']
   mustfail(s)
 if k not in joined:return
 for action in keys+['date','returned','blocked','condition','order','proof','feasibility','terms','empty']:
  s=deepcopy(d);w=s['annotation']['world'];a=w['sides'][1]
  if action in keys:a['event'][action]='other'
  if action=='terms':a['force']=dict(a['force'],refs=[0])
  if action=='empty':a['guard']['when']=[];s['transcript']['trace']['rules'][1][-1][-1][0]=[]
  if action=='date':a['to']='2025-02-28'
  if action=='returned':a['guard']['unless'][0]['unless']=[]
  if action=='blocked':a['guard']['unless']=[]
  if action=='condition':a['guard']['when'][0][0][-1]='10'
  if action=='order':w['orders']=[dict(over=1,ground='later',source=1,guard=a['guard'],why=w['priority'])]
  if action=='proof':s['transcript']['trace']['rules'][0][-1][-1][-1]=0
  if action=='feasibility':w['possible'][0][0][-1]='8'
  mustfail(s)

def bundle():
 d=mock('duties');v=dict(evidence=d,approval=receipt(grounded(d)))
 a=dict(readings=['r'],variants={'r':v},case=digest([d['type'],d['source'],d['docs']]))
 def calc(b):return assess(b,False)
 r=calc(a);assert 'lead' in r['answer'],r
 def close(a):
  rec={k:lock(dict(grounded(m['evidence']),approval=m['approval']))['sha256'] for k,m in a['variants'].items()}
  a['closed_by']=dict(reader='synthetic',receipt=digest([a['case'],rec]),grounds=d['annotation']['basis'],exhaustive=True)
 close(a);assert 'robust' in calc(a)['answer']
 a['readings'].append('s');assert calc(a)['answer']=='unknown'
 x=deepcopy(d);h=x['annotation']['groups'][1][0];h.update(read='interpret',reason='Change for test only',**{'as':'must'});x['transcript']['grid'][1][0][1]='must'
 a['variants']['s']=dict(evidence=x,approval=receipt(grounded(x)));assert calc(a)['answer']=='unknown';close(a);assert 'lead' in calc(a)['answer']
if __name__=='__main__':
 for k in L:test(k)
 print('paired transcription checks',len(L),'event checks',len(joined));bundle();print('finite reading bundle OK')
