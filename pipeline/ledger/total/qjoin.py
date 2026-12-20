from common import *
import sys
p=Path('../total-climb');name=sys.argv[1];o=[];seen=set();draw=json.load(open(p/(name+'.draw.json')))['draw'];ids={x['key']:i for i,x in enumerate(draw)}
for n in range(0,len(draw),400):
 f=p/f'{name}.{n}.pool.json';a=json.load(open(f));assert all(n<=ids[x['key']]<n+400 for x in a)
 for x in a:
  assert x['qa'] and x['status_before'] in ('copy','official')
  if set((x['key'],x['clip'],x['evidence']))&seen:continue
  seen.update((x['key'],x['clip'],x['evidence']));o.append(x)
o.sort(key=lambda x:ids[x['key']]);print(len(o),C.Counter(x['kind']for x in o),C.Counter(x['cc']for x in o).most_common(3));put(p/(name+'.pool.json'),o)
