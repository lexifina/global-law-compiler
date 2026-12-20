from verify16 import *
from pathlib import Path
import span16 as s

def questions():
 locks={p:k for k,p in (l.strip().split() for l in open('locks16.sha'))};rows={x['id']:x for x in load('map22.gz')};seen=set()
 for f in ['formal.locks.gz','tests.locks.gz','uk.lock','un.lock']:
  p=Path('../../waves/w09')/('field' if f=='formal.locks.gz'else'formal')/f;need(H(p.read_bytes())==locks[f],'lock bytes')
  for v in (load(p)if f.endswith('gz')else [json.load(open(p))]):
   r=v[0]if type(v)==list else v;i='kit:'+r['receipt']
   if i not in rows or i in seen:continue
   need(receipt(r)==i,'id');seen.add(i);yield i,r['question']
 need(len(seen)==len(rows)==254,'coverage')

def verify():
 controls();s.reads={}
 for r in load('read22.gz'):
  validate(r);s.reads[r['source']['sha256']]=r
 route={x['id']:x for x in load('route4.gz')};rows={x['id']:x for x in load('map22.gz')};views={x['key']:x['ref']for x in load('refs22.gz')}
 for i,q in questions():
  x=dict(id=i,w='w09',status='blocked',reported=route[i]['reported'],decision='hold');need(route[i]['family']=='kit:'+q['template'],'family')
  try:
   if 'reason'in rows[i]:raise Reject(rows[i]['reason'])
   w=Window(q['doc']);d=w.d;ref=dict(file=d['file'],**anchor(d,w.b));k=rows[i]['keys'][0]
   need(views[k]==ref and H(json.dumps(ref,sort_keys=True).encode())==k,'anchor');x['ref']=ref
   cite(w,q,x);need(strict(x,w,q)=='numeric only','type');x['reason']='numeric equality only'
  except Reject as e:x['reason']=str(e)
  yield x
if __name__=='__main__':
 data=list(verify());print(collections.Counter((x['status'],x['reason'])for x in data))
 if sys.argv[1:]==['emit']:need(not Path('verify22.gz').exists(),'frozen');write('verify22.gz',data)
 need(data==list(load('verify22.gz')),'replay')
