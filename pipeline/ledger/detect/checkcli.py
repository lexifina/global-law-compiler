"""Integration checks with synthetic texts only. Writes temporary files under this workspace."""
from common import *
import subprocess,sys,tempfile,gzip

def check(root):
 f=root/'cases.jsonl';sub='custom/cases';prev=root/'prev';current=root/'cur';ref=root/'ref'
 def write(path=f,update=False,add=False,url='https://example.org/law1'):
  txt='On Tuesday 14 June 2020, the the fund shall is dissolved.'
  child=dict(prov_id='sec1',text=txt)
  changes=dict(prov_id='sec2',text='The three (4) conditions shall apply.' if not update else 'The the conditions apply.')
  data=[dict(act_id='abc',title='Locations Act',language='en',level='acts',official_url=url,children=[child,child,changes]+([child] if add else []))]
  for ti in ('Tax Act','Private Act','Other'):
   data.append(dict(act_id=ti,prov_id='skip',level='acts' if ti!='Other' else 'courts',title=ti,text=txt,language='en'))
  path.write_text(''.join(json.dumps(x)+'\n' for x in data))
 def run(out,*args,cmd='detect-wide',path=f,status=0,cc='xx'):
  a=subprocess.run([sys.executable,cmd,'--tree',str(path),'--out',str(out),'--cc',cc,*args],capture_output=True,text=True)
  assert a.returncode==status,(a.stdout,a.stderr)
  if status:return a.stderr
  q=out/sub
  return json.load(open(q/'done.json')),gzip.open(q/'hits.gz','rb').read(),a.stdout
 a=subprocess.run([sys.executable,'detect-wide','--registry'],check=True,capture_output=True,text=True);reg=json.loads(a.stdout);assert len(reg['registry'])==10
 write();d,h,msg=run(prev);assert d['n']==5 and len(h)>0 and d['reused']==0 and d['version']==reg['release']
 assert {j:k for _,_,j,k in d['counts']}=={'tax':1,'personal':1,'scanned':3}
 e,j,msg=run(prev);assert d==e and h==j and 'unchanged' in msg
 e,j,_=run(prev,'--recheck');assert j==h and e['reused']==3
 write(update=True,add=True,url='https://example.org/law2');e,j,_=run(current,'--previous',str(prev));b,k,_=run(ref)
 assert j==k and b['hits']==e['hits'] and e['reused']==3 and b['reused']==0 and j!=h and b'/law1' not in j and b'/law2' in j
 (current/sub/'done.json').unlink();e,j,_=run(current);assert not e['reused'] and j==k
 # The previous loader has a different release id, so reject its cache.
 a,_,_=run(prev,cmd='detect-next');assert a['version']!=d['version']
 e,j,_=run(prev);assert e['reused']==0 and j==k
 path=root/'alternate.jsonl';write(path);e,j,_=run(current,'--unit','cases',path=path);assert not e['reused'] and j==h
 e,j,_=run(current,'--unit','cases',path=path,cc='yy');assert not e['reused'] and j!=h
 assert 'ValueError' in run(ref,'--unit','..',status=1)
 (root/'SEALED.md').touch();assert 'restricted' in run(ref,status=1)
 result=dict(at=now(),version=d['version'],base_hits=len(h.splitlines()),updated_hits=len(k.splitlines()),before=hashlib.sha256(h).hexdigest(),after=hashlib.sha256(k).hexdigest(),passed=['registry','policy','unchanged','recheck','updated URL and text and cardinality vs independent fresh output','incomplete receipt','release changed','path changed','country changed','unit traversal','restricted'])
 return result
if __name__=='__main__':
 with tempfile.TemporaryDirectory(dir='.') as tmp:r=check(Path(tmp))
 print(r);put('bench/checkcli.json',r)
