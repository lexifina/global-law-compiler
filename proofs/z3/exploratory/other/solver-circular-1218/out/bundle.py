# proof-id: pf-78ca4d4d3830
# not-a-proof: packs stored evidence; no claim about a law
import json,hashlib
r=open('logs/k').readlines()[-2:];assert all('nationality-' in l for l in r)
for fn,name,start,end in [('extra','tests',0,14),('held','evidence',10,14)]:
 a=list(map(json.loads,open('logs/'+fn)));p=a[-1];p['places']=p['places'][start:end];p['artefact'].update(id='screen-'+name,file=name+'.py')
 for i,v in enumerate(p['places'],start):assert hashlib.sha256(a[i][1].encode()).hexdigest()==v['text_sha256']
 if name=='evidence':p['places'].insert(0,a[-2]['places'][5])
 r.append(json.dumps(p,ensure_ascii=False,separators=(',',':'),sort_keys=True)+'\n')
r.append(open("logs/entry_src").readlines()[-1])
open('provenance.jsonl','w').writelines(r)
