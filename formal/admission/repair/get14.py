from receipts import *
import datetime as dt
if not __debug__:raise RuntimeError('assertions required')
u='intl/corpora/poland-treaty-series/'
ids='DU/1923/668 DU/1924/247 DU/1924/870 DU/1954/202 DU/1987/95 DU/1994/512 MP/2023/889'.split()
months='stycznia lutego marca kwietnia maja czerwca lipca sierpnia września października listopada grudnia'.split()
def build():
 rows={};out=[];seen=set();order=collections.Counter()
 for l in safe(u+'metadata.jsonl').read_bytes().splitlines():
  q=json.loads(l);e=q['eli']
  if e not in ids:continue
  assert e not in rows and q['kind']=='treaty' and not blocked(q['title'])
  rows[e]=(l,q)
 for e in ids:
  l,q=rows[e];f=u+q['text_path'];b=held(f);sha=H(b);p=q['evidence']['source.pdf']
  assert sha==q['text_sha256'] and p['fetched'].startswith('2026-12-17T')
  if e=='DU/1994/512':
   assert p['path']=='documents/DU/1994/512.pdf'
   a=ROOT
   for t in (u+p['path']).split('/'):
    assert not (a/'SEALED.md').exists() and t not in ('','..','.')
    a=a/t;assert not a.is_symlink()
   assert a.is_file() and a.stat().st_size==17072060
  else:a=safe(u+p['path'])
  with a.open('rb')as fd:assert hashlib.file_digest(fd,'sha256').hexdigest()==p['sha256']
  head=dict(eli=e,text=f,meta=H(l),pdf=p)
  def span(s,t):
   return dict(token=b[s:t].decode(),context=H(b[max(0,s-48):t+48]),**anchor(dict(sha=sha,start=s,end=t),b))
  labels=[];k=0
  for line in b.split(b'\n'):
   s=k;k+=len(line)+1;z=line.decode()
   if z.lstrip().startswith('#') or blocked(z):continue
   if m:=re.match(rb'^[ \t]{0,18}(([1-9][0-9]?)([.)]))(?=[ \t]|$)',line):
    labels.append((int(m[2]),m[3],span(s+m.start(1),s+m.end(1))))
   for m in re.finditer(rb'\([a-z0-9]\)',line):
    out.append(dict(**head,type='par',spans=[span(s+m.start(),s+m.end())]))
   for m in re.finditer(r'(?<!\w)([0-3]?[0-9]) +('+'|'.join(months)+r') +((?:19|20)[0-9]{2})(?!\w)',z):
    try:d=dt.date(int(m[3]),1+months.index(m[2]),int(m[1]))
    except ValueError:continue
    if d in seen or (d.month,d.day)==(2,29):continue
    seen.add(d);st=s+len(z[:m.start()].encode());assert len(m[0])<=38
    out.append(dict(**head,type='date',spans=[span(st,st+len(m[0].encode()))]))
  for (x,u1,a),(y,u2,c) in zip(labels[::2],labels[1::2]):
   if y==x+1 and u1==u2:out.append(dict(**head,type='pair',spans=[a,c]))
 for r in out:order[r['type']]+=1
 print(order);assert min(order.values())>=20 and len(order)==3
 return ''.join(json.dumps(r,sort_keys=True,separators=(',',':'))+'\n' for r in out).encode()
if __name__=='__main__':
 d=build();file=Path('held14.jsonl')
 if sys.argv[1:]==['--check']:assert d==file.read_bytes()
 else:
  assert not sys.argv[1:]
  with file.open('xb') as f:f.write(d)
 print(H(d))
