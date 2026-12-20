"""verify each queue ID, not just aggregate counts."""
from shared import *
from collections import Counter
assert __debug__
G=data('../group.json');ids=G['ids'];S=data('../sources.json')['rows'];M=lines('../manifest.jsonl');A=lines('../plain.jsonl')
plan=data('../plan.json');O=data('../observations.json');R=data('../ring.json')['rows'];L=data('../scope.json')['rows'];B=data('scored.json')['cases'];basis=data('basis.json')
assert len(ids)==len(set(ids))==G['items']==138 and G['cc']=='gb' and G['family']=='kit:circle'
assert H(enc({k:v for k,v in G.items() if k not in ('files','ids')}).encode())=='e02bcc4866adad6ffbaae12bb47a22df780ed978f1b52dc5d7a8c91b6c61e1c1'
assert G['group']=='z3-kit-circle-gb-'+H(('\n'.join(ids)+'\n').encode())[:12]
assert set(ids)==set(R)==set(L)==set(B)
assert basis['induction']['checks']==2048
assert set(plan)==set(O)=={v for m in M for v in m['variants'].values()}
by={m['original_id']:m for m in M};d=Counter(m['check_id'] for m in M)
assert len(d)==4
print('ordinal\toriginal_id\tstatus\tcc\tfamily\tcategory\trole\tdecision\tbefore\tafter\tdefects_checked\tvariant_refs\tfree_slots\tpaired_frees\tminimal_cores\tblind_cards\tcheck_id\tpeer_id\tpeer_relation\tobserved')
for j,(i,s,m,a) in enumerate(zip(ids,S,M,A,strict=True),1):
 q=s['quality'];r=m['global_results'];v=m['variants'];k=v['original'];z=O[k];p=m['fixed_points'];steps=plan[k]['steps'];l=L[i];li=l['review']
 assert i==s['id']==q['id']==m['original_id']==a['original_id'] and m['country']==s['cc']==a['country']=='gb'
 assert a['status']=='complete' and m['action']==a['disposition']=='retire' and m['new_id'] is None
 assert m['why'] and m['change'] and m['explanation'] and m['review']=='REVIEW.md'
 assert q['kind']=='z3' and q['family']=='kit:circle' and q['version']=='v3' and q['remaining']==['L014']
 assert m['before']==m['after']=={x:q[x] for x in ['version','q','excellent','points','verified','failed','remaining','evidence']}
 assert q['q']==0 and not q['excellent'] and q['failed'] and all(n in (None,0) for n in q['points'].values())
 assert set(li)=={f'L{n:03d}' for n in range(1,20)} and all(li.values()) and li['L018']==s['provenance']
 assert m['check_id']==a['check_id']=='plain:bool2:'+k and d[m['check_id']]==m['same_formula_count']
 assert m['same_formula_group_sample'] in by and by[m['same_formula_group_sample']]['check_id']==m['check_id']
 peer=li['L009']['other_table_peer'];assert peer!=i and by[peer]['fixed_points']==p
 assert program['run'](s)==a and a['fixed_points']==p==plan[k]['expected_fixed_points']
 assert s['statement']==[[0,1],{'steps':steps}] and s['worked']==[[x,len(p[x])!=1] for x in range(2)]
 assert R[i]['keys']==[k,v['suppliedTwin']] and l['rule']==k and set(B[i])=={'clean','neutral','wrong_alarm','wrong_set0','wrong_set1','swap'}
 assert z['background']=='sat' and all(z[f'erase:{axis}:{goal}']=='sat' for axis in ('True','False') for goal in ('hit','unique'))
 assert set(v)==set(r) and all(O[h]['hit']==r[tag] for tag,h in v.items())
 assert r['original']==z['hit']==r['identity'] and r['suppliedTwin']==r['forceOpposite']!=r['original']
 assert r['clean']=='unsat' and r['plant']=='sat'
 assert {f'flip{n}' for n in range(len(steps))}<=v.keys() and {f'omitStep{n}' for n in range(len(steps))}<=v.keys()
 guards=[(n,side,t) for n,st in enumerate(steps) for side in ('yes','no') for t in range(len(st[side]))]
 assert {f'remove{n}{side}{t}' for n,side,t in guards}<=v.keys()
 assert m['free']=={name[5:]:val for name,val in z.items() if name.startswith('drop:')}
 assert m['paired']=={name:val for name,val in z.items() if name.startswith('free-pair:')}
 assert len(m['paired'])==len(guards) and len(m['free'])==2+len(steps)+2*len(guards)
 cores=basis['cores'].get(k,[]);assert len(cores)==(4 if z['hit']=='unsat' else 0)
 print(j,i,'complete','gb','kit:circle',l['scope']['category'],l['scope']['role'],'retire',0,0,19,len(v),len(m['free'])-2,len(m['paired']),len(cores),len(B[i]),a['check_id'],peer,'identical program' if m['check_id']==by[peer]['check_id'] else 'same table only',z['hit'],sep='\t')
