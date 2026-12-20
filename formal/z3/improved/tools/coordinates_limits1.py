"""Redaction stress for supplied singleton pairs.
Input to shortcut: unit, closed box and unlabeled test coordinates only. No claims
about production, independence, sampling probabilities or unseen questions.
"""
import json,gzip,sys,collections,itertools
from pathlib import Path as P
assert __debug__ and sys.argv[1:] in (['stage'],['check'])
rows=json.load(gzip.open('sources.json.gz'))['rows']
def features(r):
 return (r['unit'],*r['domain'],*(x for x,label in r['worked']),r['twin']['x'])
def shortcut(view):
 unit,l,h,w1,w2,x=view
 if unit=='printed integer':return x==w1
 if unit=='day':return x!=w1
 assert unit=='day of month';return None
# Strip marks, outcomes, twin rules, receipt, document/edition and provenance fields.
views=[features(r) for r in rows];guesses=list(map(shortcut,views))
# Recompute truth by scanning every tick of the box, without the interval program.
def table(l,h,z):
 assert all(l<=v<=h for v in z)
 return {i for i in range(l,h+1) if z.count(i)==1}
def marks(rules):
 a,b=[rules[k][0][0] for k in 'ab'];assert rules==dict(a=[[a,a]],b=[[b,b]],mode='either');return [a,b]
def observe(unit,l,h,w1,w2,x,z,t):
 assert l<=x<=h and l<=w1<=h and l<=w2<=h and w1!=w2
 D=table(l,h,z);E=table(l,h,t);assert bool(D)!=bool(E) and x in D^E
 return dict(unit=unit,domain=[l,h],worked=[[w,w in D] for w in [w1,w2]],twin={'x':x},original=z,other=t,
             xor=sorted(D),other_xor=sorted(E),answer=bool(D))
notes=[];cnt=collections.Counter();cuts={'domain':[0,1,2],'worked':[0,1,2,3,4],'x':[0,1,2,5],'combined':range(6)}
for r,v,g,p in zip(rows,views,guesses,map(json.loads,open('plain.jsonl')),strict=True):
 i=r['id'];a=marks(r['rules']);b=marks(r['twin']['rules']);u,l,h,w1,w2,x=v
 j,=[k for k in (0,1) if a[k]!=b[k]];k=1-j
 assert abs(a[j]-b[j])==1 and x in (a[j],b[j]);seen=observe(*v,a,b)
 assert seen['worked']==r['worked'] and p['id']==i and p['hit']==seen['answer']
 # Replace the unchanged coordinate on BOTH sides of the twin test. Check every possible
 # value at that coordinate. Exactly two assignments, with opposite original answers.
 eligible={s for s in range(l,h+1) if (a[j]==s)!=(b[j]==s)}
 assert eligible=={a[j],b[j]} and a[k]==b[k] in eligible
 y,=eligible-{a[k]};c=a[:];d=b[:];c[k]=d[k]=y;alt=observe(*v,c,d)
 assert features(seen)==features(alt)==v and seen['answer']!=alt['answer'] and shortcut(features(alt))==g
 assert seen['xor']==alt['other_xor'] and seen['other_xor']==alt['xor']
 if g is None:cnt['abstain']+=1
 else:
  assert g==seen['answer'] and g!=alt['answer'];cnt['shortcut_correct']+=1;cnt['shortcut_wrong_control']+=1
 cnt['opposite_controls']+=1;cnt['changed_worked_labels']+=sum(x!=y for x,y in zip(seen['worked'],alt['worked']))
 notes.append(dict(id=i,view=v,prediction=g,given=seen,alternative=alt,
    replay=f"Keep both test locations {w1}, {w2} and the flip location {x}. Keep {'AB'[j]} moving from {a[j]} to {b[j]}. Change the common {'AB'[k]} from {a[k]} to {y}. The original difference goes from {seen['xor']} to {alt['xor']}; the twin reverses too. Labels are recomputed, not preserved."))
# Optimal in-sample deterministic classification by exact redacted view. A disjoint
# matching of opposite signs lower-bounds errors; per-cell mode attains that bound.
certs=[];totals={}
for unit in sorted({v[0] for v in views}):
 for mode,indices in cuts.items():
  groups=collections.defaultdict(lambda:[[],[]]);truth={}
  for row in notes:
   if row['view'][0]!=unit:continue
   sign=row['given']['answer'];key=tuple(row['view'][j] for j in indices)
   groups[key][sign].append(row['id']);truth[row['id']]=sign
  bad=set();paired=set();errors=conflicts=0
  for key,(neg,pos) in sorted(groups.items()):
   pred=len(pos)>len(neg);pairs=list(zip(neg,pos));errors+=len(pairs);conflicts+=bool(pairs)
   bad.update(id for id in neg+pos if truth[id]!=pred)
   for i,j in pairs:
    assert i not in paired and j not in paired and truth[i]!=truth[j];paired.update((i,j))
   certs.append(dict(mode=mode,key=key,negative=neg,positive=pos,decision=pred,disjoint_conflicts=pairs))
  assert len(paired)==2*errors==2*len(bad)
  totals[unit+'/'+mode]=dict(cells=len(groups),mixed=conflicts,minimum_errors=errors,size=len(truth))
raw=(json.dumps(dict(stats=cnt,minima=totals,cells=certs,items=notes),separators=(',',':'),sort_keys=True)+'\n').encode()
data=gzip.compress(raw,mtime=0);file=P('coordinates.json.gz')
if sys.argv[1]=='stage':
 with file.open('xb') as f:f.write(data)
else:assert file.read_bytes()==data
print('Unlabelled coordinate test',dict(cnt),{k:v['minimum_errors'] for k,v in totals.items()})
