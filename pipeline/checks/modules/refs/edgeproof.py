# Artificial act keys and text only. Do not import in runner.
from refs import *
import collections
import pyarrow as pa,pyarrow.compute as pc
from stage import safe,bad,more,stop
C=collections.Counter();k='nc-01'
for l,a in [('fr','loi'),('it','legge'),('pt','lei')]:
 for i in range(40):
  n=42001+i;key=f'{l}:{a}:2019:{n}';assert key not in DK
  DK[key]=['2019-06-15',20,20]
  for d in [13,14,15,20,21,31]:
   w=dict(fr=f'Loi n° 2019-{n} du {d} juin 2019',it=f'legge {d} giugno 2019, n. {n}',pt=f'Lei n.º {n}/2019, de {d} de junho')[l]
   for name,form,cc,y in [('standard',w,l,d in (13,21,31)),('uppercase',w.upper(),l,d in (13,21,31)),('nbsp',w.replace(' ','\u00a0'),l,d in (13,21,31)),('country',w,'zz',False),('ocr',w.replace(' ','\n     ',1),l,d in (13,21,31))]:
    pre='☼ α. ';x=pre+form+'.';r=list(scan(x,l,'acts','P','A',title='',cc=cc,enabled={k}));gate=pc.match_substring_regex(pa.array([x]),pattern=CHECKS[k]['gate'])[0].as_py()
    policy=safe(x) and not any(f.search(x) for f in [bad,more,stop]); C[name,y,bool(r and gate and policy)]+=1
    assert not r or (y and gate and len(r)==1 and r[0][1:3]==(len(pre),len(pre)+len(form)))
    if name=='standard':assert bool(r)==y and (d!=31 or r[0][3]==99)
  del DK[key]
print(sorted(C.items()))
