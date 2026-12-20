import json,sys

def inspect(kind,n,data):
    if kind=='cycle':
        graph=[[] for _ in range(n)]
        for p,q in data: graph[p].append(q)
        for root in range(n):
            todo=graph[root][:]; reached=set()
            while todo:
                x=todo.pop()
                if x==root: return root
                if x not in reached:
                    reached.add(x); todo.extend(graph[x])
    elif kind=='gap':
        covered=bytearray(n)
        for low,high in data:
            for point in range(low,high): covered[point]=1
        if 0 in covered: return covered.index(0)
    elif kind=='duplicate':
        vals=sorted(data)
        for i in range(1,n):
            if vals[i]==vals[i-1]: return vals[i]
    elif kind in {'blocks','inject'}:
        for b in range(n):
            rows,space=data[b]; free=list(range(space))
            for _ in range(rows):
                if not free: return b
                free.pop()
    else: raise RuntimeError(kind)
    return None
answer={}
for token,kind,n,data in json.load(sys.stdin): answer[token]=inspect(kind,n,data)
json.dump(answer,sys.stdout,sort_keys=True); print()
