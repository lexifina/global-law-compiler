"""Re-use all pinned Review checks and include all 29 new named statements."""
import re,sys
from pathlib import Path as P
old=P('../generated/Review.lean')
if not P('../SNAPSHOT.sha256').exists():old=P('../Review.lean')
s=old.read_text();before,after=s.split('#assert_statement ',1)
out='import DomainTheorems\n'+before+'#assert_spec_module Extra\n#assert_spec_module AllPackets\n#assert_statement '+after
names=[]
for mod in ['Bridge','Extra','Path','All']:
 text=P(mod+'Theorems.lean').read_text()
 ns,=re.findall('(?m)^namespace (\\w+)$',text)
 names.extend(ns+'.'+n for n in re.findall('(?m)^theorem (\\w+) ',text))
if len(set(names))!=29 or len(names)!=29:raise ValueError(names)
out+=''.join('#assert_statement '+n+'\n' for n in names)
out+='''
example : ∀ (input : List Int) (b : Bool), vote input = some b ↔ Contract.packet input b := Contract.all
example : ∀ (input : List Int), vote input = none ↔ ¬∃ b, Contract.packet input b := Contract.rejected
'''
targets=re.findall(r'(?m)^#assert_statement (\S+)$',out)+re.findall(r'(?m)^#assert_(?:implementation|dispatch) .* via (\S+)$',out)
if len(set(targets))!=125 or len(targets)!=125:raise ValueError('targets')
targets.remove('Juris.replay_spec')
for target in targets:out+='#assert_live '+target+' via Hit.'+target.replace('.','_')+'\n'
path=P('MigrationReview.lean')
if sys.argv[1:]==['write']:path.write_text(out)
elif out!=path.read_text():raise ValueError(path)
