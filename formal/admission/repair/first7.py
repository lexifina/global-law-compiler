"""Retrospective address reconstruction. Not evidence of two readings."""
from receipts import ROOT,Reject,need,H,safe,anchor,blocked,Path,re,json,gzip,sys,collections
W=ROOT/'work'
D=W/'formal-wave/wlform-z3'
REG=W/'proofs/register'
HEAD=json.loads(Path('declarations6.json').read_text())

def load(k):
 p=W/('formal-wave/wlform-'+k)/'examples.jsonl'
 return {r['id']:(r,H(b)) for b in p.read_bytes().splitlines() if b for r in [json.loads(b)]}

def link(kind):
 index={}
 with gzip.open('direct6.gz') as inp:
  for b in inp:
   r=json.loads(b)
   if r['family'].startswith(kind+':'):index[r['id']]=r
 data=[]
 with (REG/('smt.jsonl' if kind=='first' else 'additional.jsonl')).open()as inp:
  for q in map(json.loads,inp):
   f=q['file'];s=Path(f).stem;fam=q.get('family','first:'+s)
   if not fam.startswith(kind+':'):continue
   i=fam+':'+s+':'+str(q['i']);r=index.pop(i)
   need('L018'in r['codes'] and r['statement_sha']==H(q['formula'].encode()),'inventory')
   need(HEAD[f]['sha']==q['sha']==H((W/f).read_bytes()),'formula file')
   data.append(dict(id=i,stem=s,file=f,sha=q['sha'],line=q['line'],label=q['label'],formula_sha=r['statement_sha']))
 need(not index,'incomplete')
 return data

def locked(z,example):
 p=D/('locked/'+z+'.json');a=json.loads(p.read_bytes());pin=a.pop('sha256')
 need(pin==H(json.dumps(a,ensure_ascii=False,sort_keys=True).encode()),'lock')
 for k in ('country','id','quote','provision','act','question','url'):need(a[k]==example[k],k)
 b=(D/('ev/'+z+'.src')).read_bytes();need(H(b)==a['source_sha256'],'snapshot')
 return (H(p.read_bytes()),pin,b)

def bind(d,jp,country):
 n=d['node'];(h,x,y,rest),=n['segments'];need(rest is None or (jp and rest=='lead_in'),'segment')
 f='corpora/'+country+'-law/'+(d['file'] if jp else n['ext']['file'])
 b=safe(f).read_bytes();need(not blocked(b[:1024].decode(errors='ignore')),'heading')
 a=anchor(dict(start=x,end=y,sha=h),b)
 if jp:need(b==d['source'].encode(),'whole snapshot')
 else:need([b[x:y].decode()]==d['text'],'snapshot')
 return dict(file=f,tag=rest,**a),b[x:y]

def locate(q,spans,z):
 exact=q.encode();target=q.replace('\xa0',' ').encode() if z=='Z7' else exact
 hits=[]
 for j,(d,s) in enumerate(spans):
  a=s.find(target)
  if a<0:continue
  need(s.find(target,a+1)<0,'multiple occurrences')
  x=d['start']+a
  hits.append(dict(segment=j,start=x,end=x+len(target),quote_sha=H(exact),span=H(target),mapping='NBSP to space' if target!=exact else 'identity'))
 need(len(hits)==1,'no unique quote');return hits[0]

def snapshot(n):
 z='Z'+str(n);country='japan albania kosovo philippines spain colombia spain kosovo'.split()[n-1]
 e,h=load('z3')[z];files=e['files'];need(z+'.src'in files and 'hard.py'in files,'manifest')
 raw,seal,b=locked(z,e);spans=[bind(json.loads(l),n==1,country)for l in b.splitlines() if l]
 parts=[locate(q,spans,z)for q in re.split(r'\n| \[…\] ',e['quote'])if q]
 return dict(example_line_sha=h,lock_file=raw,seal=seal,snapshot=H(b),segments=[m for m,s in spans],quotes=parts)

def save(f,o):
 raw=json.dumps(o,sort_keys=True,ensure_ascii=False).encode()+b'\n';p=Path(f)
 if sys.argv[1:]==['write']:
  need(not p.exists(),'output exists');tmp=Path(f+'.new')
  with tmp.open('xb')as out:out.write(raw)
  need(json.loads(tmp.read_bytes())==o,'roundtrip');tmp.rename(p)
 else:need(raw==p.read_bytes(),'replay '+f)
 print(f,len(o),H(raw))

def main():
 deck=load('z3');pack={'Z'+str(i):snapshot(i) for i in range(1,9)}
 t=(D/'ev/Z4.title').read_bytes().split(b'\n')[0]
 f='corpora/philippines-law/ra/2019/11391/README.md';b=safe(f).read_bytes()
 need('Z4.title'in deck['Z4'][0]['files'] and b.split(b'\n')[0]==t,'title')
 pack['Z4']['title']=dict(file=f,**anchor(dict(start=0,end=len(t),sha=H(b)),b))
 rows=link('first');over=[]
 for r in rows:
  k=r['stem'];z=('Z'+k[1] if k!='roll' else 'Z5');r['deck']=z
  need(k+'.smt2'in deck[z][0]['files'],'not listed')
  r['type']=('branch control' if k.startswith('H') or k=='roll' else
    'twin or variant' if re.search('twin|break|alternative',r['label'])else 'source scenario')
  over.append(dict(id=r['id'],clear=['L018'],reason='original corpus base segments only; '+r['type']+'; not a formula or rule reading',evidence=['first7.json','first7.py','FIRST7.md'],two_readings=False,used=False,search=False))
 need(len(rows)==185,'denominator')
 print(collections.Counter(r['type']for r in rows),sum(len(d['segments']) for d in pack.values()),sum(len(d['quotes'])for d in pack.values()))
 print('nonidentity',[k for k,v in pack.items()for q in v['quotes']if q['mapping']!='identity'])
 save('first7.json',dict(rows=rows,decks=pack,hard=H((D/'ev/hard.py').read_bytes())));save('overlay7.json',over)
if __name__=='__main__':main()
