"""Pair differences twice read; candidate handoff, NOT confirmed law errors."""
from panel import *
sha=lambda q:hashlib.sha256(Path(q).read_bytes()).hexdigest()
def run():
 c=json.load(open('cards.json'))[:100];a={int(n)-1:j for n,j in re.findall(r'(?m)^(\d+) (\w+)',open('reader1').read())}
 b=json.load(open('reader2'));second={id:k for k,vs in b.items() if k!='notes' for id in vs}
 assert set(range(100))==set(second)==set(a)
 V={r['i'] for r in c};D={identifier(p):p for p in links.pairs('language') if identifier(p) in V}
 snapshot={f:sha(f) for f in ['cards.json','audit.json','reader1','reader2','context.txt','read.tsv','export.py']};out=[]
 for i,r in enumerate(c):
  p=D[r['i']];assert allowed(p)=='ok';x,y=refs(p);stage,(u,v)=project(p)
  assert stage=='compare' and [q[2] for q in u]!=[q[2] for q in v]
  key='fb-pair-'+r['i'];agree=a[i]==second[i]=='real'
  out.append(dict(**r,index=i,key=key,src=key,tag=key,trace='formal-bulk/panel/pair-round.json#'+key,reader1=a[i],reader2=second[i],agreed_printed_difference=agree,limited=True,verified=False,confirmed=False,doc=x,second=y))
 assert sum(x['agreed_printed_difference'] for x in out)==14
 tmp=Path('pair-round.tmp');tmp.write_text(json.dumps(dict(hashes=snapshot,basis='Top 100 differences only, unequal held digit spans; no controlling-language, authority or actual error claim. reader1 one-based broader contexts, reader2 zero-based snippets. NOT automatic ledger promotions.',rows=out)));tmp.replace('pair-round.json');print(len(out),sha('pair-round.json'))
if __name__=='__main__':run()
