"""Inventory only. Verify upstream manifests and rerun source readers separately."""
from receipts import *
from contextlib import redirect_stdout
from io import StringIO
with redirect_stdout(StringIO()):import tally12 as t

def release():
 res=t.subset('L018')-t.acc['L018'];need(len(res)==187,'scope');ledger={};out=[]
 def add(i,status,reason):
  need(i in res and i not in ledger,'outside/duplicate '+i);ledger[i]=dict(status=status,reason=reason)
 for x in json.load(open('overlay15.json')):
  add(x['id'],'located',x['reason']);out.append(x)
 c=json.load(open('capture15.json'))
 need(c['span']==H(Path('span8.json').read_bytes()),'packet')
 for r in c['rows']:
  i=r['id'];note='T2 basis + Brazil normalized capture: '+r['type']+'; no credit for variant or reading';add(i,'located',note)
  out.append(dict(id=i,clear=['L018'],reason=note,evidence=['span8.json','capture15.json','capture15.py','MISSING15.md'],used=False,search=False,two_readings=False))
 for i,r in json.load(open('controls15.json'))['rows'].items():add(i,'synthetic',r['source'])
 for r in json.load(open('nation9.json'))['rows']:
  if r['deck']=='N6':add(r['id'],'no original','Spain: predecessor web cache deleted')
 for r in json.load(open('norm10.json')):
  if r['state']=='scope exclusion':add(r['id'],'scope','heading w11')
 a={(x['channel'],x['id']):x['reason']for x in map(json.loads,gzip.open('link.gz'))if 'reason'in x and x['channel']in ['w01','w06','w07']}
 for r in json.load(open('wave5.json')):
  if r.get('reason')!='not staged':continue
  i=r['id'];w,_,n,*_=i.split(':');why=a[w,n];need(why in ['scope','out of scope','heading'],'wave');add(i,'scope',why+' '+w)
 for f in ['held.gz']+['panel-'+x+'-'+y+'.gz'for x in 'AB'for y in ('practice','final')]:
  for m in map(json.loads,gzip.open(f)):
   if m['id']in res and m.get('reason')in ['heading','scope exclusion']:add(m['id'],'scope','held heading' if f=='held.gz'else'public challenge excluded')
 need(set(ledger)==res,'remainder:'+str(len(res-set(ledger))))
 need(collections.Counter(x['status']for x in ledger.values())==dict(located=45,scope=96,synthetic=44,**{'no original':2}),'coverage')
 return ledger,out
if __name__=='__main__':
 l,o=release();print(collections.Counter(r['reason'] for r in l.values()if r['status']=='scope'),len(o))
 for name,v in [('ledger15',l),('overlay15all',o)]:
  p=Path(name+'.json');s=json.dumps(v,sort_keys=True)+'\n'
  if sys.argv[1:]==['write']:p.open('x').write(s)
  else:need(s==p.read_text(),'drift')
