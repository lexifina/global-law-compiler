"""Fail closed. All counts are historical IDs; a packet is NOT a pass."""
from pathlib import Path
from hashlib import sha256
import json,gzip,collections,sys
Counter=collections.Counter
def must(ok,msg):
 if not ok:raise ValueError(msg)
def verify(pin='in38.sha'):
 def sha(f):return sha256(Path(f).read_bytes()).hexdigest()
 must(sha(pin)=='68d5985536eb98e4e7aa7005ea8476ae885ce101eb3e4dcac1c6ce4924d112d4','manifest')
 for ln in Path(pin).read_text().splitlines():
  h,p=ln.split();must(sha(p)==h,p)
def j(f):return json.loads(Path(f+'.json').read_bytes())
def canon(d):return json.dumps(d,sort_keys=True,separators=(',',':'))
def adds():
 a=collections.defaultdict(dict)
 def set1(i,k,v):
  must(k not in a[i],'dup '+i);a[i][k]=v
 for v,n in [(27,22),(28,76)]:
  rows=j('overlay'+str(v));must(len(rows)==n,'size')
  for r in rows:
   must(r['clear']==['L014']and not r['search']and not r['used'],'claim');set1(r['id'],'L014',str(v))
 set1('formal-wave/wlform-lean/evidence/Bands.lean:brRepair','replace','29: inverse, not printed repair')
 for i in j('retire30')['ids']:set1(i,'stop',True)
 for path,v,theorems in [('Certificate',31,['from_state','from_trace']),('Reading',34,['finite_readings','missing_fact','tie_criterion'])]:
  for name in theorems:set1('formal/Juris/'+path+'.lean:'+name,'use',str(v))
 for r in j('adjudicate32'):
  i=r['id'];set1(i,'words',r['disposition'])
  if not r['hold_ordinal']:
   for c in ['L008','L014']:set1(i,c,'32')
 for i,r in j('deck33').items():set1(i,'deck',r['reason'])
 for i,r in j('key35')[0].items():set1(i,'suite','v35 projection: '+r[0])
 for i,r in j('links36').items():set1(i,'control',r['status'])
 for i,r in j('explain37').items():set1(i,'veto',r['reason'])
 return a
why={'L001':'supplied interval only','L002':'exclude restatement or construction','L005':'proof by contradiction; only use inside satisfiable theorem v31','L006':'answer-bearing condition','L007':'does not exercise described predicate','L010':'no qualifying use credited','L011':'global sign not distinguished; never score as discriminatory twin','L012':'unsatisfiable assumptions','L013':'no locked input essential','L015':'unanchored input','L016':'extra premise not discharged','L019':'value-independent contradiction'}
def apply(r,a):
 i=r['id'];codes=r['codes'].split();p=r['packets'];credit=r['credit'];detail=r['detail']
 must(set(codes)==set(p)|set(detail) and not set(p)&set(detail),'coverage')
 stop=a.get('stop',False);must(not stop or a=={'stop':True}and not set(p)-set(credit),'retired')
 must(not ('deck'in a) or detail.get('L014','').startswith('link19:'),'deck')
 for k,c in [('control','L008'),('words','L008'),('replace','L008'),('suite','L008'),('use','L010')]:
  if k in a:must(c in detail,(k,i))
 if 'veto'in a:must(r['kind']=='Z3' and r['route']=='plain','block')
 for c in ('L008','L014'):
  if c in a:must(c in detail and c not in p,'overlap')
 status={};ref={}
 for c in codes:
  if c in credit:s='credit';w='J8' if c=='L010'else 'v'+p[c]
  elif c in p or c in a:s='proposed';w='v'+(p.get(c)or a[c])
  elif c=='L010'and ('use'in a or detail[c].startswith('v24')):s='application';w='v'+a.get('use','24')
  elif c=='L008'and 'replace'in a:s='replacement';w=a['replace']
  elif c in ('L003','L004'):s='new tests';w='v14'
  elif c=='L009':s='merged';w='v13'
  elif c=='L017':s='direct';w=r['route']
  else:s='hold';w=why.get(c,detail[c])
  status[c]=s;ref[c]=w
 return dict(id=i,kind=r['kind'],family=r['bucket'],dispatch=r['route'],action='STOP' if stop else 'math only'if r['route']=='J8'else 'hold direct'if 'veto'in a else 'not admitted',historical=status,reference=ref,additional=a)
def tab(rows):
 B=collections.defaultdict(list);seen=set();m=collections.defaultdict(Counter);action=Counter()
 for r in rows:
  must(r['id']not in seen,'dup');seen.add(r['id']);B[r['kind'],r['family']].append(r);action[r['action']]+=1
  for c,s in r['historical'].items():m[c][s]+=1
 must(len(seen)==10467 and len(B)==137 and action=={'STOP':9,'math only':5,'hold direct':32,'not admitted':10421},'population')
 for c,d in [('L014',{'credit':3181,'proposed':968,'hold':5918}),('L018',{'credit':3363,'proposed':581,'hold':142}),('L008',{'proposed':61,'replacement':1,'hold':538}),('L010',{'application':7,'credit':1,'hold':49})]:must(m[c]==d,(c,m[c]))
 def tally(seq):return ', '.join('%s:%s'%e for e in sorted(Counter(seq).items())) or '-'
 lines=['Kind | Bucket | N | Frozen dispatch | Action | Code:state counts','---|---|---:|---|---|---']
 for (k,b),g in sorted(B.items()):
  lines.append(' | '.join([k,'`'+b+'`',str(len(g)),tally(x['dispatch'] for x in g),tally(x['action'] for x in g),tally(c+' '+s for x in g for c,s in x['historical'].items())]))
 return dict(historical=m,action=action,delta=Counter(k for r in rows for k in r['additional']),stopped=Counter(c+' '+s for r in rows if r['action']=='STOP'for c,s in r['historical'].items())), '\n'.join(lines)+'\n'
def make():
 verify();a=adds();rows=[]
 for r in map(json.loads,gzip.open('ledger26.gz')):rows.append(apply(r,a.pop(r['id'],{})))
 must(not a,'unmapped');summary,table=tab(rows)
 return {'ledger38.gz':(''.join(canon(r)+'\n'for r in rows)).encode(),'matrix38.md':table.encode(),'summary38.json':(canon(summary)+'\n').encode()}
def check(expected,files):
 must(files==expected,'receipt set')
def read(f):return gzip.open(f).read()if f.endswith('.gz')else Path(f).read_bytes()
if __name__=='__main__':
 out=make();print(out['summary38.json'].decode())
 if sys.argv[1:]==['emit']:
  for f,b in out.items():
   with open(f,'xb')as fd:fd.write(gzip.compress(b,mtime=0)if f.endswith('.gz')else b)
 check(out,{f:read(f) for f in out})
