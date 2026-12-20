import json,sys

def witness(t,d,a):
    if t=='cycle':
        pred=[set() for _ in range(d)]
        for u,v in a: pred[v].add(u)
        live=set(range(d))
        while live:
            ends={v for v in live if not (pred[v]&live)}
            if not ends:
                seen=set(); v=min(live)
                while v not in seen:
                    seen.add(v); v=min(pred[v]&live)
                return v
            live-=ends
    elif t=='duplicate':
        seen=set()
        for x in a:
            if x in seen: return x
            seen.add(x)
    elif t=='gap':
        end=0
        for l,r in sorted(a):
            if l>end: return end
            end=max(end,r)
        if end<d: return end
    elif t in ('inject','blocks'):
        for j,(need,cap) in enumerate(a):
            if need>cap: return j
    else: raise ValueError(t)
    return None
print(json.dumps({k:witness(t,d,a) for k,t,d,a in json.load(sys.stdin)},sort_keys=True))
