"""One packet dispatcher. Text/selected facts -> paired draft -> card; lock + replay only after approval.
Not a retriever. The packet supplier is responsible for selection, provenance, identity and legality.
"""
from importlib import import_module
from route import T,root,canonical,digest,external,text,identity,plan
from logic import require
from bridge import checkdoc
from rounds import lexical
from auto import auto
import time,sys,json,signal

profiles={
'amendment':'amendment', 'arithmetic':'weekday year direction interest clocks impossible',
'chain':'extension recursion solutions missing name','citations':'constitutional federal',
'counting':'allocation feasibility totals','dates':'record_date eu_date treaty_date',
'limits':'ceiling powers','modes':'duties polarity precedence','pinpoint':'destination pinpoint',
'prices':'wages fees treaty','temporal':'ended replacement sunset','mutual':'minimum implementation',
'kin':'neither both','event_probe':'eligibility fine','unit_probe':'parallel'}
folders=dict(amendment='amend',counting='counts',temporal='timecards',pinpoint='pin',event_probe='events',unit_probe='bilingual')
source={k:m for m,ks in profiles.items() for k in ks.split()}
assert set(source)|lexical=={k for k,v in T.items() if v['op'] not in external}

# Arity and dispatch are checked BEFORE the template can read user fields. No templated
# packet is allowed to supply parsed rows, approval inside raw, or an alternative world.
def arity(k):
 if k in ('weekday','year','direction','clocks','impossible'):return 1
 if k in ('destination','pinpoint','amendment','recursion','solutions','ended','replacement'):return 3
 return 4 if k in ('eu_date','federal') else 2

def fields(m):
 return dict(prices='test',kin='case',mutual='procedure',event_probe='act place units object first second readers',unit_probe='event').get(m,'').split()

def extras(m):return set(dict(dates='panel cc',citations='panel cc repeated').get(m,'').split())

def profile(k,r):
 m=source[k];mod=import_module(m);q=r.copy();req=set(fields(m))|{'docs','id','source','type'}
 require(req<=q.keys()<=req|extras(m),'wrong fields');require(q['type']==k and text(q['id']) and text(q['source']))
 docs=q['docs'];require(type(docs)==list and len(docs)==arity(k),'wrong number of documents')
 for d in docs:
  require(set(d)=={'lang','ref','text','sha'});checkdoc(d)
 if m=='unit_probe':
  p=mod.packet(q,q['event']);p['source']=q['source']
 elif m=='event_probe':
  el=k=='eligibility';a,b=q['first'],q['second'];by,other=q['readers'];require(identity(by)!=identity(other));require(type(q['readers'])==list)
  require([q['units'],q['object']]==(['years','eligible electoral class'] if el else ['IDR','criminal fine']))
  require(q['act'] in (('vote','stand-lower','stand-upper','stand-national') if el else ('set-penalty',)))
  code=('citizen:' if el else 'city:')+q['act'];require(type(a)==type(b)==list and len(a)==len(b)==3 and a[:2]==b[:2] and text(a[2]) and text(b[2]),'need two complete readings')
  for g in (a,b):
   for tag,s,n in g[:2]:require(tag==code and text(s) and type(n)==int and n>=0)
  p=mod.packet(q,a,b);p['annotation']['by']=by;p['transcript']['by']=other
 else:
  for a in extras(m)&q.keys():require(type(q[a])==bool if a=='repeated' else text(q[a]))
  if m=='prices':require(type(q['test'])==list and len(q['test'])==2 and all(map(text,q['test'])))
  if m=='kin':require(type(q['case'])==dict and all(map(text,q['case'].values())))
  p=mod.translate(q)
 require(p['type']==k and p['docs']==docs);return p

def expand(k,q):
 require(__debug__,'run with assertions enabled');require(type(q)==dict and len(canonical(q).encode())<2200000,'packet cap')
 if 'candidate' in q:
  require(q['candidate']['type']==k and q['candidate']['purpose'] in ('copy','reading'),'wrong task or fixture');return q
 require(q['type']==k,'wrong task')
 if 'raw' in q:
  require(set(q)<={'type','raw','approval'} and type(q['raw'])==dict and len(canonical(q['raw']))<900000)
  p=profile(k,q['raw']);return p if 'approval' not in q else dict(p,approval=q['approval'])
 if T[k]['op'] not in external:
  if 'texts' in q:require(k in lexical and not {'annotation','docs','transcript','candidate'}&q.keys(),'mixed packet')
  else:require({'docs','annotation','transcript'}<=q.keys(),'supply raw or a complete pair of readings')
 return q

# Reject ambiguous JSON before hashing. A per-packet virtual CPU fuse also bounds grammar work.
def strict(line):
 def unique(pairs):
  d=dict(pairs);require(len(pairs)==len(d),'duplicate key');return d
 return json.loads(line,object_pairs_hook=unique,parse_constant=lambda _:require(False))

def serve(expected=None):
 def stop(a,b):raise TimeoutError('packet CPU limit')
 signal.signal(signal.SIGPROF,stop)
 for line in sys.stdin.buffer:
  start=time.process_time();k=expected;out={};stamp=time.strftime('%FT%TZ',time.gmtime());raw=False
  try:
   signal.setitimer(signal.ITIMER_PROF,5)
   require(len(line)<5000000,'line cap');q=strict(line.decode());raw='raw' in q
   if k is None:k=q.get('candidate',q)['type']
   require(k in T,'unknown task');out=auto(expand(k,q));canonical(out).encode()
  except Exception as e:
   out=dict(answer='unknown',error=(type(e).__name__+': '+str(e)[:180]).encode(errors='replace').decode(),**plan(k if type(k)==str else ''))
  finally:signal.setitimer(signal.ITIMER_PROF,0)
  out['total_cpu']=round(time.process_time()-start+out.get('child_cpu',0),6)
  event={s:out[s] for s in ('method','sha256','answer','receipt','total_cpu','check_result') if s in out}
  event.update(utc=stamp,raw=raw,type=k if type(k)==str and k in T else None,state='card' if 'card' in out else 'stop' if 'error' in out else 'replay')
  with (root/'packets.jsonl').open('a') as w:w.write(canonical(event)+'\n')
  print(canonical(out),flush=True)
if __name__=='__main__':serve()
