from solve import *
from extract import extract,words
from pathlib import Path
import copy,sys,gzip
families='impossible swallowed duties forbidden gap shadow definition cross'.split()
def deck():
 for row in Path('pilot.tsv').read_text().splitlines():
  f,h,a,b,note=row.split('\t');yield f,json.loads(Path('pilot',f).read_text()),h,a+' · '+b

def pair(a,h,act,k,fault):
 # Synthetic schedule uses two separated insertions around original body.
 a=copy.deepcopy(a);w=words[a['lang']];common='resident and service >= 6 months';field='resident and age >= 18 years';one=18 if fault else 19
 X=[('condition','age >= 19 years and employee'),('must',f'{common} and age <= {one} years ; requires §4')]
 if k=='swallowed':X=[('exception',f'age >= {one} years and service >= 6 months'),('must',f'{field} and service >= 6 months ; except §4')]
 if k=='duties':X=[('must',f'{common} and age >= {one} years ; unless relative'),('must-not','type local and age <= 18 years and date >= 2026-06-01')]
 if k=='forbidden':X=[('may',f'{common} and age >= 18 years ; unless relative'),('must-not',f'resident and age >= {one} years')]
 if k=='gap':X=[('field',f'{field} and seats >= 1 count'),('must','resident and seats < 500 count'),('may','seats '+('>' if fault else '>=')+' 500 count and age >= 18 years')]
 if k=='shadow':X=[('may',f'resident and age >= {one} years ; notwithstanding §31'),('must',f'{field} and employee ; unless relative')]
 if k=='definition':X=[('definition','resident and age >= 19 years'),('may',f'member and age <= {one} years and service >= 6 months')]
 if k=='cross':X=[('must',f'{common} ; effect seats >= 19 count'),('must',f'{field} and employee ; effect seats <= {one} count')]
 a['schedule']=[];a['independent_schedule']=True
 for n,(mode,g) in zip([4,31,37],X):
  name=w['member'] if mode=='definition' else act
  s=' '.join(w.get(z,z) for z in g.split()).replace(' ;',';');s=f'§{n} [{a["cc"]}]: {h} {w[mode]} {name} {w["if"]} {s}'
  c=a['act_id']+f'#sheet:{n}';a['schedule'].append(c);a['pp'].insert(0 if n==4 else len(a['pp']),dict(text=s,prov_id=c,seq=n))
 return a

def test():
 stats=Counter();start=time.time();errors=[]
 with gzip.open('pilot-trace.jsonl.gz','wt',compresslevel=4) as out:
  for f,act,h,action in deck():
   for k in families:
    for fault in (0,1):
     a=pair(act,h,action,k,fault);p=extract(a);solver=Engine(p);rows=[solver.answer(q) for q in limited(p) if any(p.rules[t].frame=='schedule' for t in q.rules)]
     assert len(rows)==1 and rows[0]['question'].kind==k,(f,k,list(p.rules),rows)
     z=rows[0];stats['plant' if fault else 'twin']+=1;stats['tp' if fault else 'fp']+=z['hit'];stats['unknown']+=z['verdict']=='UNKNOWN';stats.update(solver.proofs)
     if fault!=z['hit'] or z['verdict']=='UNKNOWN':errors.append((k,f,fault,z.get('reason')))
     for c in a['schedule']:
      sub={**a,'pp':[v for v in a['pp'] if v['prov_id']==c],'schedule':[c]};pp=extract(sub);stats['singleton']+=1
      for q in limited(pp):stats['single_hit']+=Engine(pp).answer(q)['hit']
     out.write(dump(dict(f=f,k=k,fault=fault,inserts=[v for v in a['pp'] if v['prov_id'] in a['schedule']],background=solver.background,row=z))+'\n')
 print(stats,len(errors),errors[:4],round(time.time()-start,2));assert not errors and not stats['single_hit']
if __name__=='__main__':test()
