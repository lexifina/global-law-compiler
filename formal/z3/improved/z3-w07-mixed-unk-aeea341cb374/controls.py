# proofimp-z3-20261217-1140
from panel import *
# Synthetic material only; no supplier tokens. Freeze predicted checker booleans before evaluation.
def predict():
 for n in [3,4,5,7,9]:
  for start in [1,7,48,97]:
   v=list(range(start,start+n));clean=''.join(f'({x}) z\n' for x in v)
   cases=[('original',clean,True,True),('inline',clean.replace('z','é (1)'),True,True),
          ('distant tie',clean.replace(f'({v[-1]})',f'({start})'),False,False),
          ('gap',clean.replace(f'({v[-1]})',f'({v[-1]+1})'),False,True),
          ('shift',''.join(f'({x+1}) z\n' for x in v),False,True),
          ('transposition',''.join(f'({x}) z\n' for x in v[:-2]+v[-2:][::-1]),False,True)]
   for kind,text,N,D in cases:yield dict(kind=kind,n=n,s=start,text=text,expect=[N,D])
 # Same printed labels, two explicit groups. Joining creates failures; grouping resets.
 yield dict(kind='new parent',n=4,s=1,text='Group A\n(1) z\n(2) z\nGroup B\n(1) z\n(2) z\n',expect=[False,False])

def evaluate_text():
 from build import evaluate
 import wave5,blind_extract
 out=[];counts=collections.Counter()
 for c in predict():
  text=c['text'];d=dict(text=text,fields=blind_extract.fields(text),source={'locator':{'start':0}})
  labels=wave5.labels(d)['arabic'];v=[p['value']for p in labels]
  assert len(v)==c['n']
  for p in labels:
   token=text.encode()[p['start']:p['end']];assert H(token)==p['sha'] and int(token)==p['value']
  got=[evaluate(f,v,c['s'])[0] for f in ['next','distinct']];assert got==c['expect']
  if c['kind']=='new parent':
   assert all(evaluate(f,a,1)[0]for f in ['next','distinct'] for a in [v[:2],v[2:]])
  elif c['kind']!='original':
   for j,k in enumerate(['N','D']):counts[k+(' stable' if got[j] else ' flip')]+=1
  out.append(dict(values=v,got=got,sha=H(text.encode()),spans=labels))
 print('text cases',len(out),'excluding baseline and reset:',dict(counts));return out
if __name__=='__main__':
 put('text.predictions',b''.join(wire(x)+b'\n' for x in predict()),sys.argv[1:]==['prepare'])
 if sys.argv[1:]!=['prepare']:put('text.jsonl',b''.join(wire(x)+b'\n' for x in evaluate_text()),sys.argv[1:]==['stage'])
