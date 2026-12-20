from receipts import *
from strong import validate
import ast,bisect

def load(p):return map(json.loads,gzip.open(p))
def digest(o):return H(json.dumps(o,sort_keys=True,ensure_ascii=False,separators=(',',':'),allow_nan=False).encode())
def receipt(x):
 r={k:x[k]for k in ('version','kind','engine','question')};need(digest(r)==x['id']and digest([x['locked_at'],r])==x['receipt'],'receipt');return 'kit:'+x['receipt']
def loc(d):return tuple(d[k]for k in ['file','sha','start','end'])
class Window:
 def __init__(self,d):
  z=reads.get(d['sha']);need(z,'scope filter');t=z['text'];b=t.encode();a=anchor(d,b)
  u=len(b[:a['start']].decode());v=len(b[:a['end']].decode());self.d=d;self.b=b;self.lo=u;self.t=t[u:v];self.whole=t
  self.all=z['fields'];self.f=[x for x in self.all if x['start']>=u and x['end']<=v]
 def point(self,x):
  m,n=x['start_byte'],x['end_byte'];p=self.b[m:n];need(p.decode()==self.whole[x['start']:x['end']],'bytes')
  return dict(file=self.d['file'],sha=self.d['sha'],span=H(p),start=m,end=n,relative=x['start']-self.lo,**{k:x[k]for k in ('role','value')})
 def pick(self,k):return [f for f in self.f if f['role']==k]
 def label(self,f):return f['value'].get('label')
 def lines(self,kind):return [f for f in self.pick('list')if f['value']['kind']in kind]
 def val(self,f):return int(self.label(f)) if (self.label(f)or'').isdecimal()else -1

def pair(w,q,out):
 need(q['scope'].startswith('One function head per simple slot; observed two adjacent identical heads.'),'other grammar')
 left=w.d['start'];right=w.d['end']
 fs=[x for x in w.all if x['role']=='quantity' and x['end_byte']==right and x['value']['second']==w.lo]
 need(len(fs)==1,'no literal adjacent pair');x,=fs
 need(w.t.casefold()==x['value']['head']and x['start_byte']<left,'word');out['items']=[w.point(x)]
 need(q['template']=='impossible'and q['domain']==[0,2]and q['rules']=={'rows':[[2,2],[1,1]]},'model')
 need(out['reported']is True,'result');out.update(status='expanded adjacent tokens',basis='2 observed; one required by assumed grammar. Anchor originally only second word.')

def cite(w,q,out):
 m=re.fullmatch(r'At character (\d+), (article|child) (\d+) cites (\d+)\. 0 independent bar\. 1 assume other conditions met: an unqualified local return copies the same decision, a separate source supplies yes\. Tests this hypothetical reading only\.',q['scope'])
 need(m,'other scenario');p=w.lo+int(m[1]);u=int(m[3]);v=int(m[4]);need(u==v,'nonreturn')
 cs=[x for x in w.pick('reference') if x['start']==p and x['value'].get('term','').startswith(m[2]) and w.val(x)==v]
 need(len(cs)==1,'citation not read');c,=cs;out.update(status='cited numeral',items=[w.point(c)])
 if m[2]=='child':
  labels=[x for x in w.lines(('parent','numbered'))if x['end']<p];need(labels and w.val(labels[-1])==u,'child heading not independently read');h=labels[-1]
 else:
  labels=[x for x in w.all if x['end']<p and x['role']in ('number','list')and w.val(x)==u and x['start']<=w.lo+40 and not re.search(r'\d',w.whole[:x['start']])]
  need(labels,'article metadata not print');h=labels[0]
 out['items'].append(w.point(h));out['status']='two numeral marks'
 tail=w.whole[c['end']:c['end']+40];is_nested=bool(re.match(r'\)?\s*\([a-z]\)',tail,re.I)or m[2]=='article'and re.match(r'\s*\(\d',tail))
 need(q['domain']==[0,1]and q['template']=='circle'and q['rules']==dict(steps=[dict(no=[[0,0]],otherwise='copy',yes=[[1,1]]if is_nested else [])]),'branch')
 need(out['reported']is(not is_nested),'result');out.update(basis='Two matching numeric labels. 0 held false; 1 uses conditional delegation unless suffix branch. Authority, externality and dependence not inferred.',suffix=is_nested)

def table(w,q,out):
 m=re.fullmatch(r'One explicit (role|item) requirement (\S+) on (\S+); matches first (\d+) rows; no onward links',q['scope']);need(m,'not local')
 kind,req,p,count=m.groups();n=int(count);out['type']=kind
 tab=ast.literal_eval(q['law'].removeprefix('Destination table '));k=tab.index(p)
 need(len(set(tab))==len(tab) and q['domain']==[0,len(tab)-1]and q['rules']==dict(rows=[[k,k],[0,n-1]])and q['template']=='impossible','table encoding')
 need(out['reported']is(k>=n),'table result')
 matches=[]
 for a in ranks[loc(q['doc'])]:
  if (a['kind'],a['p'],a['expect']or a['c'])!=(kind,p,req)or set(a['supply'])!=set(tab[:n]):continue
  for x in w.pick('reference'):
   if (x['start']==w.lo+a['i'] if kind=='item' else w.lo+a['i']<=x['start']<x['end']<=w.lo+a['j']) and w.label(x)==p and ((kind=='item'and x['value'].get('item')==req)or(kind=='role'and 'term'in x['value'])):matches.append((x,a))
 need(matches,'no anchored reference');x,a=matches[0];out.update(items=[w.point(x)],status='reference',matches=len(matches))
 if kind=='role':
  addr=a['other'][p];dest=Window(addr);fs=[f for f in dest.pick('condition') if f['value']['signal']==req];out['scope']='target window only; signal presence is not role supply'
  need(loc(addr)!=loc(q['doc']),'self window');out['signal_match']=bool(fs)==(k<n)
  if fs:out['items'].append(dest.point(fs[0]));out['status']='reference and target signal'
  return
 parents=w.lines(('parent',));ls=[w.label(h) for h in parents];need(sorted(ls)==sorted(tab),'parent list differs');presence=set();child=w.lines(('child',));entries=[]
 for j,head in enumerate(parents):
  end=parents[j+1]['start']if j+1<len(parents)else w.lo+len(w.t);labels=[y for y in child if head['end']<=y['start']<end]
  if req in map(w.label,labels):presence.add(ls[j])
  entries.append(dict(head=w.point(head),until=head['start_byte']+len(w.whole[head['start']:end].encode()),children=[w.point(y)for y in labels]))
 out['entries']=entries;out['status']='parent list';out['printed']=sorted(presence);out['prefix']=sorted(tab[:n]);need(presence==set(tab[:n]),'child list differs')
 need(out['reported']is(p not in presence),'item result');out.update(status='full local label table',basis='Literal nested labels by physical lines; not role, scope, intent or live authority. Domain order arbitrary, full eligible set and intersection checked.')
def batch():
 global ranks,reads
 ranks=collections.defaultdict(list);reads={}
 for r in load('read16.gz'):
  validate(r);reads[r['source']['sha256']]=r
 for a in load('ranks.gz'):
  if a['kind']in ('role','item'):ranks[loc(a['doc'])].append(a)
 route={x['id']:x for x in load('route4.gz')};rows={x['id']:x for x in load('map16.gz')};seen=set()
 for w,path,fun in [('w03','survey.trace.gz',table),('w08','discovery.proofs.gz',pair),('w09','formal.locks.gz',cite),('w09','tests.locks.gz',cite),('w09','uk.lock',cite),('w09','un.lock',cite)]:
  for v in (load(path) if path.endswith('gz') else [json.load(open(path))]):
   r=v[0]if type(v)==list else v;i='kit:'+r['receipt']
   if i not in rows or i in seen:continue
   seen.add(i);need(i==receipt(r)and rows[i]['channel']==w,'id');q=r['question'];need(route[i]['family']=='kit:'+q['template'],'family')
   out=dict(id=i,w=w,status='blocked',reported=route[i]['reported'])
   try:
    if 'reason'in rows[i]:raise Reject(rows[i]['reason'])
    fun(Window(q['doc']),q,out)
   except Reject as e:out['reason']=str(e)
   yield out
 need(set(rows)==seen,'coverage')
if __name__=='__main__':
 data=list(batch());print(collections.Counter((x['w'],x['status'],x.get('reason'))for x in data));print(collections.Counter(x.get('signal_match')for x in data if x.get('type')=='role'))
 if sys.argv[1:]==['emit']:need(not Path('span16.gz').exists(),'frozen');write('span16.gz',data)
 need(list(load('span16.gz'))==data,'drift')
