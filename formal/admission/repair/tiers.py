"""Independent partition of frozen proof-audit ledger. No legal promotion.
Use overlays only after running the respective external checks. Never written
back into original ledger. All non-fixed members must pass a type.
"""
import collections,json,sys
from pathlib import Path
from receipts import *
BLOCK=set('L001 L002 L005 L006 L012 L015 L016 L019 L003 L004'.split())
WEAK=set('L007 L008 L010 L011 L013 L014 L017 L018'.split())
def base():
 import pyarrow as pa,pyarrow.parquet as pq
 pa.set_cpu_count(1);pa.set_io_thread_count(1)
 p=Path('base.parquet');need(H(p.read_bytes())==Path('inputs.sha').read_text().splitlines()[1].split()[0],'base drift')
 r=pq.read_table(p,columns=['kind','family','id','grade','codes'],use_threads=False).to_pylist()
 need(len(r)==len(set(x['id'] for x in r))==10566,'register')
 return [x for x in r if x['kind']!='family']
def certs():
 out={}
 for f in ['held.gz']+['panel-'+a+'-'+b+'.gz' for a in 'AB' for b in ('practice','final')]:
  for n,x in enumerate(map(json.loads,gzip.open(f)),1):
   if 'kind' not in x:continue
   i=x['id'];need(i not in out,'duplicate certificate')
   out[i]=dict(id=i,clear=['L018'],reason=f"{x['kind']} row {n}: full SHA-256 and exact nonempty half-open UTF-8 slice for all sides. Address only, not interpretation or law.",evidence=[f,'receipts.py'],two_readings=False,search=False,used=False)
 return out
def partition(r,patch):
 c=collections.Counter();F=collections.defaultdict(list);ss=['sound','strong'];detail=[]
 for x in r:
  f=x['family'];i=x['id'];codes=set(x['codes'].split());p=patch.get(i,{});clear=set(p.get('clear',[]))
  need(clear<=codes and not clear&{'L017','L009'},'invalid change')
  codes-=clear
  if x['kind']=='Lean':k='test' if f=='tests' else 'duplicate' if 'L009'in codes else f
  else:k='benchmark' if x['grade']=='benchmark' else 'plain' if 'L017' in codes else 'solver'
  ok=k in ['plain','solver','general','single_law'] and not (codes & BLOCK) and x['grade']!='archive'
  strong=ok and not (codes & WEAK) and all(p.get(j) is True for j in ('two_readings','search','used'))
  if k=='solver':F[f].append((ok,strong))
  c[k]+=1
  for s,b in zip(ss,(ok,strong)):
   c[s+'_'+k]+=int(b)
  detail.append(dict(id=i,group=k,sound=ok,strong=strong,remaining=sorted(codes)))
 out={'register':dict(c)}
 for j,s in enumerate(ss):
  kinds=sorted(f for f,v in F.items() if all(z[j] for z in v)); out[s+'_types']=kinds
  out[s]=dict(general=c[s+'_general'],single_law=c[s+'_single_law'],z3_types=len(kinds))
 out['eligible_types']=len(F)
 return out,detail
def dump(f,v):
 tmp=Path(f+'.new');tmp.write_text(json.dumps(v,separators=(',',':'))+'\n');tmp.replace(f)
if __name__=='__main__':
 r=base();b=certs();p={x['id']:b[x['id']]for x in r if x['id'] in b and 'L018' in x['codes']}
 t,d=partition(r,p);dump('overlay.json',list(p.values()));dump('counts.json',t);write('partition.gz',d)
 print(t['register'],t['sound'],t['strong'],t['eligible_types'],len(p))
