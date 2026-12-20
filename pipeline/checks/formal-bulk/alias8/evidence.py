"""Evidence, not another detector: re-read held source text only for policy-selected pilot packets."""
import json,gzip,hashlib,time,sys,runpy,re
from pathlib import Path
from collections import Counter,defaultdict
D=runpy.run_path('detect');import route8 as R
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def ints(t):return [int(x) for x in re.findall(r'(?<![\w.\-])([1-9][0-9]{0,6})(?!\w|[.\-]\w)',t)]
def check(hits,d):
 if not hits:return []
 p=Path('../data')/d['path'];D['safe'](p);assert D['sig'](p)==d['sig'];act=D['acts'](p,d)
 want=set();src=set();ids_acts=set();scan={};raw=defaultdict(set);count=Counter()
 for y in hits:
  ids_acts.add(y['act']);want.add(y['fp']);src.add(y['fp'])
  if y['k']=='fbhome':want.update(y['witness'][2])
 for ids,aa,t,extra in D['batches'](p,act,d):
  D['ready']()
  if ids_acts.isdisjoint(aa):continue
  for no,(i,a,txt) in enumerate(zip(ids,aa,t.to_pylist())):
   if a not in ids_acts:continue
   k,l,q,url=act[a]
   if q!='ok' or not txt or len(txt)>1500000:continue
   fp=hashlib.blake2b(('\0'.join([d['cc'],k,l,a,i or '',txt])).encode(),digest_size=16).hexdigest()
   path=extra[1][no];label=str(extra[2][no] or '').strip()
   if label and len(label)<60 and len(v:=ints(label))==1:raw[a,l].add(v[0])
   if fp not in want:continue
   count[fp]+=1;scan[fp]=[txt,path,label,a,l,i]
 assert D['sig'](p)==d['sig'] and set(scan)==want
 result=[]
 for y in hits:
  fp=y['fp'];txt,path,label,a,l,i=scan[fp];beg,end=y['a'],y['b'];code,x,*ns=op=y['anchor'];ty,kind,items=y['witness'];inside=y['k']=='fbinside'
  assert (a,l,i)==(y['act'],y['lang'],y['prov']) and code==3 and ns==sorted(set(ns)) and x not in ns and x-1 in ns and x+1 in ns and len(ns)==len(items)
  cue=(R.internal if inside else R.local[l]).fullmatch(txt[beg:end]);flags=[]
  if not cue or R.ordn(cue[2])!=x or txt[beg-1:beg].isalnum() or txt[end:end+1].isalnum():flags.append('citation')
  if count[fp]!=1:flags.append('duplicate_text')
  if inside:
   for (u,v),n in zip(items,ns):
    token=txt[u:v].strip(' \t\u00a0().');assert R.ordn(token)==n and (u==0 or txt[u-1]=='\n')
   # Deliberately broader check for a possible target on a wrapped line or in a different style.
   val=str(x) if kind else chr(96+x)
   if re.search(r'(?im)^\s*\(?'+val+r'[.)\]:\-\s]',txt) or re.search(r'\('+val+r'\)\s+(?!of\b)\S',txt,re.I):flags.append('other_appearance')
  else:
   if x in raw[a,l]:flags.append('other_raw_label')
   for n,h in [(kind,fp),*zip(ns,items)]:
    w,j,lb,b,lang,_=scan[h];assert j==[ty+':'+str(n)] and (b,lang)==(a,l)
    if count[h]!=1:flags.append('duplicate_text')
    # Path/label agreement is weaker than an independent printed target; require bodies too.
    if lb and ints(lb) and n not in ints(lb):flags.append('label_mismatch')
    if not re.match(r'(?i)^\s*(?:(?:art(?:icle|igo|ículo)?|section|regulation|sec)\.?\s*)?'+str(n)+r'(?=[.)º°:\s\-]|$)',w):flags.append('no_printed_head')
  result.append([y['k']+'|'+l,fp,beg,end,op,sorted(set(flags))])
 return result
def cross(folder,d):
 where=Path('../broad/results')/d['batch']/d['part']/d['unit'];v=json.load(open(where/'done.json'))
 assert v['version']=='f7c412d75b1cc1ce741efd8775a6' and v['sig']==d['sig'] and v['formal']['facts']['provision']==d['formal']['facts']['provision']
 q=defaultdict(list);seen=set();groups=defaultdict(Counter)
 with gzip.open(folder/'facts.gz') as f:
  for row in map(json.loads,f):
   if row[1]=='Q':
    fp,_,k,l,a,b,x,bad,ptr=row;q[fp].append((k,l,a,b,bad,ptr))
 assert sum(map(len,q.values()))==sum(d['formal']['questions'].values())
 links=defaultdict(dict);wanted={fp.encode() for fp in q};dead=set();idx={};live=set()
 if wanted and v['formal']['facts'].get('link'):
  p=where/'facts.gz';stamp=p.stat()
  with gzip.open(p) as f:
   for i,line in enumerate(f):
    if i%50000==0:D['ready']()
    if line[36:42] in (b' "SCC"',b' "NEXT'):continue
    if line[36:39]==b'"C"':
     if line[2:34] not in wanted:continue
     fp,_,u,a,b,r,w,*_=json.loads(line);pair=(a,b);z=links[fp];z[pair]=None if pair in z else (u,r,w)
    else:
     fp,_,l,act,pid,seq,path,u,z,F=json.loads(line);idx[u]=fp
     if z:dead.add(u)
  assert p.stat().st_mtime_ns==stamp.st_mtime_ns and len(idx)==v['formal']['facts']['provision']
 for fp,qs in q.items():
  z=links[fp];ok={(a,b):idx[val[2]] for (a,b),val in z.items() if val and a and val[1] in ('self','resolved') and val[2] and val[0]!=val[2] and val[2] not in dead}
  for k,l,a,b,bad,ptr in qs:
   key=k+'|'+l;g=groups[key];g['questions']+=1;g['flags']+=bad
   if (fp,key) not in seen:
    seen.add((fp,key));g['fps']+=1;g['fps_no_live']+=not ok;g['fps_no_import']+=not z
   target={w for (i,j),w in ok.items() if i<b and j>a}
   cat=('live_overlap' if target else 'other_overlap' if any(i<b and j>a for i,j in z) else 'no_overlap')
   g[cat]+=1
   if target and not bad and k=='home':g['same_fp' if ptr in target else 'different_fp']+=1
   if bad:g['flag_'+cat]+=1
 return groups
for arg in sys.argv[1:]:
 s=time.process_time();D['ready']();x,=json.load(open('p'+arg+'.json'));folder=Path('results')/x['part']/x['unit'];d=json.load(open(folder/'done.json'))
 assert d['version']=='8c234fc99ce73ba84780b92454aa' and all(d[k]==x[k] for k in ('cc','unit','sig','batch','part'))
 hits=list(map(json.loads,gzip.open(folder/'hits.gz')));assert Counter(y['k'] for y in hits)==d['hits']
 rows=check(hits,d);groups=cross(folder,d)
 D['put'](Path('evidence')/(arg+'.json'),dict(code=sha(Path(__file__)),done=sha(folder/'done.json'),facts=sha(folder/'facts.gz'),sample=sha(folder/'sample.gz'),groups=groups,rows=rows,cpu=round(time.process_time()-s,4)))
 print(arg,len(rows),len(groups),flush=True)
