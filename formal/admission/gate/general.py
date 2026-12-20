from cards import *
import tempfile,os
bridges=(HERE/'Bridges.lean').read_text();head,body=bridges.split('namespace Boundary\n');head+='namespace Boundary\n';end='\nend Boundary\n'
units={s.split()[0]:'theorem '+s.strip() for s in body.split('end Boundary')[0].split('theorem ')[1:]}
info={
'gapEdge':('For integer endpoints with first start at most first end plus one and last end at least second start minus one, the search from first start through last end finds a missing point exactly when second start exceeds first end plus one.','gapTest',201,20,dict(l=(4,1,3,3),r=(1,1,4,1))),
'commonEdge':('Two nonempty closed integer ranges with first start no later than second end intersect exactly when the second start is at most the first end.','touch',2,20,dict(l=(4,2,2,4),r=(0,4,3,1),order=(5,6,1,2))),
'fastPair':('Under those nonempty closed integer and endpoint order checks, replace the search for a gap or overlap by testing whether the next start differs from end plus one.','gapTest touch',2,20,dict(l=(4,2,2,4),r=(0,4,3,1),order=(5,6,1,2))),
'february':('For years 1 to 9999 the date check accepts 29 February exactly in multiples of four, excluding non-four-hundredth centuries.','badDate',122,207,dict(lo=(0,),hi=(10000,))),
'repeat400':('For positive years, adding 400 years adds exactly 146097 to this day index. Not proof of the epoch.','ordinal',16,49,dict(pos=(0,1,1))) }
# Library dependency is included in the target so checks can be replayed without a special olean
def material(n):return head+('\n'.join(units[x] for x in ['gapEdge','commonEdge'])+'\n' if n=='fastPair' else '')+units[n]+end

uses={
 'gapEdge':'Reduce missing-point search for two closed ranges to one comparison.',
 'commonEdge':'Reduce intersection of two closed ranges to one comparison.',
 'fastPair':'Check the join shortcut used by forest.cells after domain validation, conditional on reading both rows as ranges on one integer scale.',
 'february':'Check the leap-century branch of Gregorian date validation; not a proof of the remaining calendar.',
 'repeat400':'Sanity check on the day-index translation in weekday comparisons; not proof of a historical weekday.'}
meaning={
 'gapEdge':'Printed first-column ranges skip 763; twin has no missing integer.',
 'commonEdge':'Printed integer ranges share an endpoint; twin has none in common.',
 'fastPair':'Printed ranges overlap; twin is adjacent.',
 'february':'29 February 2009 fails Gregorian validity; 29 February 2000 passes.',
 'repeat400':'Printed weekday fails Monday-zero comparison; twin matches. The shift law holds on both.'}
def gcard(n):
 text,_,i,j,drop=info[n]
 return dict(kind='Lean',id=n,sentence=text,scope=units[n].split(':= by')[0],falsifier='Any allowed input reversing the equality or equivalence; trying the same claim without each bound fails at '+J(drop),witness=anchors[i],failure=anchors[j],failureMeaning=meaning[n]+' Opposite operational label, not a refutation of a universal theorem.',extracted='forest.cells/dates',checked='source.py + Lean 4.35.0',tools=digests(True),graph=names(i,True),failureGraph=names(j,True),uses=uses[n]+' Audit candidate only.',statement=H(material(n).encode()))

def expr(n):return re.split(r'\)\s*:\s*',units[n].split(':= by')[0],maxsplit=1)[-1].strip()
def hyps(n):return {k:v for k,v in re.findall(r'\((\w+) : ([^()]+)\)',units[n].split(':= by')[0]) if v!="Nat"}
def subst(n,s,vs):
 for v,x in zip(['y','m','d'] if n in ('repeat400','february') else list('abcd'),vs):s=re.sub(r'\b'+v+r'\b',str(x),s)
 return s

def operational(n,op):
 if op[0]==2:
  _,a,b,c,d=op;gap=f'gapTest ({a},{d}) [({a},{b}),({c},{d})]';touch=f'touch ({a},{b}) ({c},{d})'
  if n=='gapEdge':return gap,b+1<c
  if n=='commonEdge':return touch,c<=b
  return '('+gap+' || '+touch+')',b+1!=c
 _,y,m,d,*w=op
 if n=='february':return f'badDate {y} {m} {d}',decide(op)
 return f'decide (ordinal {y} {m} {d} % 7 ≠ {w[0]})',decide(op)

def challenge(n,ev):
 tests=[];cases=info[n][-1];prop=expr(n);hy=hyps(n);seen=set()
 for omit,vs in cases.items():
  pre=' ∧ '.join(f'({p})' if l!=omit else '¬('+p+')' for l,p in hy.items())
  tests.append('example : '+subst(n,pre+' ∧ ¬('+prop+')',vs)+' := by decide')
 for i,rows0 in ev.items():
  for idx,(op,b,h) in enumerate(rows0):
   query,ans=operational(n,op)
   if idx==0:assert ans==(i==info[n][2])==b,'L011'
   tests.append(f'example : {query} = {str(ans).lower()} := by decide')
   vs=op[1:] if op[0]==2 else op[1:2] if n=='february' else op[1:4]
   if tuple(vs) in seen:continue
   seen.add(tuple(vs));pre=' ∧ '.join('('+p+')' for p in hy.values())
   tests.append('example : '+subst(n,pre+' ∧ ('+prop+')',vs)+' := by decide')
 return '\n'.join(tests)

def lean(s):
 with tempfile.NamedTemporaryFile(dir=HERE,suffix='.lean',mode='w') as t:
  t.write(s);t.flush()
  return subprocess.run([str(P('~/.elan/bin/lean').expanduser()),'+leanprover/lean4:v4.35.0','-j1',t.name],capture_output=True,text=True,timeout=28)

def prove(c,p):
 n=c['id']
 if n not in info:return ['PROFILE'],{}
 exp=gcard(n)
 from main import graph,diagnose
 bad=diagnose(c,exp)
 if p!=material(n):
  bad.append('STATEMENT')
  if re.search(r'\b(sorry|axiom|native_decide|admit)\b',p):bad.append('AXIOMS')
  if p.count('theorem ')>material(n).count('theorem '):bad.append('L009')
  if re.search(r':\s*True\b|:= by (?:rfl|trivial)\b',p):bad.append('L002')
 if bad:return sorted(set(bad)),{}
 text,defs,i,j,cases=info[n];ev=evidence([i,j])
 assert ev[i][0][1]!=ev[j][0][1],'L011'
 a=lean(p+'\nopen Boundary\n#print axioms Boundary.'+n+'\n'+challenge(n,ev))
 assert not a.returncode and 'sorry'not in a.stdout,a.stdout[:180]
 ax=a.stdout.strip().split('axioms:')[-1].strip().strip('[]').split(', ')
 assert set(ax)<={'propext','Classical.choice','Quot.sound'},'AXIOMS'
 attacks={}
 for d in defs.split():attacks['hide:'+d]=('#seal '+d+' as hidden\n',re.sub(r'\b'+d+r'\b','hidden',units[n]))
 for l,ps in hyps(n).items():attacks['remove:'+l]=('',units[n].replace('('+l+' : '+ps+')',''))
 wrong={'gapEdge':('b+1 < c','b+1 ≤ c'),'commonEdge':('c ≤ b','c < b'),'fastPair':('b+1 ≠ c','b+1 = c'),'february':('y%400 = 0','y%200 = 0'),'repeat400':('146097','146096')}
 attacks['false law']=('',units[n].replace(*wrong[n]))
 report={}
 for k,(seal,attack)in attacks.items():
  u='import Seal\n'+p.replace(units[n],seal+attack);a=lean(u)
  assert a.returncode==1 and 'error:'in a.stdout,k+' survived or inconclusive'
  fail=a.stdout.split('error:')[1].lstrip();assert fail.startswith(('Tactic `rewrite` failed:', 'Tactic `split` failed:', 'Tactic `unfold` failed') if k.startswith('hide:') else 'omega could not prove the goal:'), 'unexpected rejection: '+fail[:45]
  report[k]=a.stdout.split('error:')[1].split('\n')[0][:110]
 return [],dict(links={str(i):[(op,b,h)for op,b,h in rows] for i,rows in ev.items()},axioms=ax,countermodels=cases,expected_failures=report,real_checks=len(ev[i])+len(ev[j]))

if __name__=='__main__':
 for n in units:
  (HERE/'cards'/(n+'.lean')).write_text(material(n));(HERE/'cards'/(n+'.json')).write_text(J(gcard(n))+'\n')
  try:print(n,prove(gcard(n),material(n)),flush=True)
  except Exception as e:print(n,type(e).__name__,str(e)[:220],flush=True)
