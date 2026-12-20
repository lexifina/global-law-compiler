from sweep import *
from tempfile import TemporaryDirectory
from strong import ask

def refuse(fn,*args):
 global n
 try:fn(*args)
 except ValueError:n+=1
 else:raise AssertionError
n=0
with TemporaryDirectory(dir='.') as tmp:
 root=tmp+'/run95';rc.local=Path(tmp)/'.cache';rc.macfile=rc.local/'secret'
 folder=Path(root)/('a'*28+'-'+'8'*12);folder.mkdir(parents=True)
 done=folder/'done.json';f=folder/'rules.parquet'
 args={'need':['timing'],'provides':['timing']}
 def save(a):
  ans=ask('E','meaning',**a);st=ans['status'];q=dict(kind='E',op='meaning',status=st,args=a,answer=ans,links=[['s','effect',0,4]])
  rows=[dict(act='a',kind='rule',op='s',status='tree',payload='{}'),dict(act='a',kind='E',op='meaning',status=st,payload=json.dumps(q))];pq.write_table(pa.Table.from_pylist(rows),f)
  return rows
 rows=save(args);v={'release':'p2','sig':'x','cc':'xx','path':'dummy','counts':dict(kind_E=1,typed=1,asked_provisions=1)};done.write_text(json.dumps(v));ver=version()
 with rc.lock() as key:
  def run(k=key,v=ver):return scan([root],k,v)
  x,y,z,c=run();x2,y2,z2,c2=run()
  for a in (x,x2):del a['t']
  assert x==x2 and y==y2 and z==z2 and c=={'fresh':1} and c2=={'hits':1} and x['answers']==dict(clear=1) and x['tree_asked']==x['questions']==1 and y
  p,=rc.local.glob('p2-*');orig=p.read_bytes();p.write_bytes(orig[:-2]);refuse(run);p.write_bytes(orig)
  refuse(run,b'\0'*32);refuse(unpack,key,'not the original id',orig);refuse(scan,[root,root],key,ver)
  v['counts']['kind_E']=0;done.write_text(json.dumps(v));refuse(run)
  v['counts']['kind_E']=1;v['counts']['asked_provisions']=0;done.write_text(json.dumps(v));refuse(run)
  v['counts']['asked_provisions']=1;done.write_text(json.dumps(v))
  rows[1]['status']='candidate';pq.write_table(pa.Table.from_pylist(rows),f);refuse(run)
  rows=save(dict(need=['timing'],provides=['other']));a,b,d,e=run();assert a['answers']==dict(candidate=1) and a['candidates']==1 and e==dict(fresh=1) and b!=y
  assert run(key,'later')[3]==dict(fresh=1)
  v['release']='hold';done.write_text(json.dumps(v));assert run()[0]['countries']==0
assert n==7
print('ok warm/cold, altered status/counts/cache/key/duplicate blocked',n,'release/version/changed input checked')
