# proof-id: pf-8a7803b518ac
# not-a-proof: prints parts of a stored run; no claim about a law
import json,hashlib,collections,pathlib,re
s=json.load(open('source.json'));p=s['p'];sha=lambda x:hashlib.sha256(x.encode()).hexdigest()
st=json.load(open("state.json"));assert st["store"]==s["store"];p.update(st["p"])
rows=collections.defaultdict(list)
for line in open('provenance.jsonl'):
 r=json.loads(line);a=r['clause'];file,num=r['location'].split(':');num=int(num);src=open(file).read().splitlines();pl=p[a]['place'];rows[file].append(pl)
 assert r['quote']==p[a]['text'] and sha(r['quote'])==pl['quote_sha256'] and r['provision_key']==pl['provision_key']
 assert re.match(r'\s*(?:#|--) '+a+r'\b',src[num-2]),(a,file,num)
 assert src[num-1].strip() and pl['span']['end']==len(r['quote'].encode())
for file,places in rows.items():
 body=open(file).read(); islean=file.endswith('.lean'); lines=body.splitlines()
 records=list(map(json.loads,open(file+'.prov.jsonl'))) if islean else [json.loads(l.split(': ',1)[1]) for l in lines if l.startswith('# glc-prov: ')]
 digest=sha('\n'.join(l for l in lines if 'glc-prov:' not in l)+'\n');assert records
 for rec in records:assert rec['places']==places and rec['store']==s['store'] and rec['artefact']['file_sha256']==digest
 print(file,len(places),'places',len(records),'records OK')
print(sum(map(len,rows.values())),'clauses')
for line in open('report.md'):
 if line.startswith('**') and ' · p:' in line:key=line.split(' · ')[1].split('*')[0]
 if line.startswith('> '):assert any(v['place']['provision_key']==key and line[2:].strip() in v['text'] for v in p.values()),line[:120]
print('keyed block quotes OK')
