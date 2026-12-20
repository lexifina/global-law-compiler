# Companion verifier; proposals are not gate decisions. No producer imports.
from span16 import *
import span16 as s
import read16 as scanner
from copy import deepcopy

def controls():
 raw='Ä\n(1)\n(a) red\n(2)\n(b) blue\n(3) See subsection (1)(a). and and.'
 def inspect(t):
  r=scanner.read(dict(text=t,key=H(t.encode())))
  return [(x['role'],x['value'])for x in r['fields']]
 def local(t):
  j=None;yes=[];repeat=[];refs=[]
  for role,v in inspect(t):
   if role=='list':
    if v['kind']=='parent':j=v['label']
    if v['kind']=='child' and v['label']=='a':yes.append(j)
   if role=='quantity':repeat.append(v['head'])
   if role=='reference' and 'item'in v:refs.append((v['label'],v['item']))
  return yes,repeat,refs
 clean=(['1'],['and'],[('1','a'),('2','b'),('1','a')]);need(local(raw)==clean,'fixture')
 for a,b in [('red','green'),('blue','yellow'),('Ä','€')]:need(local(raw.replace(a,b))==clean,'stable')
 for a,b in [('and and','and any'),('and and','2and and'),('and and','and, and'),('(1)(a)','(2)(a)'),('(1)(a)','(1)(b)'),('(a) red','(x) red'),('(b) blue','(a) blue'),('(1)\n','(4)\n')]:need(local(raw.replace(a,b))!=clean,'fault')
 print('clean=1 stable=3 changes=8')

def test_states(x,q):
 circle=q['template']=='circle';lo,hi=q['domain'];t=q['twin']
 def sign(r,j):
  if not circle:
   need(len(r['rows'])==2 and all(lo<=a<=b<=hi for a,b in r['rows']),'rules')
   return any(j<a or b<j for a,b in r['rows'])
  st,=r['steps'];need(st in [dict(no=[[0,0]],otherwise='copy',yes=u)for u in [[],[[1,1]]]],'step')
  # possible stationary Boolean values (0=no, 1=yes, else copy)
  return sum(y==(False if not j else True if st['yes']else y) for y in [True,False])!=1
 a,b=([sign(r,j)for j in range(lo,hi+1)] for r in [q['rules'],t['rules']]);w=t['x']
 need(lo<=w<=hi and a[w]!=b[w],'twin')
 need((any(a) if circle else all(a)) is x['reported'] and (any(b) if circle else all(b)) is not x['reported'],'aggregate')
 need(len({v['x'] for v in q['decided']})==len(q['decided'])>=2 and all(lo<=v['x']<=hi and v['hit']is a[v['x']]for v in q['decided']),'samples')

def strict(x,w,q):
 need(not q['second'],'second');need('reason' not in x,'failed')
 test_states(x,q)
 def mark(a):
  b=w.b;i,j=a['start'],a['end'];need(0<=i<j<=len(b) and a['file']==w.d['file'] and a['sha']==H(b) and H(b[i:j])==a['span'] and a['relative']==len(b[:i].decode())-w.lo,'commitment');return b[i:j].decode()
 words=list(map(mark,x['items']));m=x['items'][0]
 if x['w']=='w08':
  a,b=words[0].split();need(a.casefold()==b.casefold()==w.t.casefold() and a.isalpha() and b.isalpha(),'tokens')
  u=w.lo+m['relative'];v=w.lo+len(w.t)
  need(not any(c.isalnum()or c=='_' for c in w.whole[max(0,u-1):u]+w.whole[v:v+1]),'boundary')
  need(q['unit']=='slot count' and q['twin']=={'x':1,'rules':{'rows':[[1,1],[1,1]]}},'pairs')
  return 'pair'
 if x['w']=='w09':
  need(q['unit']=='scenario'and x['items'][1]['end']<=m['start'],'order');p=m['value']['label'];need(p==words[0].strip() and p.isdecimal() and p==words[1].strip('().°'),'same marks')
  for a in x['items']:
   u=w.lo+a['relative'];v=u+len(mark(a));need(not any(c.isdigit()for c in w.whole[max(0,u-1):u]+w.whole[v:v+1]),'stuck digit')
  return 'numeric only'
 need(x['status']=='full local label table'and q['unit']=='table row','type');t=w.t
 need(not w.whole[w.lo+len(t):].strip() and not re.search(r'(?m)^[ \t]*\([0-9]+[A-Za-z]?\)',w.whole[:w.lo]),'truncated')
 need(x['matches']==1,'multiple origins');arg=m['value'];p=arg['label'];c=arg['item'];before=t[:m['relative']]
 need(re.search(r'(?i)(?:\bsubsections?\s*\(|\bayat\s*\(|\bodseku\s*)$',before),'marker')
 need(re.fullmatch(re.escape(p)+r'(?:\)[ \t]*\(|[ \t]+písm\.[ \t]+|\)[ \t]+huruf[ \t]+)'+re.escape(c),words[0],re.I),'shape')
 labels=[];supply=set();heads=list(re.finditer(r'(?m)^[ \t]*\(([0-9]+)\)(?=\s)',t))
 need(len(heads)==len(x['entries']),'extra labels')
 need(not re.search(r'(?m)^[ \t]*[-*•>]|\)\s*\([ivx]{2,}\)\s',t,re.I),'layout')
 for j,(entry,h)in enumerate(zip(x['entries'],heads)):
  parent=entry['head'];n=h[1];need(n==str(j+1) and mark(parent)=='('+n+')','sequence');labels.append(n)
  end=heads[j+1].start()if j+1<len(heads)else len(t);tail=t[h.end():end]
  need(not re.match(r'[ \t]*\([a-z]\)',tail,re.I),'inline heading')
  need(entry['until']==w.d['start']+len(t[:end].encode()),'line bounds')
  children=entry['children'];chars=[re.fullmatch(r'\(([a-z])\)|([a-z])[.)]',mark(a),re.I) for a in children]
  need(all(chars) and ''.join((k[1]or k[2]).lower()for k in chars)=='abcdefghijklmnopqrstuvwxyz'[:len(chars)],'child sequence')
  if any(a['value']['label']==c for a in children):supply.add(n)
 need(sorted(supply)==x['printed']==x['prefix']and (p not in supply)is x['reported'],'supply')
 return 'item'

def run():
 controls();span={x['id']:x for x in batch()};need(span=={x['id']:x for x in load('span16.gz')},'replay')
 pointers={v['id']:v for v in load('map16.gz')};views={x['key']:x['ref']for x in load('refs16.gz')};counts=collections.Counter();seen=set()
 for path in ('survey.trace.gz','discovery.proofs.gz','formal.locks.gz','tests.locks.gz','uk.lock','un.lock'):
  for v in (load(path) if path.endswith('gz') else [json.load(open(path))]):
   z=v[0]if type(v)==list else v;i='kit:'+z['receipt'];q=z['question']
   if i not in span or i in seen:continue
   x=span[i];seen.add(i);o=dict(id=i,w=x['w'],digest=digest(x),decision='hold')
   if 'reason'in x:o['reason']=x['reason']
   elif 'signal_match'in x:o['reason']='signal only' if x['signal_match']else 'different marker'
   else:
    w=Window(q['doc']);d=w.d;ref=dict(file=d['file'],**anchor(d,w.b));k=pointers[i]['keys'][0]
    need(views[k]==ref and H(json.dumps(ref,sort_keys=True).encode())==k,'anchor');o['ref']=ref
    try:
     result=strict(x,w,q);o['facet']=result
     if result!='numeric only':o['decision']='propose literal'
     else:o['reason']='numeric equality only'
    except Reject as e:o['reason']=str(e)
   counts[x['w'],o.get('reason',o.get('facet'))]+=1;yield o
 need(len(seen)==len(span)==1086,'coverage');print(counts)
if __name__=='__main__':
 data=list(run());p='verify16.gz'
 if sys.argv[1:]==['emit']:need(not Path(p).exists(),'frozen');write(p,data)
 need(data==list(load(p)),'replay')
