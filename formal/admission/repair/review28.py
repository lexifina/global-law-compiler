from match28 import *
from surface28 import heads
src={r['key']:r['text']for r in load('s28.gz')}
z={r['key']:r['ref']for v in ['refs16.gz','refs22.gz']for r in load(v)if r.get('ref',{}).get('sha') in src}
d={r['id']:z[r['keys'][0]]for v in ['map16.gz','map22.gz']for r in load(v)if r['id']in IDS}
x={r['id']:r for p in ['span16.gz','verify22.gz']for r in load(p)if r['id']in IDS}
c=collections.Counter();out=collections.defaultdict(list)
for r in load('match28.gz'):
 i=r['id'];t=src[d[i]['sha']];b=t.encode();u=x[i]['items'][0];s=u['start'];p=x[i]['items'][1]['start'];h,m=heads(t)
 k=r.get('reason',('ok '+r['fields'][1]['value']['style'])if 'fields'in r else '')+' '+u['value']['term']+' '+str(bool(h)if u['value']['term']=='article' else bool(m));c[k]+=1
 out[k].append((i[4:9],b[max(p-13,0):p+13].decode(errors='ignore'),b[max(0,s-16):s+14].decode(errors='ignore')))
for k,v in c.most_common():print(k,v,out[k][:3])
