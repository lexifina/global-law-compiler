from pathlib import Path as P
import collections,subprocess as sp,sys,copy,hashlib,os,json
r=P('proofs/register').resolve();os.chdir('compose');sys.path.insert(0,'.');from reviewv3 import saved,dump
from hints import annotate
H=lambda b:hashlib.sha256(b).hexdigest();D=copy.deepcopy
files=[P(t)for t in 'Compose.lean Lia.leanpart Split.leanpart Witness.leanpart Driver.leanpart'.split()];pins={str(p):H(p.read_bytes())for p in files+sorted(P().glob('*.py'))+sorted(P('v3').glob('*.proof.gz'))};assert pins['Driver.leanpart'].startswith('6d8712e84')
code=r/'Split45.lean';code.write_text('import Lean.Data.Json\n'+''.join(p.read_text()for p in files));wire=[];obs=[]
z=list(saved())[2];a=z['answers'][1];assert z['meta']['act_id'].endswith('2014200333') and a['question']['kind']=='support'
d=dict(program=dict(atoms=z['atoms'],background=[z['component'][str(i)]for i in range(7)]),background=z['background'],questions=[a]);h=annotate(d)
def trial(name,want,m=h,e=d):
 s=dump(e)+'\n'+dump(m)+'\n';wire.append(s);obs.append(dict(case=name,want=want,pin=H(s.encode())))
trial('orig',True)
for k in h:
 assert h[k]['value']==3
 for cut in [*range(-4,11),-10**65,10**69]:
  m=D(h);m[k]['value']=cut;trial(k+' cut '+str(cut),cut==3,m)
 for side in ('lo','hi'):
  for i,(index,c)in enumerate(h[k][side][0]):
   m=D(h);m[k][side][0][i]=(index,0);trial(k+side+' drop '+str(i),False,m)
  for i,pairs in enumerate([[(10**49,0)],[(1,-1)],[(0,1),(0,-1)],[(0,0)],[(1,0)]*20]):
   m=D(h);m[k][side][0].extend(pairs);trial(k+side+' pad '+str(i),i>=3,m)
 for i in (1,10,10**20):
  m=D(h)
  for side in ('lo','hi'):m[k][side][0]=[(j,c*i)for j,c in reversed(m[k][side][0])]
  trial(k+' rescale '+str(i),True,m)
# Mutate formula only: >= instead of > and >= instead of > either gives concrete solution. Witnesses later may also be invalid; rejection must be in 0:positive.
for i in (27,29):
 e=D(d);e['program']['atoms']['a'+str(i)]['op']='>=';trial('feasible '+str(i),False,h,e)
for n in range(5,40):
 p=(n+1)//2;low=p//2+1
 if 3*low<n:
  e=D(d);e['program']['atoms']['a24']['value']=n;trial(f'feasible n={n},p={p},yes={low}',False,h,e)
x=sp.run(['timeout','65',os.path.expanduser('~/.elan/bin/lean'),'+leanprover/lean4:v4.35.0','-j1','-DwarningAsError=true','--run',str(code)],input=''.join(wire),text=True,stdout=sp.PIPE,stderr=sp.STDOUT);print(x.returncode,x.stdout[:690]);lines=x.stdout.splitlines()[-len(obs):];assert lines[0].startswith('CHECKED-FORMULAS 1 ')
for i,(a,l)in enumerate(zip(obs,lines,strict=True)):
 u,n,res=l.split(' ',2);assert int(n)==i+1 and u in ('UNVERIFIED','CHECKED-FORMULAS');a.update(msg=res,got=u=='CHECKED-FORMULAS');
 if a['got']!=a['want']or ('feasible'in a['case']and not res.startswith('0:positive')):print('check',a)
print(collections.Counter((a['got'],a['want'])for a in obs));print(collections.Counter([a['msg'][:44]for a in obs]));(r/'split45.json').write_text(json.dumps(dict(pins=pins,input=H(dump(d).encode()),hints=h,checks=obs),indent=1)+'\n')
