# proof-id: pf-f09747ad2888
# not-a-proof: records file digests; no claim about a law
import hashlib,json,re
s=json.load(open('source.json')); p=s['p']
p.update(json.load(open("state.json"))["p"])
f='model/Cycle.lean';body=open('Cycle.in').read();sha=lambda x:hashlib.sha256(x.encode()).hexdigest()
places=[];out=open(f,'w');side=open(f+'.prov.jsonl','w')
for line in body.splitlines():
 if m:=re.match('-- ([BWGF]\\d+a?)$',line):
  k=m[1];pl=p[k]['place'];places.append(pl)
  print(json.dumps(dict(clause=k,provision_key=pl['provision_key'],quote=p[k]['text'],location=f+':'+str(len(open('Cycle.in').read().split(line+'\n')[0].splitlines())+2)),ensure_ascii=False))
 if line.startswith('theorem '):
  rec=dict(schema='glc-prov/1',store=s['store'],artefact=dict(kind='lean_theorem',id=line.split()[1],file=f,file_sha256=sha(body)),places=places)
  r=json.dumps(rec,ensure_ascii=False,separators=(',',':'),sort_keys=True);print(r,file=side);print('-- glc-prov: sha256:'+sha(r),file=out)
 print(line,file=out)
