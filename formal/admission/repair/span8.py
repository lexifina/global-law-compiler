"""Exact unique substring with explicit whitespace token comparison. No dropping punctuation."""
from first7 import *

def quote8(q,b,garble=False):
 need(type(q)==str and q and q==q.strip(),'quote')
 s=b.decode();p=q.encode().decode('cp1252') if garble else q
 text=r'\s+'.join(re.escape(t)for t in p.split())
 m=re.search(text,s);need(m and not re.search(text,s[m.start()+1:]),'no unique match')
 a=len(s[:m.start()].encode());end=a+len(m[0].encode())
 back=b[a:end].decode()
 if garble:back=back.encode('cp1252').decode()
 need(' '.join(back.split())==' '.join(q.split()),'round trip')
 return dict(**anchor(dict(sha=H(b),start=a,end=end),b),quote_sha=H(q.encode()),encoding='cp1252 roundtrip' if garble else 'utf8',space=back!=q)

def domestic():
 deck=load('intl');out={}
 for l in (W/'formal-wave/wlform-intl/heldqa.out').read_text().splitlines():
  if not re.match(r'^[BT][123] ',l):continue
  k,i,ok,h,f=l.split();b=safe(f).read_bytes();e,pin=deck[k]
  need(ok=='True' and H(b)==h and not blocked(b[:1024].decode(errors='ignore')),'held')
  q=e['quote'].split(' | ')[int(i)]
  a=[quote8(t,b,k=='B3'and i=='0')for t in q.split(' […] ')]
  need(all(x['end']<=y['start'] for x,y in zip(a,a[1:])),'quote order')
  d=out.setdefault(k,dict(example_line_sha=pin,side={}))
  need(i not in d['side'],'side')
  d['side'][i]=dict(file=f,parts=a)
 need(len(out)==6,'coverage')
 return out

INT=W/'formal-wave/wlform-intl'

def eu(deck):
 out={}
 for l in (INT/'heldqa.out').read_text().splitlines():
  if not re.match(r'^E[123] ',l):continue
  k,i,ok,h,f=l.split();e,pin=deck[k];q=e['quote'].split(' | ')[int(i)]
  if i=='0':
   b=safe(f).read_bytes();chunks=re.split(r' (?=\(ii?\))',q);parts=[quote8(t,b)for t in chunks]
   need(all(b[a['end']:d['start']].strip()==b'</p><p>' for a,d in zip(parts,parts[1:])),'paragraph boundary')
  else:
   # Fixed paths. Literal statutory quotations only. No party data.
   need(i=='1' and f=='jud/corpora/eu-cj/ecli-eu-c-'+dict(E1='2002-252',E2='2002-254',E3='2006-6')[k]+'.html','outside readings')
   p=ROOT/f;need(not any((a/'SEALED.md').exists() or a.is_symlink()for a in (p,*p.parents)) and p.stat().st_size<100000,'source')
   b=p.read_bytes();needle=q.encode();x=b.find(needle)
   need(x>=0 and b.find(needle,x+1)<0,'literal statute')
   parts=[dict(**anchor(dict(sha=h,start=x,end=x+len(needle)),b),quote_sha=H(needle),encoding='utf8',space=False)]
  need(H(b)==h and ok=='True','eu held')
  d=out.setdefault(k,dict(example_line_sha=pin,side={}))
  need(i not in d['side'],'duplicate');d['side'][i]=dict(file=f,parts=parts)
 return out

def graphic(s,q):
 # Restrict to this one operator block. No PDF decoder or rendering claim.
 arr=rb'\[((?:\([^()\\]*\)|-?\d+(?:\.\d+)?)+)\]TJ'
 m,=re.finditer(rb'(?=\[\(3\.\)-520\.6\(T\))'+arr+rb'\r-1\.2885 -1\.1245 TD\r0\.0784 Tw\r'+arr+rb'\rT\*\r0\.0118 Tw\r'+arr,s)
 ranges=[]
 for n in (1,2,3):
  for p in re.finditer(rb'\(([^()\\]+)\)',m[n]):
   if not ranges and n==1 and p.start()==0:need(p[1]==b'3.','paragraph');continue
   ranges.append([m.start(n)+p.start(1),m.start(n)+p.end(1)])
 literal=b''.join(s[a:b]for a,b in ranges);target=q.encode('ascii')
 need(literal.replace(b' ',b'')==target.replace(b' ',b'') and target,'literal')
 return dict(block=[m.start(),m.end()],block_sha=H(m[0]),ranges=ranges,literal_sha=H(literal),quote_sha=H(target))

def ilo(q):
 import zlib
 f='intl/corpora/ilo/documents/c138.pdf';b=safe(f).read_bytes();a=4953;e=a+1773
 need(H(b)=='27c8b65fce56a6262c1d635824fa468072b8f300d912de7866f3cc17ea0ff1a1'and b[:a].endswith(b'/Length 1773 /Filter /FlateDecode >> stream\r\n') and b[e:].startswith(b'\r\nendstream'),'edition')
 z=zlib.decompressobj();s=z.decompress(b[a:e-1]);need(b[e-1:e]==bytes([13]) and z.eof and not z.unused_data,'deflate')
 return dict(file=f,size=len(b),sha=H(b),start=a,end=e-1,stream_sha=H(b[a:e-1]),inflated_sha=H(s),**graphic(s,q))

def ar23():
 f='corpora/argentina-law/ley-26390/art-023.md'
 try:b=safe(f).read_bytes()
 except Exception:b=safe('corpora/argentina-law/leyes/2008/ley-26390/art-023.md').read_bytes()  # argentina-law layout of 17 Dec 2026 (same file, same bytes)
 q,=re.findall('“(A todos los efectos, la edad mínima [^”]+)”',(INT/'methods.md').read_text());return dict(file=f,parts=[quote8(q,b)])

def capture(f,index):
 # provenance trail, not an address on the original
 b=(INT/f).read_bytes();q=b.splitlines()[index].decode();need(q[0]==q[-1]=='"','quotes')
 return dict(file=str((INT/f).relative_to(ROOT)),parts=[quote8(q[1:-1],b)])

def assemble():
 deck=load('intl');pack=domestic()|eu(deck)
 for k,d in pack.items():
  e=deck[k][0];need(str(INT/(k+'.smt2'))in e['files'],'SMT link')
  if k.startswith('T'):d['side']['0']=ilo(e['quote'].split(' | ')[0])
  need(set(d['side'])=={'0','1'},'two sides')
 pack['T3']['side']['transition']=ar23()
 pack['AR']=dict(side={'transition':ar23()},base='T3')
 pack['BR']=dict(excerpt=[capture('T4.out',i)for i in (1,3,4,5)],base='T2')
 pack['notice']=dict(excerpt=[capture('Tdecl.txt',i)for i in (4,5)],base='T2')
 rows=link('intl');over=[]
 for r in rows:
  k=r['stem'];s=r['label'];j=k
  if k=='T4case':
   j=s[:2];need(j in ('AR','BR')and str(INT/'T4case.smt2')in deck[dict(BR='T2',AR='T3')[j]][0]['files'],'change')
  if k=='Tdecl':j='notice';need("solve('Tdecl',checks)" in (INT/'Tdecl.py').read_text(),'declaration')
  r['type']='labelled change' if 'twin'in s or s.startswith('min 14 ')or s.startswith('min 15 ') or s=='difference with minimum 500' else 'dated control' if j in ('AR','BR') else 'scenario'
  r['deck']=j;r['corpus']=not 'excerpt' in pack[j]
  if r['corpus']:over.append(dict(id=r['id'],clear=['L018'],reason='quoted corpus bases only; '+r['type']+'; not a formula or rule reading',evidence=['span8.json','span8.py','SPAN8.md'],two_readings=False,used=False,search=False))
 need(len(rows)==195 and len(over)==155 and len(pack)==12,'denominator')
 return dict(rows=rows,decks=pack,pins={f:H((INT/f).read_bytes())for f in ('T4.py','Tdecl.py','methods.md','heldqa.out','sources.txt')}),over

if __name__=='__main__':
 packet,overlay=assemble();print(collections.Counter((r['corpus'],r['type'])for r in packet['rows']))
 save('span8.json',packet);save('overlay8.json',overlay)
