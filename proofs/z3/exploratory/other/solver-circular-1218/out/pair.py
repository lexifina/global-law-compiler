# proof-id: pf-0b13a0e4a216
# not-a-proof: prints stored provisions; no claim about a law
# Semantic candidate graph. No conclusion about priority, exceptions or timing.
import json,re
nodes={}
for fn,idx in [('k',[1,5]),('held',[5])]:
 lines=open('logs/'+fn).readlines();places=json.loads(lines[-1])['places']
 for i in idx:
  v=places[i];t=json.loads(lines[i])[1]
  pat=r"in possesso di altra cittadinanza|becomes a citizen of some other country|não possuam outra nacionalidade"
  m=re.search(pat,t,re.I);assert m
  country=v['unit'];nodes[country]=(v['provision_key'],m[0],bool(re.search(r"nato all'estero|born outside|nascidos no estrangeiro",t[:m.start()].split('\n\n')[-1])))
print('from\tto\tcondition\tother_status_test\tlinked_keys')
for a,(key,clause,abroad) in nodes.items():
 for b,(k2,cl2,foreign) in nodes.items():
  if a!=b and abroad!=foreign:print(a,b,clause,cl2,key+' -> '+k2,sep='\t')
