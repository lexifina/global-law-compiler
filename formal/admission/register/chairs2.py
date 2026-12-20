"""Reconstruct sectioned inputs from completed review3 test copies. Not the original records."""
from pathlib import Path as P
import hashlib,re,json,sys,collections
D=P('compose');sys.path.insert(0,str(D));from run import solve
cases=[];sha={}
words='zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty'.split()
def query(tag,find='',put='',kinds=(),expected=()):
 t=(D/f'review3/{tag}.txt').read_text().split('\n',1)[1].rstrip('\n');sha[tag]=hashlib.sha256(t.encode()).hexdigest()
 assert sha[tag] in (D/'match.before').read_text()
 if find:assert t.count(find)==1,find;t=t.replace(find,put)
 pp=dict(re.findall(r'^sec:(\w+) (.+?)(?=\nsec:\w+ |\Z)',t,re.M|re.S));assert len(pp)>=5
 a=dict(title=t.splitlines()[0],lang='en',pp=[dict(prov_id='sec:'+i,text=v)for i,v in pp.items()]);p,r,b,c=solve(a)
 assert b['result']=='sat'
 q={z['question'].kind:z for z in r};assert len(q)==len(r)
 actual=[q[k]['positive']['result'] if k in q else '?' for k in kinds]
 want=['?' if x is None else 'sat' if x else 'unsat'for x in expected]
 grade='match' if want==actual else 'open' if '?' in actual else 'wrong'
 cases.append(dict(tag=tag,find=find,put=put,kinds=kinds,actual=actual,want=want,grade=grade,signal=[k for k in kinds if k in q and q[k]['signal']]))
 assert all(not z['hit'] for z in r)
def roster(find,put,want):query('Y01',find,put,['roster'],[want])
roster('','',False)
for n in range(1,13):
 # n+1 declared members. With overlap, max category count=2, upper 7.
 roster('seven other members',words[n]+' other members',2<=n+1<=7)
for n in range(2,12):
 # n slots in final category. cap 6+n, lower n, given 8.
 roster('one other member.',words[n]+' other members.',n<=8<=n+6)
for put in ['one other member, except when a vacancy exists.','one other member plus a secretary.','one other member and an observer.','one other member. (g) one member.','one other member. A further member shall be appointed.','one other member unless two are required.']:
 roster('one other member.',put,None)
for n in range(1,21):
 # Base 12. If extras seated, 14 may be present but at most 12 can vote. No abstentions on tie test.
 query('Y09','Six members of the Committee shall form',words[n].title()+' members of the Committee shall form',['meeting-extra','turnout-extra'],[n<=14,n<=12])
for put in ['subsection (5)','subsection (9)','subsection (16)']:
 query('X09','co-opted under subsection (6)','co-opted under '+put,['meeting-extra','turnout-extra'],[None,None])
out=P('proofs/register/chairs2.json');out.write_text(json.dumps(dict(src=sha,files={k.name:hashlib.sha256(k.read_bytes()).hexdigest()for k in D.glob('*.py')},cases=cases),indent=1))
print(collections.Counter((z['tag'],z['grade'])for z in cases))
for z in cases:
 if z['grade']!='match':print(z['put'],z['actual'],z['want'],z['signal'])
