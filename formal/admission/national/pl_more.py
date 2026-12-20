"""Adjacent context for PL-input. Strict subset only, never relax screening."""
from retake import *

def selected(ids):
 x,p,data=dataset('pl');a='ustawa/1938/481';assert H(a)==next(i['act']for i in data['rows'] if i['ordinal']==74567)
 c,d,sel,p=prep(x);assert a in z.allowed(p,{a});key=lambda i:a+'#art:'+str(i)
 assert host(d[a])=='eli.gov.pl' and not bar.search(d[a]['title']);rows={}
 for act,rr in r.acts(x,{a:d[a]},sel,p,c):
  assert act==a and not any(bar.search(t+' '+str(l))for k,l,t in rr)
  for k,l,t in rr:
   if k not in {key(i)for i in ids}:continue
   assert k not in rows and not re.search('(?i)podpis|karabin|podatek|podatk|sygnatura|: [A-Z]\\.|minister|Prezydent|^[A-Z][a-z]+ [A-Z][a-z]+[.,]|ur[.]|adres',t)
   rows[k]=t
 assert set(rows)=={key(i)for i in ids}
 out={};n=0
 for b in pq.ParquetFile(p/'provisions.parquet').iter_batches(columns=['act_id','prov_id','text'],use_threads=False):
  r.ready()
  for i,(aa,k) in enumerate(zip(b.column(0).to_pylist(),b.column(1).to_pylist())):
   if aa!=a or k not in rows:continue
   t=rows[k];assert t==b.column(2)[i].as_py() and k not in out
   u=strong.rule(t,**d[a],origin='index',provision=k,commit=x['commit']);assert strong.validate(u)
   out[k]=dict(packet=u,ordinal=n+i,digest=H(r.dump(u)))
  n+=len(b)
 assert set(rows)==set(out) and x['sig']==r.sig(p);return out
if __name__=='__main__':
 ids=list(map(int,sys.argv[1:]));assert len(ids)<=20;more=selected(ids)
 for k,v in more.items(): print(k.split(':')[-1],v['packet']['text'])
