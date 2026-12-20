import json,networkx as nx,collections
from networkx.algorithms.approximation import treewidth_min_fill_in,treewidth_min_degree
out=[]
for r in json.load(open('sizes.json')):
 g=nx.DiGraph();g.add_nodes_from(range(r['rows']));g.add_edges_from(r.pop('edges'));g.remove_edges_from(list(nx.selfloop_edges(g))); h=g.to_undirected(); deg=collections.Counter(dict(g.in_degree).values()); components=[h.subgraph(s).copy() for s in nx.connected_components(h) if len(s)>1]; n=r.pop('numbers'); # exact lower bound degeneracy, upper via elimination
 r.update(numeric_tokens=len(n),distinct_numbers=len(set(n)),arcs=g.size(),shared_targets=sum(v for k,v in deg.items() if k>=2),max_users=max(deg,default=0),largest_scc=max(map(len,nx.strongly_connected_components(g)),default=0),largest_component=max(map(len,components),default=int(len(g)>0)),width_lo=max(nx.core_number(h).values(),default=0),width_hi=max([treewidth_min_degree(b)[0] for b in components]+[0]));out.append(r)
json.dump(out,open('shape.json','w'),indent=2);print(out[0])
