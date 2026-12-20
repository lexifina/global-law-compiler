"""LU via IT (adapted via DE; earlier via TR, SK and ES from FR 9625d6bfcefd) kit:impossible acceptance supplement.
Plain review algorithms see only an unlabelled pair of boxes and probe coordinates.
A compares existence plus worked probes. B looks at membership transition cells.
An independent shorter-interval finite-set judge grades only after both predictions freeze.
No semantic verdict from agreement. Neither reviewer is a second reader of law.
"""
from pathlib import Path as P
import json,gzip,hashlib,collections as C,sys,itertools as I
assert __debug__
H=lambda x:hashlib.sha256(x).hexdigest()
assert len(sys.argv)==2 and sys.argv[1] in ['stage','check']
path=P('manifest.stage' if sys.argv[1]=='stage' else 'manifest.jsonl')
assert H(path.read_bytes())=='63dd1b22a42801b48ff03c456558868a162c7aef6729760fe960251c204f231f'
assert sorted(json.load(open('codes.json')))==[f'L{i:03d}' for i in range(1,20)]
load=lambda f:list(map(json.loads,open(f+'.jsonl')))
def index(rows,k='id'):
 out={r[k]:r for r in rows}; assert len(out)==len(rows);return out
src=index(json.load(gzip.open('sources.json.gz'))['rows']); ids=json.load(open('batch.json'))['ids']
manifest=index(list(map(json.loads,path.open())),'original_id'); scores=index(load('official'))
plain=index(load('plain')); reuse=index(load('reuse'))
for m in [src,manifest,scores,plain,reuse,index(load('axis')),index(load('joint'))]:assert set(ids)==set(m) and len(ids)==len(m)==50
assert H(''.join(i+'\n' for i in sorted(ids)).encode())=='d0914caac24f584d125d27b5731ed01b70d00c524be84dcf3510ff9f4029f4bb'
sys.path.insert(0,'../tools');from impossible1 import meet

def proposals(d,z,t):
 # Retain only valid paired tests inside the given domain, with the domain fixed.
 yield 'unchanged',z
 yield 'swap',z[::-1]
 yield 'twin',t
 for k in range(4):
  for dx in [-1,1]:
   a=list(z[0]+z[1]);a[k]+=dx;v=(tuple(a[:2]),tuple(a[2:]))
   if all(d[0]<=b<=e<=d[1] for b,e in v):yield f'step{k}:{dx}',v

def review_a(d,z,v,probes):
 def profile(rows):
  m=meet(*d,*rows[0],*rows[1]);return bool(m),tuple(bool(m) and m[0]<=x<=m[1] for x in probes)
 a,b=profile(z),profile(v)
 if a[0]!=b[0]:return 'existence'
 return next((x for x,y,w in zip(probes,a[1],b[1]) if y!=w),None)

def review_b(d,z,v,probes):
 # Count active rows through all starts and first excluded ticks, separately by side.
 delta=C.defaultdict(lambda:[0,0]);n=[0,0]
 for j,rs in enumerate([z,v]):
  for a,b in rs:delta[a][j]+=1;delta[b+1][j]-=1
 for x in sorted(delta):
  for j in [0,1]:n[j]+=delta[x][j]
  if d[0]<=x<=d[1] and (n[0]==2)!=(n[1]==2):return x
 return None

def generate():
 cases={};labels={}
 for i in ids:
  r=src[i];d=tuple(r['domain']);z,t=(tuple(map(tuple,y['rules']['rows'])) for y in (r,r['twin']))
  probes=tuple(sorted({r['twin']['x'],*(x for x,_ in r['worked'])}))
  for base,alt,prefix in [(z,t,""),(t,z,"reverse:")]:
   for name,v in proposals(d,base,alt):
    if prefix and name in ("unchanged","swap","twin"):continue
    name=prefix+name
    assert all(d[0]<=a<=b<=d[1] for a,b in base+v)
    token=H((i+'/'+name).encode()); assert token not in cases
    cases[token]=(d,base,v,probes);labels[token]=(i,name)
 return dict(sorted(cases.items())),labels

def truth(d,rs):
 short,long=sorted(rs,key=lambda row:row[1]-row[0]);assert short[1]-short[0]<=251
 return {x for x in range(short[0],short[1]+1) if x in range(long[0],long[1]+1) and d[0]<=x<=d[1]}

def trial():
 cases,labels=generate();pred=[{k:f(*v) for k,v in cases.items()} for f in (review_a,review_b)]
 digest=H(json.dumps(pred,sort_keys=True,separators=(',',':')).encode());print('predictions sha256',digest,file=sys.stderr)
 results=C.defaultdict(C.Counter); witnesses={};methods=C.defaultdict(C.Counter)
 for k,(d,z,v,_) in cases.items():
  i,name=labels[k]; delta=truth(d,z)^truth(d,v);c=results[i]
  if name in ['unchanged','swap']:assert not delta
  if name=='twin':assert delta and all(p[k] is not None for p in pred)
  c['faults' if delta else 'controls']+=1
  for method,p in zip('AB',pred):
   reason=p[k]; flag=reason is not None
   if reason=='existence':assert bool(truth(d,z))!=bool(truth(d,v))
   elif flag:assert reason in delta
   key=method+('T' if flag==bool(delta) else 'F')+('P' if flag else 'N')
   c[key]+=1;methods[name.split(':')[0][:4]][key]+=1
  if delta and pred[0][k] is None:witnesses.setdefault(i,f'{name}@{min(delta)}')
 total=sum(results.values(),C.Counter());print('blind',len(cases),dict(total),'ids missed by A',len(witnesses),file=sys.stderr)
 assert total['BTP']==total['faults'] and total['BTN']==total['controls'] and total['AFN']>0
 assert total['controls']>=100 and total['faults']>=50
 print('by class', {k:dict(v) for k,v in methods.items()}, file=sys.stderr)
 return results,witnesses

def verify(i):
 r=src[i];doc=r['doc'];s=scores[i];m=manifest[i];a=plain[i];g=m['gates']
 assert doc['cc']=='lu';v=r['provenance'];match=v['src']=='match'
 assert bool(r['second'])==(r['unit'] in ['civil day ordinal','calendar ordinal'])
 assert (match and r['unit'] in ['table row','calendar ordinal']) or (not match and v['src']=='unlocated' and r['unit']!='calendar ordinal')
 assert v['permitted_source_hash']==(match and not r['second']) and v['second']==('unlocated' if r['second'] else 'single')
 assert s['original']==(['L014'] if v['permitted_source_hash'] else ['L014','L018'])
 assert s['version']=='v3' and s['family']=='kit:impossible' and s['diagnostic']=='plain'
 for field in ('failed','remaining','verified','strength'):assert g[field]==s[field]
 assert s['remaining']==['L014'] and s['evidence']==m['source'] and m['points']==s['points']
 assert g['verified']==['L012','unique'] and g['failed']==['L001','L002','L005','L006','L015','L016','audit','fault','search','strength','witness']
 assert m['Q_after']==m['Q_before']==s['q']==0 and not any([m['excellent_after'],m['excellent_before'],s['excellent']])
 assert m['new_id'] is None and m['status']=='retired_plain' and m['why'] and m['change']
 assert m['closest_numeric_peer']==reuse[i]['nearest']
 d=r['domain'];z=r['rules']['rows'];t=r['twin']['rules']['rows'];x=a['swap_witness']
 assert a['background'] in range(d[0],d[1]+1) and r['attack']['box']==r['lift']['box']=='sat'
 assert r['lift']['erased']==r['lift']['erased_axis']==['sat','sat']
 pos,alt=truth(d,z),truth(d,t);assert bool(pos)!=bool(alt) and x in pos^alt
 assert a['signal']==(not pos) and a['clean_witness'] in pos|alt and a['replay']
 assert s['query']==['sat' if pos else 'unsat']
 neg=t if pos else z; assert a['union_fault_at'] in range(neg[0][0],neg[0][1]+1)
 # Each of two conflicting bounds matters on the empty side. Release each in turn.
 names=['row0_from','row0_to','row1_from','row1_to'];assert len(set(a['empty_core']))==2
 for name in a['empty_core']:
  k=names.index(name);n=[row[:] for row in neg];n[k//2][k%2]=d[k%2];assert max(d[0],*(a for a,b in n))<=min(d[1],*(b for a,b in n))
 return [i,'lu',doc['act_id'],doc['prov_id'],r['unit'],'complete',m['status'],s['query'][0],g['strength'],','.join(g['failed']),','.join(g['verified']),','.join(g['remaining']),m['Q_before'],m['Q_after']]

def defects(i):
 # LOCAL review dispositions in checklist order; never added to the official score.
 m=manifest[i];r=src[i];a=plain[i];g=m['gates']
 assert {'L001','L002','L005','L006','L015','L016'}<=set(g['failed'])
 return ['packet only','construction unverified','same producer','no independent oracle',
  'numeric box sat; scope unverified','pins set answer','time role unbound' if r['second'] else 'unit unbound',
  'producer endpoints',f"numeric:{reuse[i]['relation']}",
  'no admitted use shown','global flips','box sat','two necessary bounds on '+a['empty_side'],
  'shared reading: '+r['provenance']['src']+'/'+r['provenance']['second'],'inputs not independently bound','extra conditions unverified','exact endpoint comparison',
  'receipt hash match only' if r['provenance']['permitted_source_hash'] else ('second unlocated by audit; see register.jsonl' if r['provenance']['src']=='match' else 'byte match absent'),'both polarities possible']

def emit(*cells):
 assert all('\t' not in str(x) and '\n' not in str(x) for x in cells);print(*cells,sep='\t')

if __name__=='__main__':
 results,witnesses=trial();groups=C.Counter()
 ratings='faults controls ATP AFN AFP ATN BTP BFN BFP BTN'.split()
 emit(*'original_id cc act_label provision_label unit status decision query strength failed verified remaining Q_before Q_after'.split(),
      *(f'L{j:03}' for j in range(1,20)),*ratings,'A_miss_example')
 for i in ids:
  cols=verify(i);groups[cols[4],cols[7]]+=1
  codes=defects(i);assert len(codes)==19
  emit(*cols,*codes,*(results[i][j] for j in ratings),witnesses.get(i,'-'))
 print(groups,'complete',len(ids),'codes',len(ids)*19,file=sys.stderr)
