from run import audit,read,H,Path,save,sha,json,gzip
r=read('check.json');assert audit()==r['pins'];out=dict(receipt=H('check.json'))
for layer,n in [('broad','fbchain'),('extra','fbsuffix')]:
 out[layer]={}
 for i in range(78):
  b=f'b{i:03}';f='fold/'+n+b+'.json.gz';z=json.loads(gzip.decompress(Path(f).read_bytes()));assert H(f)==read('inputs.json')[n+b]
  p=layer+'/delivered/'+b;assert z['stamp']['marker']==Path('../'+p).read_text();out[layer][p]=H('../'+p)
  for s,h in z['stamp']['code'].items():
   p=layer+'/'+s+'.py';assert H('../'+p)==h;out[layer][p]=h
save('seal.json',out)
