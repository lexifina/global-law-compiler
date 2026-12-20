"""Check the scope and exceptions against the independent name lists."""
from pathlib import Path as P
from collections import Counter
import re
S=P('stage')
def read(f):return (S/f).read_text()
def tab(f):return [t.split('\t') for t in read(f).splitlines()]
def need(ok,why):
 if not ok:raise ValueError(why)
roots=tab('names.tsv');old={r[0] for r in roots if r[1]=='theorem'}
review=read('new/MigrationReview.lean');live=re.findall(r'(?m)^#assert_live (\S+) via Hit\.(\S+)$',review)
covered={t for t,w in live if w==t.replace('.','_')}
need(len(covered)==len(live)==124 and old-covered=={'Juris.replay_spec'},'live inventory')
need(review.count('#assert_statement ')==117 and review.count('#assert_dispatch ')==review.count('#assert_implementation ')==4,'review')
headers=tab('claims.tsv')
names={}
for m,n,i,j in headers:
 prefix={'General':'Juris.','Bridge':'Bridge.','Path':'Extra.','Extra':'Extra.','All':'Contract.'}.get(m.removesuffix('Theorems'),'')
 names[prefix+n]=m
need(len(names)==125 and set(names)==covered|old,'headers')
rows=tab('matched.tsv');need(rows.pop()==['checked','255','kit','161'],'summary')
D={r[0]:r for r in rows}
need(len(D)==len(rows)==255 and [r[:3] for r in rows if r[1]!='dependency']==roots,'roots')
need(all(D[n][3]==names[n] for n in old),'modules')
need(Counter(k for _,k,u in roots)==dict(theorem=88,abbrev=11,instance=1,inductive=3,structure=3,**{'def':68}),'prior')
extra=Counter(r[4] for r in rows if r[1]=='dependency')
need(extra==dict(constructor=11,recursor=1,definition=60,statement=9),'dependencies')
shared='Juris.enumerate.match_1'
need({r[0] for r in rows if r[5]==shared}=={shared,'Juris.rup.match_6'} and len({r[5] for r in rows})==254,'matcher')
changes=tab('normalized.tsv'); types={n for n,r,k in changes if n in old}
need(len(types)==8 and len(changes)==132 and [c for c in changes if c[2]!='binder-labels']==[['Juris.rup._f','body','shared-matcher']],'normalization')
need(all(r=='type' and k=='binder-labels' for n,r,k in changes if n in old),'prior statements')
ex=read('new/WitnessTheorems.lean').split('-- Unordered')[0]
posneg=re.findall(r'(?m)^example : vote \[(\d+),([^\]]*)\] = some (true|false) := by decide$',ex)
need(len(posneg)==32 and {(t,rest[0] if t=='12' else '-',b) for t,rest,b in posneg}=={(str(i),m,b) for i in range(1,16) for m in ('01' if i==12 else '-') for b in ('true','false')},'polarity')
need(ex.count(' = none := by decide')==14 and read('new/WitnessTheorems.lean').count('example :')==48,'examples')
print('prior claims 88; raw identical 80; binder labels only 8:',','.join(sorted(types)))
print('roots 174 + dependencies 81; matched 255 -> 254 (two old matchers, one new); kit names 161')
print('normalizations: 131 binder labels, 1 shared matcher (body); unresolved 0')
print('review: 14 modules; 117 statements + 4 implementations + 4 dispatches')
print('live: prior 87/88; application 8/8; extension 29/29. Refutation only: Juris.replay_spec')
print('packet examples: 32 polarity checks, 14 none, 2 limits')
