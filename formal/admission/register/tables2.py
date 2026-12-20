"""Reader test, not a new extraction of current law. cwd /data/lint/work. No producer modules or tables loaded."""
import json,hashlib,re,sys,itertools
from pathlib import Path as P
R=P(__file__).parent;D=P('formal-wave/wlform-lean/evidence');corp=P('/data/lint/corpora')
sha=lambda a:hashlib.sha256(a if isinstance(a,bytes)else a.encode()).hexdigest()
ids=dict(zip('ES RO NL FI FR BR'.split(),[10,10,17,7,19,6]))
urls=['https://www.boe.es/buscar/act.php?id=BOE-A-1985-11672#acientosetentaynueve','https://legislatie.just.ro/Public/DetaliiDocument/215925','https://wetten.overheid.nl/BWBR0005416','https://www.finlex.fi/fi/lainsaadanto/2015/410','https://www.legifrance.gouv.fr/codes/texte_lc/LEGITEXT000006070633/','https://www.planalto.gov.br/ccivil_03/constituicao/constituicao.htm']
scopes=['Art 179(1) ordinary council only; no open council. Seat check separate.','Art 112(1) exclude Bucharest and do not apply sector rule.','Art 8(1); no population reference or election timing.','Sec 16 row membership only; minima not fixed allocations.','L2121-2 table only; no special regimes.','Art 29-A I-VI rows only; entre inclusive in main comparison; separate synthetic edit, not an interpretation.']
texts={};sources={}
def get(k):return (D/(k+'.lean')).read_text()
six=get('Six');bands=get('Bands');seats=get('Seats')
for cc,n,fn,url,scope in zip(ids,ids.values(),re.findall(r'^-- (.*?law/.*?); index',six,re.M),urls,scopes,strict=True):
 a=(corp/fn).read_bytes();assert a==(D/(cc.lower()+'.md')).read_bytes();texts[cc]=a.decode();sources[cc]=dict(path=fn,sha256=sha(a),url_per_evidence=url,scope=scope)
def val(g):return int(re.sub('[ .]','',g))
# Normalize on a one-based population, both endpoints included. For ES last row has neither upper endpoint nor seat label.
pat={
 'ES':r'^\| (?:Hasta (?P<u>N)|De (?P<a>N) a (?P<b>N))(?: residentes)? \| (?P<z>\d+) \|$|^De (?P<c>N) en adelante,',
 'RO':r'^\d+\. (?:până la (?P<u>N), inclusiv|între (?P<a>N) și (?P<b>N), inclusiv|peste (?P<p>N) cu excepția municipiului București) (?P<z>\d+)$',
 'NL':r'^(?P<z>\d+) leden in een gemeente (?:beneden de (?P<l>N)|van (?P<a>N)- *(?P<b>N)|boven de (?P<p>N)) inwoners[.;]$',
 'FR':r'^(?:De moins de (?P<l>N) habitants|De (?P<a>N) à (?P<b>N) habitants|Et de (?P<c>N) et au-dessus)\s*\|\s*(?P<z>\d+)\s*\|',
 'FI':r'^(?:enintään (?P<u>N)|(?P<a>N)–(?P<b>N)|yli (?P<p>N)) \| (?P<z>\d+)$',
 'BR':r'^[IV]+ - [\d,]+% \([^)]+\) para Municípios com população (?:de até (?P<u>N) W|entre (?P<a>N) W e (?P<b>N) W|acima de (?P<p>N) W) (?:de )?habitantes[.;]$'}
def read(cc,t):
 r=[];slots=[]
 for m in re.finditer(pat[cc].replace('>N)',r'>\d{1,3}(?:[ .]\d{3})*)').replace(' W',r' \([^)]+\)'),t,re.M):
  l=1;h=None
  for k,g in m.groupdict().items():
   if g is None:continue
   if k in 'acp':l=val(g)+(k=='p')
   if k in 'bul':h=val(g)-(k=='l')
   slots.append((len(r),k,m.start(k),m.end(k),g))
  r.append((l,h))
 assert len(r)==ids[cc],(cc,len(r),r)
 return r,slots

def show(r,k=False):
 return '['+', '.join('⟨'+('k-1' if k and i==1 else str(l-1))+','+('some '+str(h) if h else 'none')+'⟩'for i,(l,h) in enumerate(r))+']'
for cc,t in texts.items():
 r,s=read(cc,t);assert 'def '+cc+' : List Band := '+show(r)+'\n' in six
assert six[:six.index('set_option')].rstrip()==bands[:bands.index('-- BR')].rstrip()
# Additional tests are not edits of historical files. Makes a single Lean module for the reader's transcriptions.
lean=[six[:six.index('-- spain-law')],seats[:seats.index('theorem paired')]];log=[]

def perturb(cc,start=None,end=None,new=None):
 t=texts[cc]
 if start is None:return t,dict(cc=cc,base=True)
 t2=t[:start]+new+t[end:];assert t!=t2
 return t2,dict(cc=cc,start_byte=len(t[:start].encode()),before=t[start:end],after=new,new_sha256=sha(t2))
def check(t,item,expect,point=None):
 cc=item['cc'];r,_=read(cc,t);i=len(log);label='t'+str(i)
 lean.append('def '+label+' : List Band := '+show(r))
 lean.append(f'example : check {label} = {str(expect).lower()} := by decide')
 if point:
  x,c=point;lean.append(f'example : count {label} {x-1} = {c} := by decide')
 log.append(dict(**item,claim='pass'+cc,one_row=expect,residents_and_count=point))
for cc,t in list(texts.items())[:5]:
 r,slots=read(cc,t);check(*perturb(cc),True)
 fields=[s for s in slots if s[1]!='z'];labels=[s for s in slots if s[1]=='z']
 # Change just one side of a seam: -1/+1 either double-covers the adjacent resident or loses it.
 for j,(i,k,a,b,g) in enumerate([*fields[::2],*fields[1::2]][:12]):
  step=(-1 if j%3==0 else 1);ng=f'{val(g)+step:,}'.replace(',','.' if cc in ('ES','RO')else ' ')
  low=k in 'pac';hole=low==(step>0);x=r[i][0]-(step<0) if low else r[i][1]+(step>0)
  check(*perturb(cc,a,b,ng),False,(x,0 if hole else 2))
 for j in range(8):
  i,k,a,b,g=labels[j%len(labels)];check(*perturb(cc,a,b,str(val(g)+2+2*(j//len(labels)))),True)
print(len(log))
# Numeric edit in BR changes the parallel number in words too. Restrict to a tiny audited vocabulary.
words={100000:'cem mil',100001:'cem mil e um',300000:'trezentos mil',300001:'trezentos mil e um',500000:'quinhentos mil',500001:'quinhentos mil e um',3000000:'três milhões',3000001:'três milhões e um',8000000:'oito milhões',8000001:'oito milhões e um'}
words.update({8000000+i:'oito milhões e '+w for i,w in enumerate('dois três quatro cinco seis sete oito nove dez'.split(),2)})
def fmt(x):return f'{x:,}'.replace(',','.')+' ('+words[x]+')'

def br(t,item):
 r,s=read('BR',t);assert all(t.startswith(fmt(val(g)),a) for i,k,a,b,g in s)
 i=len(log);name='b'+str(i);repaired='r'+str(i);old=8000001
 # br k last: lower end of II is a parameter, not extracted. For repair use 100001 and last-1 (a *relative* patch).
 lean.append(f'def {name} (k : Nat) : List Band := '+show(r,True))
 r2=r.copy();r2[1]=(100001,r[1][1]);r2[-1]=(r[-1][0]-1,None)
 lean.append(f'def {repaired} : List Band := '+show(r2))
 # A gap at the old test point? Is there some other unrepairable discrepancy?
 hole= r[4][1]<old<r[-1][0]
 ok=lambda arr:all(b==c-1 for (a,b),(c,d) in zip(arr,arr[1:]))
 std=r.copy();std[1]=std[0][1]+1,std[1][1]
 if hole:lean.append(f'example : ∀ k, count ({name} k) 8000000 = 0 := by intro k; simp [count, {name}, covers]')
 else:lean.append(f'example : count ({name} 100001) 8000000 ≠ 0 := by decide')
 if not ok(std):
  # At a broken join beyond the first two rows, k cannot matter except at II/III. If overlap there, k larger still leaves a gap earlier.
  x=next(max(b,c-1) if b>c-1 else b+1 for (a,b),(c,d) in zip(std[1:],std[2:]) if b!=c-1)
  if x<=r[1][1]:
   # If k can mask an II/III overlap by emptying II, it must miss a smaller resident.
   lean.append(f'''example (k : Nat) : check ({name} k) ≠ true := by
  intro h
  have a := (exactCover _).mp h {std[0][1]}
  have b := (exactCover _).mp h {x-1}
  by_cases w : k-1 ≤ {std[0][1]}
  · have g : k-1 ≤ {x-1} := by omega
    simp [count,{name},covers,g] at b
  · simp [count,{name},covers,w] at a''')
  else:lean.append(f'''example (k : Nat) : check ({name} k) ≠ true := by
  intro h
  have a := (exactCover _).mp h {x-1}
  simp [count, {name}, covers] at a''')
 else:lean.append(f'example : check ({name} {std[1][0]}) = true := by decide')
 lean.append(f'example : check {repaired} = {str(ok(r2)).lower()} := by decide')
 log.append(dict(**item,brHole=hole,brFails=not ok(std),brRepair=ok(r2)))
br(*perturb('BR'))
_,slots=read('BR',texts['BR'])
for i,k,a,b,g in slots:
 m=val(g);other=(m-1 if m%2 else m+1)
 for x in [other]+(list(range(8000002,8000007)) if m>=8000000 else []):
  br(*perturb('BR',a,a+len(fmt(m)),fmt(x)))
# ES: fix the original right hand sides (not a new derivation from each mutation).
# d=0 anchors the last flat row, so no post-processing there. Preserve all other d even at a modified block size.
def es(t,item):
 r,s=read('ES',t);base=val([g for i,k,a,b,g in s if k=='z'][-1]);assert r[-2:]==[(50001,100000),(100001,None)]
 m=re.search(r'un Concejal más por cada ([\d.]+) residentes( o fracción)?, añadiéndose uno más cuando el resultado sea un número (impar|par)\.',t)
 w=val(m[1]);off=w-1 if m[2]else 0;par=int(m[3]=='impar');assert w>0
 name='a'+str(len(log))
 lean.append(f'''def {name} (d : Nat) :=
  let n := {base} + (d + {off})/{w}
  if d = 0 then {base} else if n % 2 = {par} then n+1 else n''')
 lean.append(f'example : {name} 0 = {base} := by decide')
 # Concrete refuters chosen by hand: baseline, first extra resident, both sides of first step of size two.
 wrong=0 if base!=25 else 1 if par or not m[2] else 2*min(w,100000)+1 if w!=100000 else None
 st=0 if not (m[2] and not par and base%2) else 2*min(w,100000) if w!=100000 else None
 if wrong is None:lean.append(f'example (d : Nat) : {name} d = 25 + 2*((d+199999)/200000) := by unfold {name}; dsimp only; repeat\' first | omega | split')
 else:lean.append(f'example : {name} {wrong} ≠ 25 + 2*(({wrong}+199999)/200000) := by decide')
 if st is None:lean.append(f'example (d : Nat) : {name} (d+1) = {name} d + (if d % 200000 = 0 then 2 else 0) := by unfold {name}; dsimp only; repeat\' first | omega | split')
 else:lean.append(f'example : {name} ({st}+1) ≠ {name} {st} + (if {st} % 200000 = 0 then 2 else 0) := by decide')
 log.append(dict(**item,base_seats=base,width=w,largeES=wrong is None,jumps=st is None,counter_d=[wrong,st]))
es(*perturb('ES'))
_,slots=read('ES',texts['ES'])
for i,k,a,b,g in slots:
 if k=='z':
  for shift in ([1,2,-1,-2,4] if i==8 else [2]):es(*perturb('ES',a,b,str(val(g)+shift)))
for token,changes in [('100.000 residentes o', ['99.999 residentes o','100.001 residentes o','50.000 residentes o','110.000 residentes o','200.000 residentes o']),(' o fracción',['']),('número par',['número impar'])]:
 a=texts['ES'].index(token);assert texts['ES'].count(token)==1
 for x in changes:es(*perturb('ES',a,a+len(token),x))
for name in ['brHole','brFails','brRepair','largeES','jumps']:
 print(name,sum(not a[name]for a in log if name in a),sum(name in a and 'after' in a for a in log))
assert len(log)==147
# Save artifacts as a pair; verify source hashes on replay.
module='\n'.join(lean)+'\n';(R/'Seams.lean').write_text(module)
(R/'tables2.json').write_text(json.dumps(dict(reader=sha(P(__file__).read_bytes()),lean=sha(module),inputs=sources,modules={k:sha(get(k)) for k in ['Six','Bands','Seats']},tests=log),ensure_ascii=False))
