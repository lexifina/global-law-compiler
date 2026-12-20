"""Probe all legacy smoke cases through the multiplexed bindings, then verify
outputs match independent stage invocations on a synthetic Arrow collection.
"""
import contextlib,io,tempfile
import batch as b
from run1 import *
import extra6,front
import run1 as core
stages=b.setup([21,22,23,24])
for n,s in stages.items():
 s.switch();name=f'smoke{n}.py';text=Path(name).read_text();assert text.count('e.activate()')==1
 exec(compile(text.replace('e.activate()',''),name,'exec'),{})

import rows5,extra22
stages[22].switch('ES');assert rows5.local5 is extra22.th.table and rows5.partition is extra22.rr.partition
assert not list(rows5.local5('de ocho (48) horas'))
stages[22].switch('xy'); assert len(list(rows5.local5('de ocho (48) horas')))==2
def out(root,n):
 p,=(root/f'run{n}').glob('*/done.json');v=json.loads(p.read_text());assert v['release']=='p2'
 data=pq.read_table(p.parent/'rules.parquet',use_threads=False).to_pylist();assert data
 assert all(r['act']!='blocked' for r in data)
 q=[r for r in data if r['kind']!='rule'];assert len(q)==v['counts']['asked_provisions']+int(n==22)
 return data,gzip.decompress((p.parent/'tree_faults.jsonl.gz').read_bytes())

with tempfile.TemporaryDirectory(dir='.') as d,contextlib.redirect_stdout(io.StringIO()):
 root=Path(d);p=root/'index/xy';p.mkdir(parents=True);b.base=core.base=extra6.base=root
 data={'A':['at least 14 days and at most 10 days','in three (4) days','§ 4. (1) Organ przedkłada wniosek. (2) Wzór wniosku, o którym mowa w ust. 2, stanowi załącznik nr 1 do niniejszej uchwały.'], 'B':['in three (3) days'.replace('three','two')+' and extra'], 'C':['no trigger'],'blocked':['at least 10 days and at most 10 days; in three (4) days','honorific Mr.'], 'D':['“red” means the same as “blue”; “blue” means the same as “red”']}
 data['A'].append('The service shall be available as follows: (a) for ships making voyages of less than twelve hours, at 09:00; and (b) for ships making voyages of more than twelve hours, at 11:00.')
 del data['B']
 def table(name,rows):pq.write_table(pa.Table.from_pylist(rows),p/(name+'.parquet'))
 table('provisions',[dict(act_id=a,prov_id=f'{a}#art:{i}',text=t,label_raw='Article') for a,v in data.items() for i,t in enumerate(v,1)])
 table('acts',[dict(act_id=a,title='Apples',official_url='',language='en',corpus_path='',status='',in_force_from='',in_force_to='') for a in data])
 table('levels',[dict(act_id=a,level='acts',provisions=len(v)) for a,v in data.items()])
 x=dict(sig=sig(p),cc='xy',path='index/xy',levels={'acts':sum(map(len,data.values()))})
 for n,s in stages.items():
  s.switch();core.out=root/'single'/s.out
  core.inventory=front.secure;front.run2(x)
  s.out=root/'multi'/s.out
 # Mixed stage masks / resumed pending.
 b.process(x,dict(list(stages.items())[:1]));b.process(x,stages);b.process(x,stages)
 for n in stages:
  expected=out(root/'single',n);actual=out(root/'multi',n);assert expected==actual
 assert all(s.done(x) for s in stages.values())
print('all four outputs = secure all-act fixture, p2 whole-act suppression and resume ok')
