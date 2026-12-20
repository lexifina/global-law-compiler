"""Reconstruct list queries, not eligibility; require all group sizes & every emitted anomaly."""
import hashlib,json,gzip,time,os,sys
from collections import Counter
from pathlib import Path
sha=lambda z: hashlib.sha256(z).hexdigest()
CONFIG={'broad':('fbchain','f7c412d75b1cc1ce741efd8775a6',('lex','wide')),'extra':('fbsuffix','65fd23e8234a93f5a447b8053349',('extra','extend'))}

def batch(layer,b):
 start=time.process_time();name,version,files=CONFIG[layer];root=Path(layer);mark=root/'shipped'/b
 def pins():return dict(marker=mark.read_text(),version=version,code={x:sha((root/(x+'.py')).read_bytes()) for x in files},checker=sha(Path(__file__).read_bytes()))
 stamp=pins();out=Path('consumer/fold')/(name+b+'.json.gz');units=root/'results'/b
 if out.exists() and json.load(gzip.open(out))['stamp']==stamp:print('cached',name,b);return
 allq=Counter();alls=Counter();raw=Counter();alerts=Counter();same=Counter();Q=Counter();sizes=Counter();buffer=[];records=0
 for p in sorted(units.glob('*/*/done.json')):
  src=p.parent;d=json.loads(p.read_bytes());o=d['formal'];assert d['version']==version and d['batch']==b and d['unit']==src.name and src.parent.name==d['part']
  hits=Counter();q=Counter();s=Counter();n=0;last={}
  with gzip.open(src/'hits.gz') as stream:
   for line in stream:
    h=json.loads(line)
    if h['k']!=name:continue
    tag,x,y=h['anchor'];assert tag==1;w=h['witness']
    if layer=='broad':
     k,aa,ns,j=w;assert ns[j-1:j+1]==[x,y];a,c=aa[j-1:j+1]
    else:k,(a,c)=w
    assert a==h['a'] and a<c<h['b'];hits[h['fp'],h['lang'],k,a,c,x,y]+=1
  assert hits.total()==d['hits'].get(name,0)
  with gzip.open(src/'facts.gz') as f:
   for r in f:
    if b'["L",' not in r:continue
    row=json.loads(r)
    if len(row)!=10 or not isinstance(row[-1],list):continue
    fp,lang=row[0],row[2];g=name+'|'+lang;anyq=False
    for z in row[-1]:
     if not isinstance(z,list) or not z or z[0]!='L':continue
     _,k,aa,ns=z;n+=1
     assert len(aa)==len(ns)>=2
     sizes['items']+=len(ns)
     for i,pair in enumerate(zip(ns,ns[1:])):
      raw[pair]+=1;x,y=pair
      if y==x+1:same[pair]+=1
      else:
       key=fp,lang,k,aa[i],aa[i+1],x,y
       if not hits.get(key):continue
       alerts[pair]+=1;hits[key]-=1
      anyq=True;q[g]+=1
    if anyq and last.get(g)!=fp:s[g]+=1;last[g]=fp
  assert n==o['facts'].get('L',0) and not +hits,(src,n,o['facts'].get('L',0),(+hits).total())
  sizes.update(units=1,groups=n)
  for ck,c in [('questions',q),('scored',s)]:
   expect={a:v for a,v in o[ck].items() if a.startswith(name+'|')}
   assert c==expect,(src,ck,c,expect)
  allq.update(q);alls.update(s);buffer.append([d['part'],d['unit'],d['sig']])
 assert sizes['units']>0 and allq.total()==alerts.total()+same.total()
 rows=[[a,b,n,same[a,b],alerts[a,b]] for (a,b),n in sorted(raw.items())]
 assert stamp==pins();result=dict(t=name,b=b,stamp=stamp,sig=sha(json.dumps(buffer).encode()),q=allq,s=alls,totals=sizes,rows=rows,cpu=round(time.process_time()-start,5))
 tmp=out.with_suffix('.tmp');tmp.write_bytes(gzip.compress(json.dumps(result,separators=(',',':')).encode(),1,mtime=0));tmp.replace(out)
 print(name,b,len(rows),allq.total(),alerts.total(),sizes['units'],result['cpu'])
if __name__=='__main__':batch(*sys.argv[1:])
