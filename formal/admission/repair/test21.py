from match21 import *
from tiers import base,partition,dump
from copy import deepcopy

def neg(q):
 k=q['template'];v=deepcopy(q);r=v['rules'];n=123456
 if k=='chain':v['second']['start']=0
 if k=='bands':r['rows'][0][1]=n
 if k=='limits':r['a'][0][1]=n
 if k=='impossible':r['rows'][1][0]=n
 if k=='clocks':r['a']['amount']=n
 if k=='outcomes':r['rows'][0]['when'][1]=n;r['rows'][1]['when'][0]=n+1
 try:bind(v)
 except Reject:return
 need(False,'accepted altered')
if __name__=='__main__':
 tests=['quarenta e oito horas','48 valandas','48 godzin','forty-eight hours','nelikümmend kaheksa tundi','keturiasdešimt aštuonias valandas']
 for s in tests:
  for t,n in [(s,48),('— '+s+'\n',48),('— 25 hours',25),('— 25 hoursx',None)]:
   v=scan(dict(key=H(t.encode()),text=t));a=[x for x in v['fields']if x['role']=='quantity'];need([x['value']for x in a]==([dict(n=n,unit='h')]if n else[]),'scanner')
   for f in a:need(H(t.encode()[f['start_byte']:f['end_byte']])==f['span'],'bytes')
 d={x['id']:x for x in base()};out=[];seen={o['id']for n in ('','2','5','7','8','9','10','15all','16','17','19','19b','20')for o in json.load(open('overlay'+n+'.json')) if 'L014'in o['clear']}
 for x,q in items():
  i=x['id'];need(i not in seen and 'L014'in d[i]['codes'].split(),'collision');seen.add(i)
  if 'items'not in x:continue
  neg(q);out.append(dict(id=i,clear=['L014'],two_readings=True,used=False,search=False,reason='Conditional reading only. '+x['basis'],evidence=['READ21.md','freeze21.sha','match21.gz','read21.gz','read18.json','refs21.gz']))
 need(len(out)==53,'count');v,detail=partition(list(d.values()),{o['id']:o for o in out});print(v['sound'],v['strong']);print('6 surface forms, 6 layouts, 2 extra controls, 53 binds + 53 refusals')
 if not Path('overlay21.json').exists():dump('overlay21.json',out)
 need(out==json.load(open('overlay21.json')),'drift')
