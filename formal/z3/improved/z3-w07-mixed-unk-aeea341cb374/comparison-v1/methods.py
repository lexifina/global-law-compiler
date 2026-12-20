"""Two label-blind automated reviewers.
Inputs are anonymous black box results only: no case ID, fault kind, class or oracle from challenge builder.
Each returns all cases with an actual mismatch, with a concrete replay of the first one.
"""

def original(f,cases):
    report={}
    for key,observations in cases.items():
        for x,s,b in observations:
            want=(x==tuple(range(s,s+len(x)))) if f=='next' else (len(set(x))==len(x))
            if b!=want:
                report[key]=[x,s,b,want];break
    return report

def extended(f,cases):
    report={}
    for key,observations in cases.items():
        for x,s,b in observations:
            if f=='next':
                want=not any(z-j-s for j,z in enumerate(x))
            else:
                v=sorted(x);want=all(a<b for a,b in zip(v,v[1:]))
            if b!=want:
                report[key]=[x,s,b,want];break
    return report
