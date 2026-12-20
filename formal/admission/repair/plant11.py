from receipts import H,need,Path,json,gzip,re,write,sys,collections
from base64 import b64encode
rule=re.compile(rb'(?m)^([ \t]*\()([1-9][0-9]*)\)')
def cases(d):
 b=d['text'].encode(); ref=d['source']['locator']; key=H(b)
 need(ref['sha']==ref['span']==key and ref['start']==0 and ref['end']==ref['size']==len(b),'source')
 matches=list(rule.finditer(b));k=len(matches)
 if k<3 or [int(m[2])for m in matches]!=list(range(1,k+1)):return
 i,j=matches[-1].span(2);s=matches[-1].start()
 variants=[('clean',b,''),('stable',b[:s]+b'  '+b[s:],''),('copy',b[:i]+str(k-1).encode()+b[j:],'su'),
           ('over',b[:i]+str(k+1).encode()+b[j:],'sb'),('drop',b[:i]+str(k-2).encode()+b[j:],'sf')]
 for name,v,flags in variants:
  yield v,dict(source=key,ref=ref,n=k,ids=[list(m.span(2))for m in matches],case=name,id=H(v),bits=''.join(str(int(c in flags))for c in 'subf'))

def plan():
 need(H(Path('streams.gz').read_bytes())=='2f3c7d8004561812332b9df6bd4d1be4985095705ef5e25b3b2acc79430bebf9','streams')
 seen=set();expect=[];inputs={};total=0
 with gzip.open('streams.gz') as f:
  for d in map(json.loads,f):
   rows=list(cases(d))
   if not rows:continue
   total+=1; key=rows[0][1]['source']
   if key in seen:continue
   seen.add(key)
   for v,r in rows:
    need(inputs.setdefault(r['id'],v)==v,'collision');expect.append(r)
 need(total==811 and len(seen)>=20 and len(inputs)==len(expect),'count')
 print('eligible',total,'distinct',len(seen),'texts',len(inputs),collections.Counter(x['n']for x in expect if x['case']=='clean'))
 return {'unmarked11.gz':[dict(id=k,text=b64encode(inputs[k]).decode())for k in sorted(inputs)],
  'oracle11.gz':sorted(expect,key=lambda x:(x['source'],x['case']))}
if __name__=='__main__':
 for f,rows in plan().items():
  if sys.argv[1:]==['write']:
   need(not Path(f).exists(),f);write(f,rows)
  with gzip.open(f) as g:need(rows==list(map(json.loads,g)),f)
