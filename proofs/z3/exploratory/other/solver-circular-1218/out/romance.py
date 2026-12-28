# proof-id: pf-8a1feaa795b4
# not-a-proof: searches six acts for cross-references; no claim about a law
import duckdb as d, re,sys,collections
c=d.connect(config={'threads':1,'memory_limit':'350MB','temp_directory':''});rows=[]
for cc,acts,rx in [('it',['normativa/legge/1992/91','normativa/dpr/1993/572','normativa/decreto-legge/2025/36','normativa/legge/1995/218'],r'in deroga|salvo|eccetto|ai sensi|previst[oaie]|a norma|in conformit[aà]|sentit[oaie]|su proposta|previa|di cui|secondo|in base|indicati|stabilit[oaie]|definit[oaie]|se'),('pt',['legislacao/lei/1981/37','legislacao/decreto-lei/2006/237-a'],r'sem prejuízo|salvo|exceto|nos termos|para efeitos|previst[ao]s?|referid[oa]s?|ouvid[oa]s?|sob proposta|mediante|ao abrigo|de acordo|definid[oa]s?|conforme|se')]:
 g=collections.defaultdict(dict);p={}; counts=collections.Counter();query=' or '.join("starts_with({field},'"+a+"#')" for a in acts)
 for a,t in c.execute(f"select prov_id,text from 'index/{cc}/provisions.parquet' where "+query.format(field='prov_id')).fetchall():p[a]=t
 for f in ['citations','reflinks']:
  for a,b,start,raw in c.execute(f"select src_prov_id,target_prov_id,start,raw from 'index/{cc}/{f}.parquet' where ("+query.format(field='src_prov_id')+") and target_prov_id is not null and resolution in ('self','resolved')").fetchall():
   if a not in p or b not in p or a==b:continue
   t=p[a]; m=re.findall(r'\b(?:'+rx+r')\b',re.split('[.;]',t[max(0,start-85):start])[-1],re.I);g[a][b]=m[-1].lower() if m else g[a].get(b,'');counts[f]+=1
 def walk(path,l):
  for b,m in g.get(path[-1],{}).items():
   ll=l+[m]
   if b==path[0] and any(ll):rows.append((int(all(ll)),len(path),sum(map(bool,ll)),len(set(x.split('#')[0] for x in path)),cc,' -> '.join(path+[b]),' | '.join(x or '-' for x in ll)))
   elif len(path)<4 and b>path[0] and b not in path:walk(path+[b],ll)
 for a in g:walk([a],[])
 print(cc,len(p),counts,sum(map(len,g.values())),sum(bool(m) for v in g.values() for m in v.values()),file=sys.stderr)
print('all_conditional\tnodes\tconditional\tacts\tcc\tcycle\tcues')
for row in sorted(rows,reverse=True):print(*row,sep='\t')
