import tempfile,subprocess,sys,hashlib,json,os,gzip
from pathlib import Path
if Path(sys.path[0]).name=='text_work':sys.path.pop(0)
from pathlib import Path
import pyarrow as pa, pyarrow.parquet as pq
base=Path(__file__).resolve().parent.parent
sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
with tempfile.TemporaryDirectory(dir=base/'text_work') as home:
 root=Path(home);plan=root/'plan';data=root/'data';out=root/'out';u=data/'p1'/'a';u.mkdir(parents=True)
 def table(f,**cols):pq.write_table(pa.table(cols),u/(f+'.parquet'))
 table('acts',act_id=['Z'],title=['Avis'],language=['fr'],corpus_path=['a'],official_url=[''])
 table('levels',act_id=['Z'],level=['acts'])
 table('provisions',act_id=['Z']*3,prov_id=['Z#1','Z#2','Z#3'],text=['mardi 18 octobre 1995','mercredi 18 octobre 1995',' '])
 (u/'META.json').write_text('{}')
 r=dict(part='p1',unit='a',cc='FR',path='p1/a',approved=True,levels={'acts':3},hashes={x.name:sha(x) for x in u.iterdir()})
 def case(rows,expected,exists=False):
  plan.write_text(json.dumps(rows));p=subprocess.run([sys.executable,str(base/'joint_daily.py'),'--plan',str(plan),'--data',str(data),'--out',str(out)],capture_output=True,text=True)
  if expected:assert p.returncode and expected in p.stderr and out.exists()==exists,(expected,p.stdout,p.stderr[-500:])
  else:assert not p.returncode,p.stderr;print(p.stdout.strip())
 for change,err in [({'approved':False},'approval'),({'levels':{'acts':-1}},'levels'),({'levels':{'acts':2}},'total'),({'path':'../a'},'identifier'),({'path':'/p1/a'},'relative path'),({'path':'sealed/x'},'identifier'),({'hashes':dict(r['hashes'],**{'META.json':'0'*64})},'source hash')]:case([dict(r,**change)],err)
 case([r,r],'duplicate');s=data/'sym';s.symlink_to(u);case([dict(r,path='sym')],'symlink');s.unlink()
 case([r],None);x=json.loads((out/'receipt.json').read_text());z=x['receipts'][0];f=out/z['file']
 assert x['plan_sha256']==sha(plan) and z['sha256']==sha(f) and x['quarantine'] and z['hits']=={'nc-02':1} and 'nc-03' not in x['active']
 assert z['counts']==[['acts','fr','',2],['acts','fr','empty',1]] and json.loads(gzip.open(f).read())['prov']=='Z#1'
 case([r],'destination',True);print('OK synthetic positive, clean twin, whitespace; 10 rejections; active',len(x['active']))
