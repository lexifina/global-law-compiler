#!/usr/bin/env python3
"""Private conditional symptom checker. A lock detects changes; it does not authenticate a reader."""
import sys,os,json,time,hashlib,resource,subprocess as sp,re
from pathlib import Path
from catalogue import T,root
from logic import typecheck,require,check,primary
version='form.2'
external={'record','reader'}
joined=set('polarity ceiling eligibility duties precedence powers wages fine fees implementation minimum treaty neither both'.split())
keys='actor action trigger place time unit object'.split()
def canonical(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,allow_nan=False,separators=(',',':'))
def digest(x):return hashlib.sha256(canonical(x).encode()).hexdigest()
def text(x):return type(x)==str and bool(x.strip()) and x.casefold().strip() not in ('?','unknown','none','n/a','tbd','null','*')
def identity(s):
 import unicodedata
 require(text(s) and s.isprintable() and len(s)<=125,'invalid reader id')
 a=' '.join(unicodedata.normalize('NFKC',s).casefold().split());require(text(a));return a
def question(k,rows):
 r=T[k];return r['question']+'? Test only: '+r['encoding']+' ['+'; '.join(' '.join(row) for row in rows)+']. Assumes: '+r['requires']+'.'
def common(sides):
 require(type(sides)==list and len(sides)==2,'two applications needed')
 for d in sides:
  require(all(text(d.get(k)) for k in keys+['version','authority','exceptions','priority','viability']),'scope or feasibility not established')
  require(d.get('applies') is True and d.get('survives') is True,'inactive or overridden')
 require(all(sides[0][k]==sides[1][k] for k in keys),'no common case')
 return {k:sides[0][k] for k in keys}
def validate(c):
 k=c['type'];r=T[k];op=r['op'];require(op not in external,r['requires'])
 if c.get('purpose')!='fixture':
  from rounds import verify
  return verify(c)
 require(c.get('purpose') in ('fixture','copy','reading'),'set purpose explicitly')
 require(text(c.get('source')) and text(c.get('id')),'identify a source')
 require(c['extractor']!=c['second_by'] and all(map(text,[c['extractor'],c['second_by']])),'separate extractors needed')
 require(c['rows']==c['second'],'translations differ');typecheck(op,c['rows'])
 require(c['scope']==r['requires'] and c.get('accepted') is True,'confirm assumptions explicitly')
 require(c.get('purpose')=='fixture' or (c.get('quotes') and all(text(x) for x in c['quotes']) and type(c['quotes'])==list),'missing evidence')
 if k in joined:
  common(c['applications']);require(c['applications']==c['second_applications'],'scope disagreement')
 if c['purpose']=='reading' or k in joined and c['purpose']!='fixture':
  require(c['purpose']=='reading' and text(c.get('reader')) and c['reader'] not in (c['extractor'],c['second_by']) and c['approved']==question(k,c['rows']),'independent read-back required')
 require(len(canonical(c))<2000000,'candidate too large')
 return c

def lock(c):
 validate(c);require(len(canonical(c))<2000000,'oversize');p={'v':version,'candidate':c,'readback':c['reader_card']['readback'] if c['purpose']!='fixture' else question(c['type'],c['rows'])};return json.loads(canonical(dict(p,sha256=digest(p))))
def open_lock(l):
 p=lock(l['candidate']);require(l==p and digest(l)==digest(p),'changed since lock');return p['candidate']
def plan(k,n=0):
 r=T.get(k);t=2
 if r is None:return dict(method='reader',reason='unknown type',limit_cpu=0)
 op=r['op'];a,b,f=r['route'];enc=r['encoding'];hint=r['weight']
 if op in external:t=0
 if op=='empty' and n>256:b='two extremal witnesses'
 if op=='omit' and n>512:b='reverse subsequence'
 if op=='defeat' and n>128:b='best rank per sign'
 if op=='sat':a='CaDiCaL by connected part';enc+='; no cross-part variable'
 if op=='fixed':a='signed component walk';enc+='; any cycle breaks uniqueness'
 return dict(method=a,check=b,encoding=enc,limit_cpu=t,fallback=[b+' (required)',f],reason=r['problem_class']+': '+hint+'; '+r['requires'])

def run_locked(l):
 from fast import solve,replay
 c=open_lock(l);op=T[c['type']]['op'];a=typecheck(op,c['rows']);n=sum(map(len,c['rows']));v=solve(op,a);w=replay(op,a,n)
 require(type(v)==type(w)==bool and v==w,'unknown or disagreement')
 return dict(answer='signal' if v else 'clear on these facts',scope=c['purpose'],check_result=w,legal='not adjudicated')
def child():
 resource.setrlimit(resource.RLIMIT_CORE,(0,0));resource.setrlimit(resource.RLIMIT_CPU,(2,3));resource.setrlimit(resource.RLIMIT_AS,(768<<20,768<<20))
 try:print(canonical(run_locked(json.load(sys.stdin))))
 except Exception as e:print(canonical({'error':str(e)[:160]}))
def safe(l):
 with sp.Popen([sys.executable,'-B',str(root/'route.py'),'--child'],stdin=sp.PIPE,stdout=sp.PIPE,stderr=sp.DEVNULL,text=True) as p:
  p.stdin.write(canonical(l));p.stdin.close();out=p.stdout.read();_,status,u=os.wait4(p.pid,0);p.returncode=os.waitstatus_to_exitcode(status)
  d={'error':'cpu, memory or process limit','code':p.returncode} if p.returncode else json.loads(out)
  return dict(d,child_cpu=round(u.ru_utime+u.ru_stime,6),rss_kb=u.ru_maxrss)

def save_lock(l):
 d=root/'locks';d.mkdir(exist_ok=True);f=d/(l['sha256']+'.json');s=canonical(l)
 try:
  with f.open('x') as w:w.write(s)
 except FileExistsError:require(f.read_text()==s,'partial or altered lock')

def route(q,record=True):
 start=time.process_time();d={'answer':'unknown','utc':time.strftime('%FT%TZ',time.gmtime()),'v':version}
 try:
  c=q.get('candidate',q);k=c.get('type','');d.update(type=k,**plan(k));l=lock(q) if 'candidate' not in q else q
  c=open_lock(l);d.update(plan(k,sum(map(len,c['rows']))));d.update(sha256=l['sha256'],readback=l['readback'])
  if record:save_lock(l)
  d.update(safe(l))
 except Exception as e:d.update(error=type(e).__name__+': '+str(e)[:200])
 d.update(cpu=round(time.process_time()-start+d.get('child_cpu',0),6))
 if record:
  with (root/'decisions.jsonl').open('a') as w:w.write(canonical(d)+'\n')
 return d
if __name__=='__main__':
 if sys.argv[1:]==['--child']:child()
 else:
  if len(sys.argv)==1:execute=route
  elif sys.argv[1:]==['--audit']:
   from proof_route import audit as execute
  else:raise SystemExit('usage: route.py [--audit]')
  for line in sys.stdin:
   try:q=json.loads(line)
   except Exception:q={}
   print(canonical(execute(q)),flush=True)
