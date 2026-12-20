from pathlib import Path
import sys,json,re
sys.path.insert(1,'../bound')
import verify as v
from sources import need,H
SUP='e2e7e5ec314af73db7ca77b397d6993b057bdfa64afa614f81375124ce885304'
oldfact=v.fact

def facts(r):
 k=r['issuer']
 if k not in ['CFR-Table','CFR-Para']:return oldfact(r)
 spans=v.tokens(r);need(len(spans)==2,'pair')
 nums=k=='CFR-Para';need(r['mode']==('seq' if nums else 'band'),'issuer profile')
 ms=[re.fullmatch(r'\(([0-9]+)\)' if nums else r'([0-9]+)-([0-9]+)',s) for s in spans]
 need(all(ms),'token')
 xs=[int(q) for m in ms for q in m.groups()]
 if nums:
  a,b=xs;return xs,b-a not in [1] and b>=a
 a,b,c,d=xs;need(a<b and c<d and a<c,'width/order');return xs,b+1!=c
v.fact=facts
import generate as gen

def load():
 old=list(map(json.loads,v.pinned('../bound/data.jsonl',v.DATA).splitlines()))
 for r in old:v.guard(r)
 new=list(map(json.loads,v.pinned('supplement.jsonl',SUP).splitlines()))
 for r in new:
  need(r['issuer'] in ['CFR-Table','CFR-Para'] and r['path'].startswith('/data/lint/nat2/corpora/united-states-cfr-law/title-'),'origin')
  facts(r)
 rows=old+new;need(len(rows)==len(set(map(v.ID,rows)))==881,'registry');return rows

def bind(proposal,approved):
 need(len(proposal)==len(approved) and all(v.J(x)==v.J(y) for x,y in zip(proposal,approved)),'registration mismatch')
 return ''.join(map(v.frame,proposal))

def cmd(r):
 args=[r[k] for k in ['issuer','mode','provision','file']]+[v.anchors(r)]
 return '#assert_bound Use.'+v.ID(r)+' from_source '+' '.join(map(v.J,args))+'\n'

def header():
 return 'import StrictAudit\n'+Path('../bound/BoundReview.lean').read_text().split('import Cases5\n')[1].split('#assert_use ')[0]

def emit(rows):
 names=[]
 for i in range(0,len(rows),40):
  name='Source'+str(i//40);names.append(name)
  Path(name+'.lean').write_text('import BoundTheorems\nset_option maxRecDepth 8192\nset_option maxHeartbeats 3000000\nnamespace Use\n'+''.join(map(gen.application,rows[i:i+40]))+'end Use\n')
 t=''.join(f'import {n}\n' for n in names)+header()
 for r in rows:t+=cmd(r)+'#print axioms Use.'+v.ID(r)+'\n'
 Path('SourceReview.lean').write_text(t)

def run():
 rows=load();out=v.call('../bound/leaf',v.LEAF,bind(rows,load()));v.checkout(rows,out)
 Path('results.tsv').write_text(out);print('literal replay',len(rows),H(out.encode()))
 for m in v.MOD:
  sel=[r for r in rows if r['mode']==m];new=[r for r in sel if r['issuer'].startswith('CFR-')]
  for name,rs in [('full',sel),('extra',new)]:
   if rs:print(m,name,len(rs),'files',len({r['path'] for r in rs}),'keys',len({r['provision'] for r in rs}),'inputs',len({tuple(facts(r)[0]) for r in rs}),'flags',sum(facts(r)[1] for r in rs))
  print('bulk',m,v.prior(rows,m))
 emit(rows)
if __name__=='__main__':run()
