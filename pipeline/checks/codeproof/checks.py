"""Local hand cases (not laws), plus adapter-vs-study regression. Prints no text."""
from queue_hint import order
from priority import hints
cases=[
 ('dup','the the | below the the cap.',(1,1,1)),
 ('dup','that that | means that that group',(1,0,0)),
 ('dup','the the | the the',(1,0,0)),
 ('dup','and and | list and, and again',(0,0,0)),
 ('dup','□ □ | □ □',(0,0,0)),
 ('par','opening (1, 0) | total (for the year.',(1,0,1)),
 ('par','opening (1, 0) | the amount (for the year…',(1,0,1)),
 ('par','opening (1, 0) | the amount (for the year.',(1,1,1)),
 ('par','closing (0, 1) | 1) section to be read.',(0,0,0)),
 ('par','opening (2, 0) | the amount (for the year.',(0,1,1)),
 ('seq','b | a) red / b) blue / b) cyan / d) green',(1,1,1)),
 ('seq','b | a) red / b) blue / b) cyan / c) green',(1,1,0)),
 ('seq','b | b) blue / →b) green',(1,0,0)),
 ('seq','b | b) red / b) red',(0,0,0)),
 ('seq','b | b) red / c) yellow / b) blue',(1,0,0)),
 ('zzz','the the | below the the cap.',(0,0,0)),
 ('dup','',(0,0,0)),('par','bad | text',(0,0,0))]
for j,(k,text,want) in enumerate(cases):
    assert tuple(vars(hints(k,'en',text)).values())==want,j

def one(i,n):
    k,clip,_=cases[n];return dict(group=str(i),k=k,clip=clip,lang='en',verified=True)
rows=[one(i,m) for i,m in enumerate([1,0,0,1,0,1,0])]
opt=dict(cell=lambda z:int(z['group'])%2,eligible=lambda z:z['group']!='2')
ids=lambda g:''.join(z['group'] for z in g)
assert ids(order(rows,**opt))=='4123650' and ids(rows)=='0123456'
for bad in ([rows[0]]*2,[dict(rows[0],verified=False)],[dict(rows[0],lang=None)]):
    try:order(bad,**opt)
    except ValueError:pass
    else:raise AssertionError
print(len(cases),'hand cases; slots, ties, pin, original, 3 validation errors OK')
from analysis import data,arms,choose
from collections import Counter
from math import ceil
a,T,U=data();q=[{**{k:x[k] for k in ['k','lang','r','group','clip']},'verified':True} for x in a]
cell=lambda x:(x['r'],x['k']);remaining=Counter(map(cell,q))
for arm,want in list(choose(a).items())[1:]:
    result=order(q,cell=cell,arm=arm,eligible=lambda _:True)
    assert list(map(cell,result))==list(map(cell,q))
    assert {x['group'] for x in result}=={x['group'] for x in q}
    seen=Counter(); selected=set()
    for x in result:
        c=cell(x);seen[c]+=1
        if seen[c]<=ceil(remaining[c]/2):selected.add(x['group'])
    assert selected=={x['group'] for x in want}
    print(arm,len(result),'permutation;',len(selected),'front matches study')
