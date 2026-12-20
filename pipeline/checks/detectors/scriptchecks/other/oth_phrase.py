import regex as re
version='v3-draft-2026-12-18T16:20Z'
pat=re.compile(r'(?<=[ა-ჰ] )(და ([ა-ჰ]{4,32}) ([ა-ჰ]{4,32})) \1(?= [ა-ჰ])')
def matches(t,l):
 if l!="ka":return
 for m in pat.finditer(t):
  if m[2]!=m[3] and t.count(m[1])==2:yield m.span()
if __name__=='__main__':
 for chunk in ['და საერთო წესების','და საჯარო ორგანოების']:
  def hits(x):return len(list(matches('საკითხები '+x+' შესრულება',"ka")))
  a,b,c=chunk.split();assert hits(chunk+' '+chunk)==1
  for x in [chunk,chunk+', '+chunk,chunk+'\n'+chunk,chunk+' '+b+' '+c,chunk+' '+chunk+'ა',chunk+' '+chunk+' '+chunk,chunk+' ან '+chunk,'და '+b+' და '+b]:assert hits(x)==0
 print('2 plants, 16 controls')
 exec(open('scanprefix.py').read());exec(next(x for x in open('wide.py') if x.startswith('exclude=')))
 for p in sorted(json.load(open('units.json'))):
  if p.split('/')[-1][:2]!='ge':continue
  acts={a for a,title,l,path,k in c.sql(f"select act_id,title,language,corpus_path,level from '{p}/acts.parquet' join '{p}/levels.parquet' using(act_id)").fetchall() if title and l=='ka' and k in levels and not out(f'{a} {title} {path}') and not exclude.search(f'{a} {title} {path}')}
  c.execute('create or replace temp table ok as select unnest(?) act_id',[list(acts)])
  for a,i,t in c.execute(f"select act_id,prov_id,text from '{p}/provisions.parquet' semi join ok using(act_id) where length(text) between 8 and 12000").fetchall():
   if not i or out(i) or out(t) or exclude.search(i+' '+t) or t in seen:continue
   seen.add(t)
   for span in matches(t,"ka"):hits.append([p,a,i,span])
 print(len(seen),len(hits),hits[:2]);json.dump(dict(version=version,n=len(seen),hits=hits,plants=2,controls=16),open('kaoffline.json','w'))
