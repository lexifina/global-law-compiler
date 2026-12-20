from select16 import *
from more16 import expand
from filter16 import filtered
import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):import tally12 as t
want=t.subset('L014')-t.acc['L014'];g=groups()
def seq():
 for ps,i,q,_ in targets():
  if i not in want:continue
  w=ps[0].split('/')[1];a=q['doc'];
  if w not in ('w04','w02','w05','w12','w11') or not ps[0].startswith('waves/') or a['part'] not in ('national','sub','local'):continue
  yield i,w,[d for d in (a,q['second'])if d]
if __name__=='__main__':
 data=list(seq());mine=acquire([g[i]for i,w,q in data],'held17.locks');stage([x for x in data if g[x[0]]in mine],'17');expand('17');filtered('17')
