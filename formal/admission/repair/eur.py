import pyarrow.parquet as pq, json, hashlib, re
from pathlib import Path
def sha(b):return hashlib.sha256(b).hexdigest()
p=Path('/data/lint/nat2/index/eu/provisions.parquet');q=Path('../standard/eu.json').read_bytes()
assert sha(q)=='624d840b41809bb21973f0e6f5c9a451353f1566466e357f69e1cbc248d5d48b'
assert sha(p.read_bytes())=='173203cb00d4f59617904362b4b16f2c5e45c0cf38d9cee24b93b8f35311e7c3'
f=pq.ParquetFile(p); ts={}; last=None; i=0; start=0
for a in sorted(json.loads(q),key=lambda a:a['source']['ordinal']):
 s=a['source']; art=s['provision'].split(':')[-1];assert re.fullmatch('([1-9]|1[0-4])[a-z]?|15',art) and s['provision']=='regulation/2006/561#art:'+art
 n=s['ordinal'];assert n>=start
 while n>=start+f.metadata.row_group(i).num_rows:start+=f.metadata.row_group(i).num_rows;i+=1
 if last!=i:last=i;b=f.read_row_group(i,columns=['act_id','prov_id','text','text_sha256'],use_threads=False)
 x=b.slice(n-start,1).to_pylist()[0];assert x['act_id']==s['act']=='regulation/2006/561' and x['prov_id']==s['provision'];t=x['text'];assert t==a['text'] and sha(t.encode())==s['sha256']==x['text_sha256'];ts[art]=t
 if __name__=='__main__':
  print(art,n,s['sha256'] if art in ('4','8') else '')
  if art in ('4','8'):
   for k,l in enumerate(t.splitlines()):print(k,l)
  elif int(re.match(r'\d+',art)[0])>=5:
   for k,l in enumerate(t.splitlines()):
    if re.search('weekly rest|Article 8',l,re.I):print(k,l[:550])
