from certify import *

def extra(op,r):
 x=r[0];y=r[1] if len(r)>1 else []
 def n(x):return '('+str(int(x))+')'
 def vec(row):return '['+','.join(n(z) for z in row)+']'
 def symbol(w):return vec(map(ord,w))
 def many(row):return '(['+','.join(symbol(w) for w in row)+'] : List (List Nat))'
 if op=='absent':return 'absent_spec',symbol(x[0])+' '+many(y)
 if op in ('sets','subset'):return ('lists_spec' if op=='sets' else 'omitted_spec'),many(x)+' '+many(y)
 if op in ('limit','capacity','gt','floor','both','neither','outside','short','product'):
  f={'capacity':'limit','gt':'limit','short':'void','outside':'out'}.get(op,op)
  return f+'_spec',' '.join(map(n,x+y))
 if op=='length':return 'year_spec',symbol(x[0])
 if op=='sum':return 'sum_spec',n(x[0])+' '+vec(y)
 if op=='balance':return 'balance_spec',vec(1 if s=='(' else -1 for s in x[0])
 if op=='weekday':return 'weekday_spec',' '.join(map(n,x[0].split('-')+y))+' (by decide)'
 def tuples(c,k=2):return '['+','.join('('+','.join(map(n,p))+')' for p in zip(*[iter(c)]*k))+']'
 if op in ('empty','overlap','cycle','diff','reach'):
  cells=' '.join(map(n,x))+' '+tuples(y) if op=='reach' else tuples(x,3 if op=='diff' else 2)
  return op+'_spec',cells
 def bit(x):return str(int(x)>0).lower()
 if op=='defeat':return 'defeat_spec','['+','.join('('+n(z)+','+bit(j)+')' for z,j in zip(*[iter(x)]*2))+']'
 def lit(t):return f'({abs(int(t))},{bit(t)})'
 if op=='sat':return 'sat_spec','['+','.join('['+','.join(map(lit,row))+']' for row in r)+']'
 if op=='fixed':
  def dep(t):return '.inl '+('true' if t=='T' else 'false') if t in ('T','F') else '.inr '+lit(t)
  return 'fixed_spec','['+','.join(f'({i+1},{dep(t)})' for i,t in enumerate(x))+']'
 return verified(op,r)

def reflect(k,rows,b,h,ray=False):
 th,s=extra(T[k]['op'],rows)
 if ray:
  assert k=='eligibility' and all(len(x)==1 and re.fullmatch('Age[1-9][0-9]*',x[0]) for x in rows)
  th,s='ages_spec',' '.join(x[0][3:] for x in rows)
 assert type(b)==bool and re.fullmatch('[a-f0-9]{64}',h)
 return f'theorem q_{h} : verifiedClaim ({th} {s}) {str(b).lower()} := by\n  apply checked; decide +kernel\n#print axioms q_{h}\n'

def kernel(file,src,count):
 file.write_text(src);b=resource.getrusage(resource.RUSAGE_CHILDREN)
 p=subprocess.run([str(Path.home()/'.elan/bin/lean'),'-j1',str(file)],cwd=root,env=dict(os.environ,LEAN_PATH='.'),capture_output=True,text=True,timeout=80)
 u=resource.getrusage(resource.RUSAGE_CHILDREN);stats=dict(cpu=u.ru_utime+u.ru_stime-b.ru_utime-b.ru_stime,rss_kb=u.ru_maxrss,n=count,source=digest(src))
 if p.returncode:print(p.stderr[:500], '\n'.join(l for l in p.stdout.splitlines() if not l.startswith("'q_"))[:1000]);raise ValueError(p.returncode)
 verify(p.stdout,count);file.with_suffix('.axioms').write_text(p.stdout);file.with_suffix('.json').write_text(canonical(stats));print(stats)

def events():
 from catalogue import read
 src=head;routed=read('events/routed.json');idx=read('events/locked.json')
 for i,h in idx.items():
  l=read('locks/'+h+'.json');c=open_lock(l);assert l['sha256']==h==routed[i]['sha256']
  src+=reflect(c['type'],c['rows'],routed[i]['check_result'],h,i[0]=='E')
 kernel(root/'events/Results.lean',src,len(idx))

def check():
 from bridge import controls
 src=head;n=0;missing=set()
 for k,r in T.items():
  if r['op'] in ('record','reader'):continue
  for i,rows in enumerate(controls(k)):
   try:src+=reflect(k,rows,bool(i),digest([k,rows]));n+=1
   except ValueError as e:assert e.args==(r['op'],);missing.add(r['op'])
 print('left',sorted(missing));kernel(root/'Control.lean',src,n)

if __name__=='__main__':events();check()
