import post as p
assert p.calls==0 and len(p.Q)==len(p.ids)==663 and len(p.result)==len(p.family)
p.save(p.Path('qa/union.json'),dict(question=p.Q,stats=p.result,joined=len(p.Q),version=p.ver,classes=p.family,note='V7 tuned denominator before language gates. Singleton numerical pin vs imported label, not target existence. Time cues, head cues and nearby ranges not necessarily legal relationships.'))
