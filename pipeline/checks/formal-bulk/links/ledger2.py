"""Partition V3 imported graph facts. This is a read-only analytics query on detect output, not a new runner."""
from pathlib import Path
from collections import Counter as C,defaultdict
import hashlib,gzip,json,sys,os,time
base=Path('../broad/results');frame=Path('../plans');h=Path('part2');h.mkdir(exist_ok=True)
sha=lambda x:hashlib.sha256(x).hexdigest()
code=sha(Path(__file__).read_bytes());version='f7c412d75b1cc1ce741efd8775a6'
keys={tuple(x[2:]):i for i,x in enumerate(json.load(open('keys.json')),1)}
order='live marker origin_other origin_marker intra external_target unresolved_local conflict origin_same origin_rest'.split()
def cls(u,a,val,dead):
 if val is None:return 'conflict'
 r,w,same,remote=val
 if w and w!=u and r in ('self','resolved'):
  if a:return 'marker' if w in dead else 'live'
  return 'origin_marker' if w in dead else 'origin_other'
 if not a:return 'origin_same' if w==u else 'origin_rest'
 return 'intra' if w==u else 'external_target' if remote else 'unresolved_local' if same else 'other'
order.insert(7,'other');rank={v:j for j,v in enumerate(order)}
def check():
 while os.getloadavg()[0]>=87.5:time.sleep(10)
def test():
 d={2};g=('self',1,True,None);f=('resolved',2,False,None)
 assert [cls(u,a,v,d) for u,a,v in [(2,0,g),(1,0,g),(1,1,g),(2,1,g),(1,1,f),(1,0,f),(1,0,None),(1,1,('not_found_in_act',0,True,None))]]==['origin_other','origin_same','intra','live','marker','origin_marker','conflict','unresolved_local']
def tally(x,d,p,B,H,panel):
 f=d['formal']['facts'];e=d['formal']['abstain'];assert d['version']==version and all(d[t]==x[t] for t in ('part','cc','unit','sig','batch','levels'))
 n=f.get('provision',0);T=C(units=1,provisions=n,units_no_index=int(not d['citation']),without_index=n if not d['citation'] else 0,imports=f.get('import',0),exact=f.get('link',0),spans=f.get('unique_span',0),additional=e.get('span_conflict',0),duplicates=e.get('duplicate',0),positive=f.get('indexed_prov',0),scored=f.get('live_edge',0),initial_rows=e.get('initial',0));assert T['imports']==T['exact']+T['duplicates'] and T['spans']+T['additional']==T['exact']
 groups=defaultdict(C);dead=set();meta=[None];span={};exact=0;sel={};stamp=p.stat();hh=hashlib.sha256();want=bool(T['exact'])
 if want:
  with gzip.open(p) as g:
   for line in g:
    hh.update(line)
    if line[36:42] in (b' "SCC"',b' "NEXT'):continue
    if line[36:39]==b'"C"':
     fp,_,u,a,b,r,w,same,rem,gr=json.loads(line);assert b>a>=0 and 0<u<len(meta) and 0<=w<len(meta);exact+=1
     k=(u,a,b);val=(r,w,same,bool(rem));span[k]=None if k in span else val
     if u in sel:sel[u][1].append([a,b,r,w==u,bool(w),same,bool(rem)])
    else:
     fp,_,l,act,i,seq,path,u,z,F=json.loads(line);assert u==len(meta);meta.append(l);groups[l]['indexed_frame']+=1
     if (tag:=(x["batch"],x["part"],x["unit"],fp)) in keys:sel[u]=[keys[tag],[]]
     if z:dead.add(u)
  assert p.stat().st_mtime_ns==stamp.st_mtime_ns and len(meta)==n+1
  H.update(hh.digest())
 assert exact==T['exact'] and len(span)==T['spans']
 best={};positive=set();use=defaultdict(set)
 for (u,a,b),v in span.items():
  k=cls(u,a,v,dead);l=meta[u];o='pos' if a else 'zero';r=v[0] if v else 'mixed';B[k+'|'+o+'|'+str(r)]+=1
  groups[l]['span_'+k]+=1;T['span_'+k]+=1
  if a:positive.add(u)
  if u not in best or rank[k]<rank[best[u]]:best[u]=k
  if u in sel:use[u].add(k)
 for u,k in best.items():groups[meta[u]]['prov_'+k]+=1;T['prov_'+k]+=1
 T['indexed_any']=len(best);assert len(positive)==T['positive'] and T['span_live']==T['scored']
 for u,(i,z) in sel.items():panel.setdefault(i,[]).append([best.get(u,'none'),sorted(use[u]),z])
 return T,groups
def plan(b):
 path=h/(b+'.json.gz');src=(frame/(b+'.json')).read_bytes();pin=sha(src+Path('keys.json').read_bytes());check();start=time.process_time()
 if path.exists():
  old=json.load(gzip.open(path));assert old['pin']==pin and old['code']==code and old['b']==b;return
 panel={};A=defaultdict(C);B=C();L=defaultdict(C);H=hashlib.sha256();U=[]
 for x in json.loads(src):
  check();folder=base/b/x['part']/x['unit'];w=(folder/'done.json').read_bytes();d=json.loads(w);H.update(w)
  t,g=tally(x,d,folder/'facts.gz',B,H,panel);A[x['cc']].update(t);U.append([x['cc'],x['part'],x['unit'],t])
  for l,v in g.items():L[l].update(v)
 sec=round(time.process_time()-start,4);data=dict(b=b,pin=pin,version=version,code=code,seal=H.hexdigest(),cpu=sec,cc=A,status=B,lang=L,dev=panel,unit=U)
 tmp=path.with_suffix('.tmp');tmp.write_bytes(gzip.compress(json.dumps(data,sort_keys=True).encode(),compresslevel=1,mtime=0));tmp.replace(path);print(b,len(U),sec,flush=True)
if __name__=='__main__':
 test()
 for b in sys.argv[1:]:plan(b)
