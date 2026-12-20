"""Gate against signed delivered batches, current standard lookup and original historical manifest."""
from channel import *
import patch
sys.path.insert(0,'../consumer')
consumer=Path('../consumer').resolve()
def grade():
 orig=Path.cwd();os.chdir(consumer);import run
 v=run.audit();assert v['exe']==EXE
 os.chdir(orig);ids=[q['id'] for q in v['functions'].values()]
 r=subprocess.run([sys.executable,'-B','../../proofs/standard/lookup.py',*ids],capture_output=True,check=True,timeout=120)
 qs=[json.loads(l) for l in r.stdout.splitlines()];assert {q['id'] for q in qs}==set(ids)
 for q in qs:assert q['version']=='v3' and not q['failed'] and q['excellent'] and q['q']>=80
 return dict(lookup=qs,j8=v)
def fold():
 root=Path('../transit');exe=consumer/'steps';acc=Counter();hits=Counter();parts=[];ids=set()
 for i in range(78):
  b=f'b{i:03d}';p=Path('part')/(b+'.json');a=read(p);idx=read(root/'index'/(b+'.json'));roll=read(root/'roll'/(b+'.json'))
  rp=patch.pin(Path('../trfix'),b,exe,'delivered') if b in {'b008'} else pin(root,b,exe,'delivered')
  assert a['pin']==rp and a['pin']['marker']==idx['status'][0] and idx['status'][1]==roll['stamp']
  for path,t in [('packets/'+b+'.tgz',1),('facts/'+b+'.tar',2)]:
   f=(root/path).stat();assert [f.st_size,f.st_mtime_ns]==idx['status'][t]
  sig=sorted([r[0],r[1],r[-1]] for r in idx['units']);assert sha(json.dumps(sig).encode())==a['sig']
  assert a['units']==len(sig)==len(roll['rows'])
  q=Counter();h=Counter();c=Counter()
  for d in roll['rows']:
   assert d['version']==rp['version'];q.update({k:z for k,z in d['formal']['questions'].items() if k.split('|')[0] in types.values()});h.update({k:z for k,z in d['hits'].items() if k in types.values()});c.update(d['formal']['facts']);ids.add((d['unit'],d['part']))
  assert q==a['q'] and h==a['hits']
  for kind,k in types.items():assert c[kind]==a['count'].get(kind,0) and a['count'].get(kind+'+',0)==h[k]
  parts.append(H(p));acc.update(a['count']);acc.update({k:a[k] for k in ['cpu','native_cpu','units','memo_keys']});hits.update(h)
 assert acc['units']==len(ids)==26724
 return dict(totals=acc,hits=hits,digest=sha(''.join(parts).encode()),n=len(parts),binding=grade(),method='Negated Juris.dupTest [x,y] tests inequality (word, pointer, year width). Juris.jumps [value,lower+1] iff value<lower on integers. Direction uses incremented lower bound. Memo by exact integer pair per plan. No fact, hash, unit or input interpretation theorem. Exact multiset comparison to all stored hits. No policy outcome.')
if __name__=='__main__':
 if sys.argv[1:]:print([a['q'] for a in grade()['lookup']])
 else:
  v=fold();saved('all.json',v);print(v['totals'])
