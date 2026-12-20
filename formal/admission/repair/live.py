from streams import *
import os,subprocess
from collections import Counter
if not __debug__:raise RuntimeError('must check')
def data(f):return list(map(json.loads,gzip.open(f)))
def frozen():
 for n,h in [('prediction.sha','2a87903e0087807f6ed41df1f171a4c33baf8afe41bae64929ab90468f2ba108'),('cohort.sha','801ad71f924861199e3a40f4063c721d86736d339f826a274853dd2ba3ba7454')]:
  need(H(Path(n).read_bytes())==h,'freeze');subprocess.run(['sha256sum','-c','--quiet',n],check=True)
 for f,h in [('Literal','4f46d1717a87df77ce50591b68976e2c2ca955b899efeeaa7e8e422ffabe8fdc'),('Finite','eeb030dab5ee7b5f1d31033564edd09136dc238d8fa8e14e1c073c17a7cd5fc3')]:need(H(Path('Juris/'+f+'.lean').read_bytes())==h,f)
 need(H(Path(os.environ['L']).read_bytes())=='bf8d54e4714cc4b03d3f6bb34c83b7202b87e49c8bfcbff6895c085bb90ceb38','tool')
def param(d):return ' '.join([d['id']]+[','.join(map(str,d[k]))for k in ('a','b')])
def run(ds):
 req=''.join(param(d)+'\n'for d in ds);need(len(ds)==len(set(d['id']for d in ds)),'id')
 p=subprocess.run([os.environ['L'],'-j1','--run','Queue.lean'],input=req,text=True,capture_output=True,timeout=50)
 if p.returncode or p.stderr:raise ValueError((p.stdout[:500],p.stderr[:500]))
 output=p.stdout.splitlines();need(len(output)==len(ds),str(output[:2]))
 for d,line in zip(ds,output):
  i,t=line.split(' ');need(i==d['id']and re.fullmatch('[10]{8}',t),'key');bits=[b=='1'for b in t]
  need(bits==d['tags'],i);yield dict(id=i,request=param(d),answer=line,active=[x for x,b in zip(TAGS,bits)if b])
def route(rows):
 g={d['id']:d for d in data('pairs.gz')};need(set(g)=={v['id']for v in rows},'rows')
 for d in rows:
  tags=d['active'];i=d['id'];p=g[i];need(param(p)==d['request'],'different')
  code='opening'if 'absent'in tags else 'directional'if 'omitted'in tags else 'set'if 'lists'in tags else 'one more'if 'omission'in tags else 'sequence'if tags else 'unflagged'
  for receipt,l,r in p['links']:yield dict(receipt=receipt,left=l,right=r,call=i,priority=code,tags=tags)
if __name__=='__main__':
 frozen();a=list(run(data('pred.gz')));b=list(run(data('controls.gz')));r=list(route(a));print(len(a),len(b),len(r),Counter(d['priority']for d in r),Counter(t for d in r for t in d['tags']))
 replay('live.gz',a);replay('planted.gz',b);replay('review.gz',r)
