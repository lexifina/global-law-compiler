import json,sys,collections
truth=json.load(open(sys.argv[1]))
assert len(truth)==340
pairs=collections.defaultdict(list)
for k,(uid,t,h,v,valid) in truth.items(): pairs[uid,t,h,v].append(k)
assert len(pairs)==170 and all(len(p)==2 and sum(bool(truth[k][-1]) for k in p)==1 for p in pairs.values())
print('method group n TP TN missed spurious abstain valid_witness swapped_rejected')
for name,path in zip(('A','B'),sys.argv[2:],strict=True):
    pred=json.load(open(path)); assert pred.keys()<=truth.keys()
    stats=collections.defaultdict(lambda:[0]*8)
    for (uid,t,h,v),tags in pairs.items():
        for tag,other in (tags,tags[::-1]):
            valid=truth[tag][-1]; fault=bool(valid)
            z=pred.get(tag); abstain=tag not in pred or (z is not None and type(z)!=int)
            block=not abstain and z is not None
            passed=block and z in valid
            swapped=not abstain and block!=bool(truth[other][-1])
            for group in (t,'held' if h else 'rest','all'):
                row=stats[group]; row[0]+=1
                j=5 if abstain else (1 if block else 3) if fault else (4 if block else 2)
                row[j]+=1; row[6]+=passed; row[7]+=swapped
    for group in sorted(stats): print(name,group,*stats[group])
