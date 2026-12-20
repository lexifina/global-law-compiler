"""Emit a proof of each positive OR negative proposition, not an evaluation via a compiler.
Trust boundary: raw -> typed rows, symbol interning, proposition generation and file binding are outside Lean.
The proof imports only Juris; literals are integers independently validated here.
"""
from route import open_lock,canonical,root,T,digest
from pathlib import Path
import json,resource,os,subprocess,time,re

def verified(op,r):
 def n(x):return str(int(x))
 def cells(x):return '['+', '.join(n(i) for i in x)+']'
 def sym(x):return '['+', '.join(str(ord(i)) for i in x)+']'
 def words(x):return '['+', '.join(sym(t) for t in x)+']'
 x=r[0]
 if op=='dup':return 'duplicate_spec',f'({words(x)} : List (List Nat))'
 if op=='skip':return 'jump_spec',cells(x)
 if op=='repeat':return 'doubled_spec',f'({words(x)} : List (List Nat))'
 if op=='omit':return 'omission_spec',f'({words(x)} : List (List Nat)) {words(r[1])}'
 if op in ('ne','clash'):return 'compare_spec',f'({sym(x[0])} : List Nat) {sym(r[1][0])}'
 if op=='date':return 'calendar_spec',' '.join(map(n,x[0].split('-')))
 if op=='gap':
  def p(a,b):return '('+n(a)+','+n(b)+')'
  return 'gap_verified',p(*x)+' ['+', '.join(p(*a) for a in zip(*[iter(r[1])]*2))+']'
 raise ValueError(op)

def proof(k,rows,bit,pin):
 th,args=verified(T[k]['op'],rows)
 assert type(bit)==bool and re.fullmatch('[a-f0-9]{64}',pin)
 return f'theorem q_{pin} : verifiedClaim ({th} {args}) {str(bit).lower()} := by\n  apply checked; decide +kernel\n#print axioms q_{pin}\n'
head='''import Juris
open Juris
set_option maxRecDepth 4096
set_option maxHeartbeats 1000000
-- Extract the proposition to the RIGHT of a proved equivalence from a Boolean program.
def verifiedClaim {b : Bool} {P : Prop} (_ : b = true ↔ P) (sign : Bool) := if sign then P else ¬ P
theorem checked {b : Bool} {P : Prop} {cert : b = true ↔ P} {sign : Bool} (h : b = sign) :
    verifiedClaim cert sign := by
  cases sign <;> simp [verifiedClaim,←cert,h]
#print axioms checked
'''
def verify(result,count):
 lines=result.replace(chr(10)+chr(32),chr(32)).splitlines();assert len(lines)==count+1,lines[:5]
 for l in lines:
  assert 'does not depend' in l or 'depends on axioms:' in l and set(re.search(r'\[(.*)\]',l)[1].split(', '))<={'propext','Quot.sound','Classical.choice'},l

def validate():
 from replay_literal import read,P
 route=read('routed');src=head;n=0
 for i,h in read('locked').items():
  l=json.loads((root/'locks'/(h+'.json')).read_text());c=open_lock(l);assert h==route[i]['sha256']==l['sha256']
  src+=proof(c['type'],c['rows'],route[i]['check_result'],h);n+=1
 (P/'Approved.lean').write_text(src);before=resource.getrusage(resource.RUSAGE_CHILDREN)
 p=subprocess.run([str(Path.home()/'.elan/bin/lean'),'-j1','validation/Approved.lean'],cwd=root,env=dict(os.environ,LEAN_PATH='.'),capture_output=True,text=True,timeout=90)
 u=resource.getrusage(resource.RUSAGE_CHILDREN);stats=dict(cpu=u.ru_utime+u.ru_stime-before.ru_utime-before.ru_stime,rss_kb=u.ru_maxrss,n=n,source=digest(src))
 if p.returncode:print(p.stderr[:500], '\n'.join(l for l in p.stdout.splitlines() if not l.startswith("'q_"))[:1000]);raise ValueError(p.returncode)
 verify(p.stdout,n);(P/'approved.axioms').write_text(p.stdout);(P/'lean.json').write_text(canonical(stats));print(stats)
if __name__=='__main__':validate()
