from feed import *
import tempfile,resource,subprocess,datetime
READER='9a4e36221176a39ca456c299d809afba25ac8f89a193d3433221f9e627fbe663'
def digest(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def current():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def runtime():
 return [time.monotonic(),time.process_time(),*(getattr(resource.getrusage(resource.RUSAGE_CHILDREN),k) for k in ['ru_utime','ru_stime'])]
def span(a,b):return dict(zip(['wall','python','lean_user','lean_sys'],[y-x for x,y in zip(a,b)]))
def reader():
 subprocess.run(['sha256sum','-c','--status','fixed.sha256'],check=True)
 exe=Path('reader').absolute();need(digest(exe)==READER,'different reader');return exe

def bench():
 exe=reader();checks={};when=current();print('start',when,flush=True)
 with tempfile.TemporaryDirectory(dir=Path.cwd()) as tmp:
  tmp=Path(tmp);a=runtime()
  with subprocess.Popen([exe],cwd=tmp,stdin=subprocess.PIPE,stdout=subprocess.PIPE) as p:
   with p.stdin as out:n=send(out)
   answer=p.stdout.read();need(p.wait()==0 and answer==b'parts 2048 rows 5261343\n','reader totals')
  b=runtime();print('processed',span(a,b),flush=True)
  for m in MOD:
   log=json.loads((REF/(m+'.bench.json')).read_bytes());need(log['mode']==m and log['program']=='08c8995e5ff9088456fc91457aa1a7fa4a7dd170d9c00c2f97298821439fdad8','wrong control')
   checks[m]={}
   for ext,key in [('wire','inputs'),('result','stdout')]:
    p=tmp/(m+'.'+ext);d=digest(p);size=p.stat().st_size;print(m,key,size,d,'equal',d==log[key],flush=True)
    need(d==log[key],'difference '+m+' '+key);checks[m][key]=[d,size]
  c=runtime();elapsed=span(a,b);total=span(a,c);need(digest(exe)==READER,'changed reader')
  for stats in [elapsed,total]:
   stats['per_million']=stats['wall']*1000000/n
   stats['core_h_per_million']=(stats['python']+stats['lean_user']+stats['lean_sys'])*1000000/n/3600
  row=dict(start=when,end=current(),provisions=n,parts=2048,reader=READER,process=elapsed,including_hash=total,equal=checks)
 Path('bench.json').write_text(json.dumps(row,sort_keys=True,indent=2)+'\n');print('done',row['end'])
if __name__=='__main__':bench()
