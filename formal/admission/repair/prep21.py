from select16 import *
from more16 import expand
from filter16 import filtered
if __name__=='__main__':
 d=groups();seq=[]
 for ps,i,q,_ in targets():
  if ps[0]!='kit/formal/study.parquet': continue
  seq.append((i,'study',[x for x in (q['doc'],q['second'])if x]))
 need(len(seq)==309,'cardinality');mine=acquire([d[i]for i,w,q in seq],'held21.locks')
 stage([x for x in seq if d[x[0]]in mine],'21');expand('21');filtered('21')
