from collections import defaultdict
import json
stats=defaultdict(lambda:[0]*5)
for i,(k,a,b) in enumerate(zip(open('key'),open('A.calls'),open('B.calls'),strict=True)):
    n,part,tag,target,ref=json.loads(k);assert n==i
    for method,row in [('A',a),('B',b)]:
        index,call=row.split();assert int(index)==n and call in ('-','S','B','BS','?')
        for cat in [tag,'TOTAL']:
            t=stats[part,cat,method];t[0]+=1
            t[1]+=target!='-' and call=='-'; t[2]+=target=='-' and call not in ('-','?')
            t[3]+=call=='?';t[4]+=call==target
assert i==545
print('split class method n missed spurious abstained exact')
strong=True
for (p,c,m),v in sorted(stats.items()):
    print(p,c,m,*v)
    if m=='A':
        z=stats[p,c,'B'];strong &= all(x>=y for x,y in zip(v[1:4],z[1:4])) and v[4]<=z[4]
        if c=='TOTAL': strong &= z[1]<v[1] and z[4]>v[4] and z[3]==0
print('paired method confirmed' if strong else 'no selection')
