"""Power filter, union and two-point reduction.
Software relation only. Run from a group's review directory; no legal input.
"""
import sys,hashlib,json,ast
from pathlib import Path as P
sys.path.insert(0,str(P('../../tools').resolve()))
from induct_union1 import expr,mem,ne,dis,con,diff,choose
import mixed_plain1 as plain
assert __debug__
H=lambda b:hashlib.sha256(b).hexdigest()
Z3='1bfaf5bbe81fd0b7800500ee08eef426aaabe18f8b9c4c4c32adffcd72f86cd5'
def link():
 path=P(plain.__file__); assert H(path.read_bytes())=='7c40e981a46f306c1b34f8f38f56c569a3010fab88cd9a88c0920d45b9f16b7d'
 body=next(n for n in ast.parse(path.read_bytes()).body if getattr(n,'name',None)=='cached')
 power=ast.parse('''if t=='power':
 return merge(p for a in r['acts'] for p in cut([a['when']],[g['when'] for g in r['grants'] if a['actor']==g['actor']]))''').body[0]
 cut=ast.parse('def cut(x,y):return difference(l,h,x,y)').body[0]
 for node in (power,cut):assert sum(ast.dump(n)==ast.dump(node) for n in body.body)==1

def apply(r):
 # Inline the proved specialization only when its two obligations hold.
 a,b=r['acts']; grants=r['grants']; G={g['actor'] for g in grants}
 assert [a['when'],b['when']]==[[0,0],[1,1]]
 assert a['actor'] in {g['actor'] for g in grants if g['when'][0]<=0<=g['when'][1]}
 u=b['actor'] in {g['actor'] for g in grants if g['when'][0]<=1<=g['when'][1]}
 assert u==(b['actor'] in G)
 expected=() if u else ((1,1),)
 assert plain.runs('power',[0,1],r)==expected
 return [False,not u]

def cases():
 # prefix p = previously seen support of actor a at x. Append grant (b,[c,d]).
 window=mem('c','d'); same='(= a b)'; active=mem('e','f'); box=mem('l','h')
 support=dis('p',con(same,window))
 def keyed(cond,w):return choose(cond,dis('p',w),'p')
 # Empty granted-actor and hit sets. No prefix membership to preserve.
 yield 'filter_step',ne(support,keyed(same,window)),None
 yield 'ignore_window',ne(support,keyed(same,'true')),dict(x=0,c=1,d=1)
 yield 'ignore_label',ne(support,keyed('true',window)),dict(b=1)
 # prefix q = some actor in earlier activity set not in grant set, BEFORE clipping.
 # Appending an active row inserts a; either q was true or the new actor witnesses it.
 by_actor=con(box,choose(active,dis('q','(not p)'),'q'))
 previous=con(box,'q')
 def union(act,matched):return dis(previous,diff(con(box,act),matched))
 yield 'union_step',ne(by_actor,union(active,'p')),None
 yield 'skip_row',ne(by_actor,previous),{}
 yield 'invert_support',ne(by_actor,union(active,'(not p)')),dict(p=True)
 yield 'ignore_activity',ne(by_actor,union('true','p')),dict(e=1,f=1)
 yield 'ignore_box',ne(by_actor,dis(previous,diff(active,'p'))),dict(l=1,h=1)
 # Exactly two contributions at distinct slots. u and v mean time-specific support,
 # m is the time-blind inventory membership of the second actor. v implies m.
 original=dis(diff('(= x 0)','u'),diff('(= x 1)','v'))
 delta=ne(original,diff('(= x 1)','m'))
 first='u'; coverage='(=> m v)'; subset='(=> v m)'
 yield 'specialize',expr('and',first,coverage,subset,delta),None
 yield 'drop_first',expr('and',coverage,subset,delta),{}
 yield 'drop_coverage',expr('and',first,subset,delta),dict(x=1,u=True,m=True)
 # v -> m is structural, not an optional legal assumption; derive for a finite list.
 # r/s record previous active/any support for this actor. Check preservation.
 step=diff(dis('r',con(same,window)),dis('s',same))
 yield 'subset_step',con('(=> r s)',step),None
 yield 'subset_without_invariant',step,dict(r=True,b=1)
 yield 'background_clean',expr('and',first,coverage,subset,'v',expr('not',original)),dict(x=1,u=True,v=True,m=True)
 yield 'background_fault',expr('and',first,coverage,subset,original),dict(x=1,u=True)

def plan():
 link();ints='a b c d e f l h x'.split();flags='p q r s u v m'.split()
 defaults={**dict.fromkeys(ints,0),**dict.fromkeys(flags,False)}
 head=['(set-logic QF_LIA)']+[f'(declare-const {k} {t})' for keys,t in [(ints,'Int'),(flags,'Bool')] for k in keys]
 head+=['(assert (and (<= c d) (<= e f) (<= l h)))']
 lines=head.copy();cache={}
 for name,term,w in cases():
  body=[f'(assert {term})']; model=None
  if w is not None:
   assert not w.keys()-defaults.keys();model=defaults|w
   body.extend(f'(assert (= {k} {str(v).lower()}))' for k,v in model.items())
  key=H(' '.join(' '.join(head+body).split()).encode());assert key not in cache
  lines+=['(push 1)',*body,'(check-sat)','(pop 1)']
  cache[key]=dict(name=name,answer='unsat' if w is None else 'sat',witness=model)
 return ('\n'.join(lines)+'\n').encode(),cache

def checked():
 stream,cache=plan();assert P('power.smt2').read_bytes()==stream
 raw=P('power.out').read_bytes(); assert raw==''.join(v['answer']+'\n' for v in cache.values()).encode()
 return dict(solver='Z3 4.15.4',binary=Z3,input=H(stream),output=H(raw),queries=cache)
if __name__=='__main__':sys.stdout.buffer.write(plan()[0])
