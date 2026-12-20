"""generate once per directed edge multiset and n."""
import json,sys,hashlib
sys.path.insert(0,'../tools')
from multicut1 import cuts,stream,dag
assert __debug__
s=json.load(open('sources.json')); d={};tasks={};used={};H=lambda b:hashlib.sha256(b).hexdigest()
for r in s['rows']:
 x=r['workload'];cc=x['source'];n=x['n'];key=cc+':'+str(n)
 if x['task']!='cycle':continue
 used.setdefault(key,[]).append(r['id'])
 if key in d:continue
 E=[(i,i+1) for i in range(n-1)] if cc=='gen' else [(u,v) for u,v in s['tables'][cc]['edges'] if max(u,v)<n]
 if cc=='gen':assert dag(n,E);cert=cuts(n,[]);cert['never_rule']='all chain edges';f=''
 else:cert=cuts(n,E);f=stream(E,cert)
 cert['occurrences']=len(E);cert['block']=None
 if f:
  h=H(f.encode());assert tasks.setdefault(h,f)==f;cert['block']=h
 d[key]=cert
assert len(d)==20 and all(len(v)==2 for v in used.values())
if sys.argv[1]=='stream':print(''.join(tasks.values()),end='')
else:
 assert sys.argv[1]=='check'
 raw=open('cycles.smt2','rb').read();assert raw==''.join(tasks.values()).encode()
 ans=open('cycles.out','rb').read();assert ans==b'sat\nsat\nunsat\nunsat\n'*len(tasks)
 print(json.dumps(dict(profiles=d,used=used,formula=H(raw),solver='1bfaf5bbe81fd0b7800500ee08eef426aaabe18f8b9c4c4c32adffcd72f86cd5',output=H(ans),blocks=list(tasks)),separators=(',',':')))
