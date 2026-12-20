"""Kernel check movements and profile projections in the same order as the tested solver."""
import gzip,json
from itertools import permutations,product
x=json.load(gzip.open('ar-result.gz'));y=json.load(gzip.open('ar-projection.gz'))
ps=list(map(''.join,permutations('ABC')))
ks=[s+'_'+t for s,t in product(ps,repeat=2) if s.replace('A','')==t.replace('A','') and s.index('A')>=t.index('A')]
assert ks==sorted(x['profile'])
print('import Flow\nopen Runoff\n')
n=0
def write(m,check):
 global n
 assert sorted(m)==ks
 def tag(a):return '⟨'+','.join(map(str,a))+'⟩'
 def col(i):return tag([sum(v for k,v in m.items()if k[i:i+3]==s) for s in ps])
 print('example : let p : Plans := '+tag([m[k]for k in ks])+'; p.prior = '+col(0)+' ∧ p.later = '+col(4)+check+' := by')
 print('  dsimp only; constructor; · rfl')
 if check: print('  constructor; · rfl\n  unfold Plans.switches Profile.strict Profile.second Profile.wins Profile.loses Profile.versusB Profile.versusC\n  decide')
 else:print('  rfl')
 n+=1
for key in ks:write({k:int(k==key)for k in ks},'')
for k,v in x['runs'].items():
 if k in ['minimum','clean','any'] or k.startswith('atMost'):
  if v['z3']=='sat':write(v['model'],' ∧ p.switches')
write(x['runs']['opposite']['model'],' ∧ ¬p.switches');write(y['ties'],' ∧ ¬p.switches')
print('-- cases',n)
