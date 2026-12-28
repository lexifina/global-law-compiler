# proof-id: pf-c5806c0b9bdd
# not-a-proof: adds source notes to files; no claim about a law
import json,hashlib,re,sys
src=json.load(open('source.json'));p=src['p']
st=json.load(open("state.json"));assert st["store"]==src["store"];p.update(st["p"])
for base in sys.argv[1:]:
 body=open(base+'.in').read();file='model/'+base+'.py';places=[]
 for l,s in enumerate(body.splitlines(),1):
  if m:=re.match('# ([BWGF]\\d+a?)\\b',s.strip()):
   k=m[1];pl=p[k]['place']; places.append(pl)
   print(json.dumps(dict(clause=k,provision_key=pl['provision_key'],quote=p[k]['text'],location=file+':'+str(l+1)),ensure_ascii=False))
 sha=hashlib.sha256(body.encode()).hexdigest();out=open(file,'w');out.write(body)
 for name in re.findall("^run\\('([^']+)'",body,re.M):
  rec=dict(schema='glc-prov/1',store=src['store'],artefact=dict(kind='z3_check',id=sha+'#'+name,file=file,file_sha256=sha),places=places)
  print('# glc-prov: '+json.dumps(rec,sort_keys=True,separators=(',',':'),ensure_ascii=False),file=out)
