"""Held graph snapshot: no body words exported. Reference coupling, not semantic width."""
import json,duckdb,re,collections
c=duckdb.connect(config={'threads':1,'memory_limit':'750MB'})
keys={'pt':'codigos/codigo-civil','es':'estatal/constitucion/1978/BOE-A-1978-31229','ie':'bunreacht','ke':'as-made/2010/constitution-of-kenya','in':'constitution','za':'constitution/constitution','jp':'constitution/1946','br':'constituicao','gr':'constitution','mt':'constitution'}
result=[]
for cc,act in keys.items():
 p=f'../../index/{cc}/'
 rows=c.execute(f"select prov_id,path,text from '{p}provisions.parquet' where act_id=? order by seq",[act]).fetchall(); ids={v:i for i,(v,*_) in enumerate(rows)}
 edges=c.execute(f"select src_prov_id,target_prov_id from '{p}citations.parquet' where starts_with(src_prov_id,?) and target_prov_id is not null",[act+'#']).fetchall(); edges=[[ids[u],ids[v]] for u,v in edges if u in ids and v in ids]
 nums=[[int(x) for x in re.findall(r'(?<!\d)\d{1,6}(?!\d)',t or '')] for _,_,t in rows]; nums=[x for a in nums for x in a]
 a={'cc':cc,'act':act,'rows':len(rows),'ids':len(ids),'chars':sum(len(t or '') for _,_,t in rows),'edges':edges,'depth':max([len(path or []) for _,path,_ in rows]+[0]),'numbers':nums}
 # Conservative structural proxy only: stack of ancestor provisions each with explicit exception cue
 rx={'pt':r'\b(salvo|exceto|excepto|a menos que|com exceção|com excepção)\b','es':r'\b(salvo|excepto|a menos que)\b'}.get(cc,r'\b(except|unless|provided that|save where|other than)\b' if cc in ['ie','ke','in','za','mt'] else None)
 if rx:
  cue={tuple(path) for _,path,t in rows if path and re.search(rx,t or '',re.I)}
  a.update(cue_rows=len(cue),exception_stack=max([sum(tuple(path[:j+1]) in cue for j in range(len(path))) for _,path,_ in rows if path]+[0]))
 print(cc,len(rows),len(edges),len(nums),a.get('exception_stack'));result.append(a)
json.dump(result,open('sizes.json','w'))
