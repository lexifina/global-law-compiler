"""Open prior hits only after the input and streamed answer receipts have been frozen."""
from project import *
from bench import digest,pin

def key(z,fp,m,a,b,op,more):
 return (z,fp,m,a,None if m=='seq' else b,tuple(op),json.dumps(more,separators=(',',':')))
def verify():
 assert __debug__;tic=time.monotonic(); clock=time.process_time()
 proj=json.loads(Path('projection.json').read_text()); init={};outs={}; led={}; hashes={};stats={};samples={}
 ledger=json.loads(Path('editions.json').read_text()); paths=shards(); assert len(paths)==proj['parts']
 for m in modes:
  rec=json.loads(Path(m+'.bench.json').read_text()); init[m]=rec
  assert rec['mode']==m and rec['program']==pin and rec['inputs']==digest(m+'.wire')
  outs[m]=open(m+'.result','rb',1024*1024);hashes[m]=hashlib.sha256();led[m]=hashlib.sha256();stats[m]=Counter();samples[m]={}
 idx=map(json.loads,gzip.open('questions.gz')); q=next(idx,None); n=0;changes=[];baseline=hashlib.sha256()
 for z,(path,(edition,bind)) in enumerate(zip(paths,ledger,strict=True)):
  p=path.parent; d=json.loads(path.read_bytes()); keys=(p/'hash').read_bytes(); hits=(p/'hits.gz').read_bytes()
  assert bind[:6]==[str(p.relative_to(root)),d['version'],d['part'],d['unit'],d['sig'],H(keys)] and H((p/'facts.gz').read_bytes())==bind[6]
  assert H(json.dumps(bind,separators=(',',':')).encode())==edition
  baseline.update(bytes.fromhex(H(hits)+H(path.read_bytes())))
  expected=Counter();check=Counter(); suffix={}
  for h in map(json.loads,gzip.GzipFile(fileobj=io.BytesIO(hits))):
   m=h['k'][2:]
   if h['k']!='fb'+m or m not in modes:continue
   check[m]+=1;expected[key(z,h['fp'],m,h['a'],h['b'],h['anchor'],h['witness'])]+=1
  for m in modes:
   assert check[m]==d['hits'].get('fb'+m,0)
   led[m].update(("@ "+edition+"\n").encode())
   suffix[m]=f' {m} edition=formal-bulk-v2/snapshot/{edition} day=unknown subject=extracted-facts completeness=copy-unverified reading=printed savings=all-unchecked\n'.encode()
  for start in range(0,len(keys),16):
   row=start//16+1;fp=keys[start:start+16].hex(); packets={};n+=1
   while q and q[:2]==[z,row]:
    _,_,fp2,m,a,b,op,more=q;assert fp==fp2
    k=key(z,fp,m,a,b,op,more);bit=expected[k]>0
    if bit:expected[k]-=1
    packets.setdefault(m,[]).append((bit,q));q=next(idx,None)
   bare=fp.encode();blank=bare+b' ?no-question'
   for m in modes:
    line=outs[m].readline();hashes[m].update(line);st=stats[m]
    if m not in packets:
     led[m].update(bare+b'\n'); assert line==blank+suffix[m],(z,row,m);st['missing']+=1
     continue
    qs=packets[m];assert line.startswith(bare+b' ') and line.endswith(suffix[m]);bits=line[33:-len(suffix[m])]
    assert len(bits)==len(qs) and not set(bits)-{48,49},(z,row,m)
    st['answered']+=1;st['questions']+=len(qs)
    led[m].update((fp+' '+' '.join(','.join(map(str,t[6][1:])) for b,t in qs)+'\n').encode())
    for (want,t),actual in zip(qs,bits,strict=True):
     st['old_hits']+=want;st['new_hits']+=actual-48
     if actual-48!=want:changes.append([t,int(want),actual-48,line.decode().strip()])
     if want and 'alert' not in samples[m]:samples[m]['alert']=[t,line.decode().strip()]
     if not want and 'clear' not in samples[m]:samples[m]['clear']=[t,line.decode().strip()]
  assert not +expected,(z,len(+expected))
 assert n==proj['provisions'] and q is None
 for m in modes:
  last=outs[m].readline();hashes[m].update(last)
  assert last==f'end {m} {n}\n'.encode() and outs[m].read()==b'' and hashes[m].hexdigest()==init[m]['stdout']
  assert led[m].hexdigest()==init[m]['inputs']
  st=stats[m];assert st['questions']==proj['questions'][m] and st['answered']==proj['scored'][m] and st['answered']+st['missing']==n
  print(m,dict(st))
 result=dict(total=n,stats=stats,differences=len(changes),prior=baseline.hexdigest(),wall=time.monotonic()-tic,cpu=time.process_time()-clock)
 for name,data in [('comparison',result),('differences',changes),('samples',samples)]:Path(name+'.json').write_text(json.dumps(data)+'\n')
 print('differences',len(changes),flush=True)
if __name__=='__main__':verify()
