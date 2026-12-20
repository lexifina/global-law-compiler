from pathlib import Path as P
import re,sys
assert __debug__
labels='base stable unordered empty gapless blind prefix'.split()
lines=P('plan/wire').read_text().splitlines()
for k in ([sys.argv[1]] if len(sys.argv)>1 else labels):
 ans=P('out/'+k+'.lines').read_text().splitlines()
 bits=P('plan/'+k+'.bits').read_text().strip()
 assert set(ans)=={'0','1'} and len(ans)==len(lines)==len(set(lines)) and ''.join(ans)==bits
 changes=sum(a!=b for a,b in zip(bits,P('plan/base.bits').read_text()))
 assert (changes==0)==(k in ['base','stable'])
 print(k,len(ans),bits.count('1'),changes)
 if len(sys.argv)==1:
  modules=P('out/modules').read_text().splitlines() if k=='base' else ['Inspect','Driver']+['Proof']*(k=='stable')
  assert sorted(P('out/check/'+k).read_text().splitlines())==sorted('replaying '+m for m in modules)
  text=P('out/'+('' if k=='base' else k+'.')+'build').read_text()
  assert not re.search('warning:|error:',text)
  names={'Driver.run'}|({'Strip.exact'} if changes==0 else set())
  if k=='base':names.update(re.findall('^#print axioms (Panel.apply[0-9]+)$',P('src/Cases.lean').read_text(),re.M));assert len(names)==112
  ax=re.findall("'([^']+)' depends on axioms: \\[([^\\]]+)\\]",text)
  assert {a for a,b in ax}==names and len(ax)==len(names)
  for a,b in ax: assert set(b.split(', '))<={'propext','Quot.sound','Classical.choice'}
