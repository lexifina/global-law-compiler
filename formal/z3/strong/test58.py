"""Probe all legacy smoke cases through the multiplexed bindings, then verify
outputs match independent stage invocations on a synthetic Arrow collection.
"""
import contextlib,io,tempfile
import batch as b
from run1 import *
import extra6,front
import run1 as core
from bundle58 import setup58
stages=setup58()
events=['Tuesday, January 1, 2024','2024.1.1.(월)','2024年1月1日（\x85星期一）']
rate=['entitled to benefit for each\x85day after 5 days at a rate','급여 매일 5일 이상']
month=['part of a month pro rata for 30 days','part of a month, prorate for 30-day periods','less than a month, 30\x85days pro rata']
from smoke60 import ex
more=['annual\x85leave part time 5 hours','rest period work 5 hours','second meeting members half interested']
half=['half-day leave','faltas em meios-dias']
ref=[ex[0][0]+'\n'+ex[0][1],ex[1][0]+'\n'+ex[1][2]]
for n,t in zip([48,49,51,57,59,60],[events,month,rate,more,half,ref]):
 s=stages[n];assert all(b.pc.match_substring_regex(pa.array(t),pattern=s.cue).to_pylist())
def out(root,n):
 p,=(root/f'run{n}').glob('*/done.json');v=json.loads(p.read_text());assert v['release']=='p2'
 data=pq.read_table(p.parent/'rules.parquet',use_threads=False).to_pylist();assert len(data)=={48:6,49:3,51:2,57:3,59:2,60:4}[n],(n,len(data))
 assert all(r['act']!='blocked' for r in data)
 q=[r for r in data if r['kind']!='rule'];assert len(q)==v['counts'].get('asked_provisions',0)
 return data,gzip.decompress((p.parent/'tree_faults.jsonl.gz').read_bytes())

with tempfile.TemporaryDirectory(dir='.') as d,contextlib.redirect_stdout(io.StringIO()):
 root=Path(d);p=root/'index/xy';p.mkdir(parents=True);b.base=core.base=extra6.base=root
 data={k:v for k,v in zip('ABCEFG',[events,rate,month,more,half,ref])};data['D']=['no trigger'];data['blocked']=events+month+rate+more+half+ref+['honorific Mr.']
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
print('all six outputs = secure all-act fixture, p2 whole-act suppression and resume ok')
