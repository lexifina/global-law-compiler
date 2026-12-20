"""Shuffled withheld-label numerical challenge.
Producer sees inputs and expected outputs. Reviewers see only predictions
of Boolean programs with anonymous IDs on trials. Scoring happens last.
"""
import sys,json,gzip,hashlib,collections as C,itertools as I
from pathlib import Path as P
assert __debug__
H=lambda b:hashlib.sha256(b).hexdigest()
def dump(name,x):
 b=gzip.compress((json.dumps(x,sort_keys=True,separators=(',',':'))+'\n').encode(),mtime=0)
 p=P(name+'.json.gz')
 if sys.argv[1]=='stage':
  with p.open('xb') as f:f.write(b)
 else:assert p.read_bytes()==b

def read(n):return json.load(gzip.open(n+'.json.gz'))

def design():
 src=read('sources')['rows'];held=[];states={}
 for s in src:
  for v in [s,s['twin']]:
   (a,b),(c,d)=v['rules']['rows'];assert a==b;held.append((a,c,d))
 def contract(a,c,d):return c<=a<=d
 # avoid trivial 2-coordinate-only or box-size-only contracts
 programs={'ordinary':contract,'swapped':lambda a,c,d:d>=a and not a<c,
   'upper-only':lambda a,c,d:a==d,'lower-only':lambda a,c,d:a==c,
   'strict-left':lambda a,c,d:c<a<=d or c==d==a,
   'endpoints':lambda a,c,d:a in (c,d),'union':lambda a,c,d:True,
   'closed-range':lambda a,c,d:a in range(c,d+1)}
 blind=[];gold={};meta=json.load(open('point-counts.json'))['grammar']['extra']
 examples=held+[(w['a'],w['c'],w['d']) for w in meta]
 for ix,s in enumerate(src):
  l,h=s['domain'];off=h+ix+1
  # Translated signed hold-outs not in probe design; widths 3..7, strictly > historical gaps.
  width=3+ix%5;lo=-off-width;hi=-off
  trials=[(x,lo,hi) for x in [lo-1,lo,lo+width//2,hi,hi+1]]+[(hi,hi,hi)]
  for kind,f in programs.items():
   i=H((s['id']+';'+kind).encode());assert i not in gold
   local=held[2*ix:2*ix+2];panel=local+examples[-2:]
   blind.append([i,[[a,c,d,f(a,c,d)] for a,c,d in panel]])
   gold[i]=[s['id'],kind,[[a,c,d] for a,c,d in trials if f(a,c,d)!=contract(a,c,d)]]
   states.setdefault(kind,{}).update({z:f(*z) for z in panel})
 assert all(all(m[z]==contract(*z) for z in held) for k,m in states.items() if k in ('ordinary','swapped','closed-range','upper-only','strict-left','endpoints'))
 dump('challenge',sorted(blind));dump('key',gold)

def review():
 # no key, originals, point library or label imports. Block if disagreement, cite first offending test.
 def baseline(p):return next((i for i,(a,c,d,b) in enumerate(p[:2]) if (max(a,c)<=min(a,d))!=b),None)
 def extended(p):return next((i for i,(a,c,d,b) in enumerate(p) if bool({a}.intersection(range(c,d+1)))!=b),None)
 dump('predictions',[[i,baseline(p),extended(p)] for i,p in read('challenge')])

def score():
 pred=read('predictions');frozen=H(P('predictions.json.gz').read_bytes());key=read('key');obs=read('challenge')
 assert [k for k,*_ in pred]==sorted(key)
 counts=C.defaultdict(C.Counter);kinds=C.defaultdict(C.Counter)
 for (k,*answers),(t,tests) in zip(pred,obs,strict=True):
  assert k==t;item,kind,errors=key[k];assert all(a<0 and c<0 and d<0 for a,c,d in errors)
  for name,ans in zip(('base','extended'),answers):
   hit=ans is not None;tag=('caught' if hit else 'miss') if errors else ('false' if hit else 'clean')
   counts[name][tag]+=1;kinds[kind][name+'_'+tag]+=1
   if hit:
    a,c,d,y=tests[ans];assert (not(a<c or a>d))!=y and errors
  assert (answers[1] is not None)==bool(errors)
 assert H(P('predictions.json.gz').read_bytes())==frozen
 print('reviewers',dict(counts));dump('paired-results',dict(predictions=frozen,totals=counts,classes=kinds))
if __name__=='__main__':
 assert sys.argv[1] in ('stage','check');{'design':design,'review':review,'score':score}[sys.argv[2]]()
