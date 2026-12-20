"""construct new paired controls and answer keys without calling review code.
Each seed selects a fresh coordinate, length, slot order or graph spelling. Output negative, positive, exact positive set.
"""
import copy

def fresh(t,k):
 # A seam x with space on both sides. Alternate between a missing and a double-covered seam where applicable.
 l=k%100003-50001;x=l+3+(k//100003)%257;h=x+2+(k//257)%97;d=[l,h];rev=k%2
 name=str(k);hit=[x,x]
 if t=='bands':
  n={'rows':[[l,x-1],[x,h]]};p=copy.deepcopy(n)
  if rev:p['rows'][0][1]=x
  else:p['rows'][1][0]=x+1
 elif t=='impossible':
  n={'rows':[[l,x-1],[x,h]]};p=copy.deepcopy(n);p['rows'][0][1]=x
 elif t=='countries':
  n={'a':[[l,x-1]],'b':[[x,h]],'mode':'both' if rev else 'neither'};p=copy.deepcopy(n)
  if rev:p['a'][0][1]=x
  else:p['b'][0][0]=x+1
 elif t=='clocks':
  # Different starts and excluded hours. Both initially end on x-1; add one hour on b.
  def make(s,e):return dict(start=s,amount=x-1-s-e,period='hour',excluded_hours=e,include_first=False)
  n=dict(a=make(l-1,1),b=make(l,0));p=copy.deepcopy(n);p['b']['excluded_hours']=1
 elif t=='outcomes':
  # Outside the seam two answers tie but a third wins. Remove the third's priority at one tick.
  def row(a,b,v,i):return dict(when=[a,b],answer=v,rank=[i])
  n=dict(order=['later'],rows=[row(l,h,'A',1),row(l,h,'B',1),row(l,x,'C',2),row(x+1,h,'D',2)])
  p=copy.deepcopy(n);p['rows'][2]['when'][1]-=1
 elif t=='power':
  def rec(who,a,b):return dict(actor=who,when=[a,b])
  n=dict(acts=[rec(name,l,h)],grants=[rec(name,l,x),rec(name,x+1,h),rec(name+'!',l,h)])
  p=copy.deepcopy(n);p['grants'][0]['when'][1]-=1
 elif t=='circle':
  d=[0,1];hit=[rev,rev]
  # Starting from constant True gives a unique fixed point after copying or inverting.
  # Remove the forcing at rev only; identity then has two, inversion none.
  n=dict(steps=[dict(yes=[[0,1],[2+k%100000007,2+k%100000007]],no=[],otherwise='copy'),dict(yes=[],no=[],otherwise='invert' if rev else 'copy')]);p=copy.deepcopy(n)
  p['steps'][0]['yes'][0]=[1-rev,1-rev]
 else:
  assert t=='chain'
  # The dormant cycle is not reachable. On one tick change only the intermediate edge.
  n=dict(nodes={name:'unknown','start':name,'sink':'live','loop':'loop'},entries=[dict(to='sink',when=[l,x-1]),dict(to='start',when=[x,x]),dict(to='sink',when=[x+1,h])]);p=copy.deepcopy(n)
  p['nodes'][name]='loop' if rev else 'dead'
 if rev and t in ('bands','impossible','outcomes'):
  for u in (n,p):u['rows'].reverse()
 return d,n,p,[hit]
