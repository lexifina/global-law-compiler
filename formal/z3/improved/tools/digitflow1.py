"""Post-inspection IE digit-stream controls, NOT a translation.
Canonical stream: keep all digit runs; move an article before its dependent numbers
in two EN constructions; include exactly three GA time spellings. No text equality claim.
"""
import re
from reforder1 import H,patterns
SINGLE=rb'(?<![A-Za-z])paragraph (?P<first>[0-9]+) of Article (?P<article>[0-9]+)(?![0-9A-Za-z])'
WORDS={'ocht mí dhéag':(18,'months'),'deich mbliana':(10,'years'),'cúig lá dhéag':(15,'days')}

def flow(raw,lang):
 assert lang in ('en','ga');raw.decode()
 atoms={m.start():(m.end(),int(m[0]),'digit') for m in re.finditer(rb'[0-9]+',raw)}
 swaps={};source={}
 if lang=='en':
  for p in [patterns['en'],SINGLE]:
   for m in re.finditer(p,raw):
    order=[m.start(k) for k in ['article','first','second'] if k in m.groupdict()]
    assert set(order).isdisjoint(source) and all(k in atoms for k in order)
    for k in order:source[k]=m.span()
    swaps.update(zip(sorted(order),order))
  for m in re.finditer(rb'(?<![0-9a-zA-Z])([0-9]+) (years|months|days)\b',raw):
   k=m.start();assert k not in swaps and atoms[k][0]==m.end(1)
   atoms[k]=(m.end(1),int(m[1]),m[2].decode());source[k]=m.span()
 else:
  text=raw.decode()
  for word,(v,unit) in WORDS.items():
   for m in re.finditer(r'(?<!\w)'+re.escape(word)+r'(?!\w)',text):
    k=len(text[:m.start()].encode());e=k+len(word.encode());assert k not in atoms
    atoms[k]=(e,v,unit);source[k]=(k,e)
 out=[]
 for u in sorted(atoms):
  k=swaps.get(u,u);e,n,unit=atoms[k];a,b=source.get(k,(k,e))
  out.append(dict(start=k,end=e,sha=H(raw[k:e]),value=n,unit=unit,cue=[a,b],cue_sha=H(raw[a:b])))
 assert sorted(t['start'] for t in out)==sorted(atoms)
 return out

def signature(stream):return [(t['value'],t['unit']) for t in stream]

def mutate(raw,t):
 i,j=t['start'],t['end'];old=raw[i:j];assert H(old)==t['sha']
 if old.isdigit():
  last=old[-1];new=old[:-1]+bytes([last+1 if last<57 else 48]);expect=t['value']+(-9 if last==57 else 1),t['unit']
 else:
  word=old.decode();replacement=next(w for w in WORDS if w!=word)
  new=replacement.encode();expect=WORDS[replacement]
 return raw[:i]+new+raw[j:],expect
