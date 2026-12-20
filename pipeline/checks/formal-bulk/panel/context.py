from review import *
flags=json.load(open('cards.json'));pairs={identifier(p):p for p in links.pairs('language')}
with open('context.txt.new','w') as f:
 for j,h in enumerate(flags[:100],1):
  p=pairs[h['i']];assert allowed(p)=='ok';texts=[links.source(d) for d in refs(p)];digs=list(map(digit_runs,texts));assert [len(a) for a in digs]==h['sizes']
  print(j,h['cc'],h['l'],h['sizes'],len(h['changes']),file=f)
  for op,s,t,x,y in h['changes'][:3]:
   for i,z,v in [(0,s,x),(1,t,y)]:
    ds=digs[i];r=texts[i];a=ds[z][0] if z<len(ds) else len(r);b=ds[z+len(v)-1][1] if v else a
    assert [d[2] for d in ds[z:z+len(v)]]==v
    st=r[max(0,a-88):a]+'['+(r[a:b] if b-a<100 else r[a:a+65]+'…')+']'+r[b:b+68]
    print(' '.join(st.split()),file=f)
Path('context.txt.new').replace('context.txt')
