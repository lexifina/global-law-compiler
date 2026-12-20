from pathlib import Path
import datetime as dt, json, calendar, hashlib
from get14 import months
if not __debug__:raise RuntimeError('assertions required')
def h(b):return hashlib.sha256(b).hexdigest()
def emit(r):return json.dumps(r,sort_keys=True,separators=(',',':'))+'\n'
def put(f,rows):
 s=''.join(emit(x) for x in sorted(rows,key=lambda x:x['id']));print(len(rows),f,h(s.encode()))
 if Path(f).exists():assert Path(f).read_text()==s
 else:
  with open(f,'x')as g:g.write(s)
def variants(t,x):
 if t=='pair':
  a,b=x;u=int(a[:-1]);assert int(b[:-1])==u+1
  for edit,s in [('clean',b),('pad',b+' '),('equal',a),('skip',str(u+2)+b[-1])]:
   eq=edit=='equal';up=edit=='skip'
   d={k:eq for k in 'duplicate doubled overlap defeat cycle sat diff fixed floor Zunique'.split()}
   d.update({k:up for k in 'jump gap empty limit'.split()});d.update({k:up or eq for k in 'compare sum product out reach'.split()})
   yield edit,a+'\n'+s,d
 if t=='par':
  a,=x
  for edit,s in [('clean',a),('pad',a+' '),('noopen',a[1:]),('noclose',a[:-1]),('none',a[1]),('flip',')'+a[1]+'(')]:
   single=edit in ('noopen','noclose');zero=edit=='none';both=not (single or zero)
   yield edit,s,dict(balance=not zero and (single or edit=='flip'),omission=single,omitted=not both,lists=not both,both=both,neither=zero,void=zero,absentL=edit=='noopen' or zero,absentR=edit=='noclose' or zero,ZboundedL=edit=='noclose',ZboundedR=edit=='noopen')
 if t=='date':
  a,=x;d,w,y=a.split();m=1+months.index(w);day=int(d);newday=day+(-1 if day==calendar.monthrange(int(y),m)[1] else 1)
  for edit,s in [('clean',a),('pad',a.replace(' ','  ',1)),('day',str(newday)+a[len(d):]),('invalid','32'+a[len(d):]),('short',a[:-1]),('early',a[:-4]+'1900'),('late',a[:-4]+'2099')]:
   k=edit=='short';pred=dict(year=k,Zsame=k)
   if not k:
    pred['calendar']=edit=='invalid'
    if edit!='invalid':
     v=1900 if edit=='early' else 2099 if edit=='late' else int(y)
     pred.update(weekday=dt.date(v,m,newday if edit=='day' else day).weekday()!=0,Zfuture=v<2000)
   yield edit,s,pred
inputs=[];key=[];raw=Path('held14.jsonl').read_bytes();assert h(raw)=='efd1ff85b8b1f98d8b8115808942d755202de4df700ed5651124a624637fce03'
for i,line in enumerate(raw.splitlines()):
 r=json.loads(line);t=r['type'];v=[z['token']for z in r['spans']]
 for edit,s,d in variants(t,v):
  id=h(line+b'\x00'+s.encode());inputs.append(dict(id=id,text=s));key.append(dict(id=id,row=i,edit=edit,family=t,expect=d))
assert len(set(r['id']for r in inputs))==len(inputs)
put('blind14.jsonl',inputs);put('key14.jsonl',key)
