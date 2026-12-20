"""Closed kernel applications of the original equivalences to live integer streams.
No fixture admitted. Write in fresh scratch. Caller rechecks the sources and
rebuilds the Lean import closure first. All proofs printed with dependencies."""
from live import *

def vec(a):
 need(3<=len(a)<=10 and all(type(x)is int and 0<=x for x in a),'stream')
 return '('+J(a)+' : List Int)'

def term(k,a,b):
 x,y=vec(a),vec(b);n='('+str(b[0])+' : Int)'
 # explicit targets, not just typechecking the equivalence on both sides
 return [([b[0],a],n+' '+x,f'¬ ∃ z ∈ {x}, z = {n}'),
  ([a,b],x+' '+y,f'∃ z, z ∈ {y} ∧ z ∉ {x}'),
  ([a,b],x+' '+y,f'¬ ∀ z, z ∈ {x} ↔ z ∈ {y}'),
  ([a,b],x+' '+y,f'∃ l z r, {x} = l ++ r ∧ {y} = l ++ z :: r'),
  ([a],x,f'¬ {x}.Nodup'),
  ([a],x,f'∃ l z r, {x} = l ++ z :: z :: r'),
  ([a],x,f'∃ l i j r, {x} = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j'),
  (['StreamQ.drop',a],'StreamQ.drop '+x,f'∃ l i j r, {x} = l ++ i :: j :: r ∧ StreamQ.drop i j = true')][k]

def elaborations():
 for n,h in [('voter.sha','713ca05700584d2479d06a4a111611898a899ad1b701a101ee26a2cdfab417cb'),('run.sha','ae36ab5debb2b97fd501f46fbc3739c60e1d92bd5c9f987302353ccfce98352f')]:
  need(H(Path(n).read_bytes())==h,n);subprocess.run(['sha256sum','-c','--quiet',n],check=True)
 g=data('pairs.gz');rows=data('live.gz');need(len(g)==len(rows)==474,'pairs');
 for k,tag in enumerate(TAGS):
  cls=tag.capitalize();th='Juris.'+tag+'_spec';seen={}
  for row,p in zip(rows,g):
   need(param(p)==row['request'],'binding');j,bits=row['answer'].split(' ')
   need(j==p['id']==row['id']and re.fullmatch('[01]{8}',bits),'id');b=['false','true'][int(bits[k])]
   need((tag in row['active'])==(b=='true'),'tag')
   args,call,spec=term(k,p['a'],p['b']);q=key([th,args]);m=len(seen)
   name=f'StreamProof.{cls}.case_{m:04}';file=f'Batch{cls}{m//80}'
   d=seen.setdefault(q,dict(key=q,theorem=th,args=args,call=call,spec=spec,answer=b,name=name,module=file,pairs=[]))
   need((d['args'],d['spec'],d['call'],d['answer'])==(args,spec,call,b),'same key');d['pairs'].append(j)
  need(len(seen)>=100,'too few');yield from seen.values()

def body(d):
 th=d['theorem'];name=d['name'];b=d['answer'];p=d['spec'];c=d['call']
 return (f'theorem {name} : StreamQ.polarity {b} ({p}) :=\n'
         f'  StreamQ.certify ({th} {c}) (by decide)\n#print axioms {name}\n')

def generate():
 ds=list(elaborations());print(len(ds),Counter((v['theorem'],v['answer'])for v in ds));replay('applied.gz',ds)
 blocks={}
 for d in ds:blocks.setdefault(d['module'],'import Queue\n\n');blocks[d['module']]+=body(d)
 for n,s in blocks.items():
  f=Path(n+'.lean')
  if sys.argv[1:]==['write']:need(not f.exists(),n);f.write_bytes(s.encode())
  need(f.read_bytes()==s.encode(),'source '+n)

def verify():
 ds=data('applied.gz');wants={}
 for d in ds:wants.setdefault(d['module'],[]).append(d['name'])
 for m,names in wants.items():
  log=Path(m+'.log').read_text().splitlines();need(len(log)==len(names),'failure '+m)
  for s,name in zip(log,names):
   matched=re.fullmatch("'"+re.escape(name)+"' depends on axioms: \\[([^]]+)\\]",s)
   if not matched:need(s==f"'{name}' does not depend on any axioms",s[:200]);continue
   need(set(matched.group(1).split(', '))<={'propext','Classical.choice','Quot.sound'},name)
  need(Path(m+'.olean').stat().st_size>0,m)
 print('axioms',len(wants),sum(map(len,wants.values())))
if __name__=='__main__':
 frozen();generate()
 if sys.argv[1:]==['check']:verify()
