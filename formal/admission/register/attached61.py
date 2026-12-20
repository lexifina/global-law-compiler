# ; offline, conditional post-exposure, no admissions.
from pathlib import Path as P
import re,json,hashlib,gzip,ast,collections,os
import pyarrow as pa,pyarrow.parquet as pq
pa.set_cpu_count(1);pa.set_io_thread_count(1)
assert __debug__
H=lambda b:hashlib.sha256(b).hexdigest();root=P('/data/lint');q=P('proofs/repair');r=P('proofs/register');A=r/'audit.parquet';assert H(A.read_bytes())=='366c25f91bb490fd7a4708a920ddcd52c443080a935e29ba0527bfa805e1b541'
for n,h in [(15,'e4500175def9c7a8d92030eecfa3b915f3c56bee73cf9b269f5de52f33b0e398'),(16,'1131e43e4ce94986133c6e645daeb40de5f2de7cedead91ccbc5f0cb8a04d2cd'),(17,'7cf115a784924f42d76914d19b2e99f16ffb694c86f67178f6e8534eda8c713f')]:
 p=q/f'index{n}.sha';assert H(p.read_bytes())==h
 for l in p.read_text().splitlines():
  val,fn=l.split();assert H((q/fn).read_bytes())==val
J=lambda s:json.loads((q/s).read_text());G=lambda s:{x['id']:x for x in map(json.loads,gzip.open(q/s))}
def proposals(name,expected):
 xs=J(f'overlay{name}.json');ids={t['id']for t in xs};assert len(xs)==len(ids)==expected;return ids
O=proposals('15all',45);V=proposals('16',64);W=proposals('17',157);counts=collections.Counter();data={};a={x['id']:x for x in pq.read_table(A,columns=['id','statement','codes','evidence'],use_threads=False).to_pylist() if x['id']in O|V|W};assert len(a)==266
records=J('capture15.json')['rows'];L=J('locations15.json');assert {t['id'] for t in records}|set(L)==O and len(L)==5
for t in records:
 i=t['id'];assert 'L018'in a[i]['codes'];data[i]=dict(group='v15 trace',deck=t['deck']);counts['Brazil']+=1

def held(d):
 f=d['file'];assert f.startswith(('corpora/','local/','sub/'))and '..'not in f;b=(root/f).read_bytes();assert d['sha']==H(b);return b

def extract(d,b):
 x,y=d['start'],d['end'];assert 0<=x<y<=len(b) and H(b[x:y])==d['span'];b[:x].decode();return b[x:y].decode()
for i,v in L.items():
 assert v['block'] and 'L018'in a[i]['codes'];spans=[]
 for d in v['spans']:
  b=held(d);extract(d,b);spans.append(d['span']);counts['W06 literals']+=1
 data[i]=dict(group='v15 blocked',span=spans)

def ask(i):
 x=a[i];assert 'L014'in x['codes'];t=json.loads(x['evidence'])['record'];d=t['question'];assert json.loads(x['statement'])==[d['domain'],d['rules']];return d

def folded(t):
 seq=list(re.finditer(r'\w+',t));return {(a.start(),b.end(),b.start())for a,b in zip(seq,seq[1:])if a[0].isalpha() and b[0].isalpha() and a[0].casefold()==b[0].casefold() and t[a.end():b.start()].isspace()}

def sections(text):
 result={};k=None
 for line in text.splitlines():
  if m:=re.match(r'\((\d+)\)(?:\s|$)',line.lstrip()):
   k=m[1];assert k not in result;result[k]=[]
  elif k and (m:=re.match(r'(?:\(([a-z])\)|([a-z])[.)])(?:\s|$)',line.lstrip(),re.I)):
   result[k].append((m[1]or m[2]).lower())
 return result
D=G('span16.gz');Y=G('verify16.gz');assert len(D)==len(Y)==1086 and {i for i,t in Y.items() if t['decision']=='propose literal'}==V
for i in sorted(V):
 d=ask(i);v=Y[i];s=D[i];ref=v['ref'];m,=s['items'];b=held(ref);txt=extract(ref,b);alltext=b.decode();item=extract(m,b);g=v['facet'];assert all(d['doc'][k]==ref[k]for k in ('file','start','end','sha')) and all(ref[k]==m[k]for k in ('file','sha'));edits=[];counts[g]+=1
 if g=='pair':
  a0,j0,z0=[len(b[:n].decode())for n in [m['start'],ref['start'],ref['end']]];assert m['end']==ref['end']and(a0,z0,j0)in folded(alltext);assert s['reported']and d['rules']=={'rows':[[2,2],[1,1]]}
  for replacement,stable in [(txt.swapcase(),True),('q'if txt.casefold()!='q'else'z',False)]:
   if txt==replacement:replacement=txt;modified=alltext[:j0]+' '+txt+alltext[z0:];j=j0+1
   else:modified=alltext[:j0]+replacement+alltext[z0:];j=j0
   assert modified!=alltext and ((a0,j+len(replacement),j)in folded(modified))==stable;edits.append(H(modified.encode()));counts['pair stable'if stable else'pair change']+=1
 else:
  assert g=='item';parts=re.findall(r'\d+|[A-Za-z]+',item);p,c=parts[0],parts[-1].lower();sec=sections(txt);table=ast.literal_eval(d['law'].split('table ')[1]);eligible={k for k,x in sec.items()if c in x};mismatches=[]
  for t in s['entries']:
   k=extract(t['head'],b)[1:-1];ls=[extract(u,b).strip('().').lower()for u in t['children']]
   if ls!=sec.get(k):mismatches.append(k)
  assert json.loads(a[i]['statement'])==[[0,len(table)-1],{'rows':[[table.index(p)]*2,[0,len(eligible)-1]]}];assert set(table)==set(sec) and set(table[:len(eligible)])==eligible and s['reported']==(p not in eligible)
  counts['other child order or set']+=len(mismatches)
  for k in sec:
   alt=sec[k];assert len(alt)==len(set(alt))
  # Edit the reference, not the table. Use one of three locally absent digits/letters.
  x=m['start']-ref['start'];y=m['end']-ref['start'];assert x>=0
  for alt in [u for u in 'zyxwvutsrqponmlkjihgfedcba' if u not in sec[p]][:3]:
   assert item[-1].lower()==c;new=(txt.encode()[:x]+(item[:-1]+alt).encode()+txt.encode()[y:]).decode();assert sections(new)==sec and alt not in sec[p]and c in sec[p];edits.append(H(new.encode()));counts['table change']+=1
  new='\n'+txt;assert sections(new)==sec;counts['table stable']+=1;edits.append(H(new.encode()))
 data[i]=dict(group='v16 '+g,edit=edits,more=mismatches if g=='item'else[])
assert H((q/'locations15.json').read_bytes())=='2f630ebfcbab4c84201447120c6309ffe73ca79e54419fde38a50f9039ef74f3'
D=G('match17.gz');assert {i for i,t in D.items()if t.get('status')=='propose literal'}==W and len(D)==712
origins=set()
def cover(rows,x):return sum(l<=x<=u for l,u in rows)
for i in sorted(W):
 d=ask(i);t=D[i];origins.add(t['origin']);c=t['channel'];counts[c]+=1;kind=d['template'];docs=list(filter(bool,[d['doc'],d['second']]));marks=[];nums=[[]for _ in docs];dig=[]
 for m in t['items']:
  j,=[k for k,a1 in enumerate(docs)if a1['file']==m['file'] and a1['start']<=m['start']<m['end']<=a1['end']];b=held(docs[j]);assert H(b)==m['sha'];text=b.decode();chunk=extract(m,b);left=len(b[:m['start']].decode());right=left+len(chunk);digs=[]
  if m['role']=='band':
   for tag in ['left','right']:
    p=m['value'][tag];x,y=p['a'],p['b'];assert left<=x<y<=right;digs.append((x,y,p['n']))
  else:assert m['role']=='number';digs=[(left,right,m['value']['n'])]
  for x,y,n in digs:
   s=text[x:y];assert re.fullmatch(r'[0-9]+(?: [0-9]{3})*',s) and int(s.replace(' ',''))==n;nums[j].append(n);counts['number slots']+=1;dig.append((m['sha'],x,y))
   if text[x-1:x].isdecimal()or text[y:y+1].isdecimal():marks.append('edge')
   if text[x-1:x].isalpha()or text[y:y+1].isalpha():marks.append('word')
 low,high=d['domain'];rr=d['rules'];mode=kind
 if kind=='limits':
  assert rr['mode']=='either';idx=t['index']
  for ns,rows in zip(nums,[rr['a'],rr['b']],strict=True):
   if idx==340:assert ns.pop()==1981
   if idx in (318,329):assert rows==[[0,ns[0]]]
   elif idx==317:assert rows==[ns]
   else:assert ns==[v for x,y in rows for v in range(x,y+1)]
  # Sweep cells, not every integer.
  points={low}|{p for l,h in rr['a']+rr['b'] for p in (l,h+1) if low<=p<=high};ans=any(bool(cover(rr['a'],v))!=bool(cover(rr['b'],v))for v in points)
 else:
  rows=rr['rows'];ns,=nums
  if kind=='bands':assert ns==[v for row in rows for v in row]and (low,high)==(ns[0],ns[-1])
  else:assert kind=='impossible'and rows==[[ns[0],high],[low,ns[1]]]and high==max(ns)+1
  points={low}|{p for l,h in rows for p in (l,h+1) if low<=p<=high};cs=[cover(rows,v)for v in points];ans=(max(cs)<2 if kind=='impossible'else any(v!=1 for v in cs))
 assert t['reported']==ans;counts.update(marks);data[i]=dict(group='v17 '+c,origin=t['origin'],sign=ans,mark=marks,slots=dig)
assert len(origins)==80 and len(data)==266;print(counts,len(origins));doc=dict(counts=counts,records=data);p=r/'attached61.json';tmp=p.with_suffix('.new');tmp.write_text(json.dumps(doc,sort_keys=True));assert json.loads(tmp.read_text())==json.loads(json.dumps(doc));os.replace(tmp,p);print(H(p.read_bytes()))
