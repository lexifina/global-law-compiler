import collections as C,json,hashlib,pathlib,sys
P=pathlib.Path
assert __debug__ and hashlib.sha256(P('PREDICTIONS').read_bytes()).hexdigest()=='380dbbf5f3ec1dbb023c32bd9fe08e9a389e746df3f641744306715bac2d80d8'
def load(p):
 rows=[json.loads(s) for s in P(p).read_text().splitlines()];d={key:v for key,*v in rows};assert len(rows)==len(d)==3519;return d
key=load('key.jsonl');a=load('boundaries.calls');b=load('bitmap.calls');assert key.keys()==a.keys()==b.keys()
summary=C.defaultdict(C.Counter);per_class=C.defaultdict(C.Counter);ids=C.Counter()
for token,(i,fold,tag,errors) in key.items():
 ids[i]+=1
 for method,report in [('boundaries',a[token][0]),('bitmap',b[token][0]),('global_only',a[token][1])]:
  status=('TP' if report else 'FN') if errors else ('FP' if report else 'TN')
  for container in [summary[method+' '+fold],summary[method+' total'],per_class[method+' '+tag]]:
   container[status]+=1
   if method!='global_only' and report==errors:container['exact']+=1
   container['abstain']+=int(report is None)
assert len(ids)==391 and set(ids.values())=={9}
for method in ['boundaries','bitmap']:assert summary[method+' total']['exact']==3519
out=json.dumps(dict(summary=summary,by_class=per_class),sort_keys=True,indent=2)+'\n'
if len(sys.argv)>1:
 with open('results.json','x') as f:f.write(out)
else:assert P('results.json').read_text()==out
print(json.dumps(summary,sort_keys=True))
