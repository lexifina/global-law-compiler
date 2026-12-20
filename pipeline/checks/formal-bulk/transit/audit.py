from raw import *
import inspectq,votes,time,traceback
qa=Path('qa');qa.mkdir(exist_ok=True)
version=hashlib.sha256(b''.join(Path(z).read_bytes() for z in ['inspectq.py','route7.py','graph.py','kit/engine.py','raw.py','table.py','votes.py','Replay.lean','../../formal/literal.py','../../formal/Juris.lean'])).hexdigest()[:16]

def save(p,x):
 temp=p.with_suffix(p.suffix+'.new');temp.write_text(json.dumps(x,ensure_ascii=False)+'\n');temp.replace(p)

def process(b,need):
 dest=qa/(b+'.json');start=time.process_time();idx=index(b);data={};rt=json.load(open('index/'+b+'.json'))['status'][0]
 if dest.exists():
  prev=json.load(dest.open());
  if prev['release']==version and prev['rt']==rt:data=prev['checks']
 todo=defaultdict(list);c=Counter();ds={(x['part'],x['unit']):x for x in rows(b)}
 for h in need:
  if key(h) not in data:todo[h['part'],h['unit']].append(h)
 for (p,u),hs in todo.items():
  want={f for h in hs for f in [h['fp'],*more_fps(h)]};rs={r[0]:r for r in facts(b,p,u,want,idx)};out,counts=rows_for(ds[p,u],rs);c+=counts
  for h in hs:
   fp=h['fp'];r=rs[fp];sources={j:list(out[j][2:]) if j in out else ['unmatched',None] for j in [fp,*more_fps(h)]};ok=all(s in MATCH for s,_ in sources.values());trace=two=None;err=None
   if all(j in out for j in sources):
    try:trace,two=inspectq.check(h,rs,out)
    except Exception as e:err=type(e).__name__+':'+str(traceback.extract_tb(e.__traceback__)[-1].lineno)
   else:err='missing'
   data[key(h)]=dict(g=h['g'],hit=h['hit'],sources=sources,file_ok=ok,err=err,trace=trace,cross=two,act_hash=inspectq.tag(r[3]),cc=ds[p,u]['cc'])
 if todo:
  cpu=round(time.process_time()-start,4);print(b,'updated',len(todo),len(data),cpu,dict(c),flush=True)
  save(dest,dict(release=version,rt=rt,checks=data))
  with (qa/'audit.log').open('a') as f:f.write(json.dumps([b,version,cpu,c])+'\n')
 return [data[key(h)] for h in need]

def main():
 bs=parts();ps=passes(bs);checks=[];need=[]
 for b in bs:
  batch=list(hitrows(b))+[x for x in ps if x['b']==b];need+=batch
  if batch:checks+=process(b,batch)
 ops=[votes.packet(h['op'],h['extra']) for h in need];v,stats=votes.vote(ops);assert len(need)==len(checks)==len(v)
 summary=Counter();errs=Counter();two=Counter();seen=set()
 with gzip.open(qa/'current.gz.new','wt',compresslevel=3) as f:
  for h,row,flag in zip(need,checks,v):
   code=key(h);rec=dict(**h,**{k:y for k,y in row.items() if k not in ('hit','g')},lean_ok=flag==h['hit'],id=code)
   summary['flags' if h['hit'] else 'passes']+=1
   summary['lean_agree']+=rec['lean_ok'];summary['raw_ok']+=not row['err'];summary['file_ok']+=row['file_ok'];summary['ok']+=rec['lean_ok'] and not row['err'] and row['file_ok'] and row['cross']!='conflict';two[str(row['cross'])]+=1
   if row['err']:errs[h['g']+' '+row['err']]+=1
   f.write(json.dumps(rec,ensure_ascii=False,separators=(',',':'))+'\n');seen.add(code)
 summary['distinct']=len(seen);(qa/'current.gz.new').replace(qa/'current.gz');stats.update(batches=bs,release=version,summary=summary,errors=errs,cross=two);save(qa/'current.json',stats);print(stats['cpu'],len(bs),summary,errs.most_common(12),two)
if __name__=='__main__':main()
