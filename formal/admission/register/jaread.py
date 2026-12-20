"""Independent read of consecutive Japanese quorum and decision paragraphs. Not a claim about a whole act.
No prior rules table, metadata, translation or other output as input. Offsets in decoded Unicode characters.
"""
import re,json,hashlib,pathlib,collections
P=pathlib.Path
sha=lambda b:hashlib.sha256(b).hexdigest()
body='[一-龥々]{1,24}(?:会議|会)'
head='(?:第[一二三四五六七八九十百]+条|[０-９]+)　'
members='委員(?:及び議事に関係のある(?:臨時|特別)委員)?'
limits={'過半数':('>',1,2),'半数以上':('>=',1,2),'三分の一以上':('>=',1,3),'三分の二以上':('>=',2,3),'四分の三以上':('>=',3,4)}
for k,n in enumerate('一二三四五六七八九十',1):limits[n+'人以上']=('>=',k,None)
th='(?:'+'|'.join(limits)+')'
Q=re.compile(head+'(?P<quorum>(?P<qbody>'+body+')(?:（以下「(?P<alias>'+body+')」という。）)?(?:の会議)?は、(?:(?P<m>'+members+')の(?P<t>'+th+')|(?P<r>'+th+')の(?P<n>'+members+'))(?:が出席しなければ|の出席がなければ)、(?P<actions>(?:(?:議事|会議|これ)を)?開(?:く|き、議決(?:を)?(?:行う|する)))ことができない。)')
D=re.compile(head+'(?P<decision>(?P<dbody>'+body+')の議事は、(?P<present>(?:出席(?:した)?(?P<m>'+members+')|(?P<n>'+members+')で会議に出席したもの))の(?P<d>'+th+')(?:で|をも[っつ]て)決し、(?P<linchpin>(?P<tie>可否同数)のときは、(?P<decider>会長|委員長|議長)の決するところによる。))')

def read(s):
 lines=[x.start() for x in re.finditer('(?m)^.+$',s)];texts=[s[p:].split('\n',1)[0]for p in lines]
 hits=[(j,q,d)for j,t in enumerate(texts[:-1]) if (q:=Q.fullmatch(t)) and (d:=D.fullmatch(texts[j+1]))]
 if len(hits)!=1:return {'skip':'Need one adjacent pair with known syntax incl tiebreak'}
 j,q,d=hits[0];other='\n'.join(texts[:j]+texts[j+2:])
 if re.search('出席|決議|決し|採決|議決|関与|加わ|除斥|場合に限|過半|可否|かかわらず|かかはらず|同意|表決|読み替',other):return {'skip':'Other potentially interacting rule'}
 if d['dbody']!=(q['alias']or q['qbody']):return {'skip':'Different bodies or unresolved alias'}
 if (q['m']or q['n'])!=(d['m']or d['n']):return {'skip':'Different groups'}
 if limits[d['d']][2]==None:return {'skip':'Absolute decision not read'}
 items=[]
 def a(k,r,v=None,dec=False):
  obj=d if dec else q;p=lines[j+dec];lo,hi=obj.span(k);raw=s[p+lo:p+hi];assert raw==obj[k]
  items.append(dict(start=p+lo,end=p+hi,role=r,printed=raw,value=v or raw))
 a('quorum','quorum_clause');a('qbody','body')
 if q['alias']:a('alias','alias')
 a('actions','quorum_necessary_for','open_and_resolve' if '議決'in q['actions']else'open')
 which=q['m']or q['n'];group='members'+(' + relevant temporary members' if '臨時'in which else ' + relevant special members' if '特別'in which else '')
 a('m' if q['m']else'n','quorum_population',group)
 t=q['t']or q['r'];op,i,b=limits[t]
 a('t'if q['t']else'r','quorum_limit',f'{b} * present {op} {i} * entire_group' if b else f'present {op} {i}')
 a('decision','decision_clause',dec=True);a('dbody','decision_body',dec=True);a('present','decision_population','present '+group,True)
 o,i,b=limits[d['d']];a('d','ordinary_decision_limit',f'{b} * favor {o} {i} * present',True)
 a('linchpin','tie_clause',dec=True);a('tie','tie','favor = against',True);a('decider','decider_on_tie',dec=True)
 return {'read':items}
if __name__=='__main__':
 src=P('proofs/standard/ja-blind.jsonl').read_bytes();assert sha(src)=='555cc6caea2b0ca7d86719f1e0a3192ba9236d766656f0c3140e02970fe17fa5'
 out=[];tests=[]
 for line,z in enumerate(src.splitlines()):
  s=json.loads(z);r=read(s);out.append(dict(id=sha(s.encode()),index=line,**r))
  if 'read'not in r:continue
  def mutate(key,new,obs,expect):
   x=next(x for x in r['read']if x['role']==key);w=s[:x['start']]+new+s[x['end']:];assert s!=w
   got=read(w)
   if obs:assert next(x['value']for x in got['read']if x['role']==obs)==expect
   else:assert 'skip'in got
   tests.append((line,key,x['printed'],new,obs,expect))
  q=next(x for x in r['read']if x['role']=='quorum_limit')
  if q['printed']=='過半数':mutate('quorum_limit','半数以上','quorum_limit','2 * present >= 1 * entire_group')
  mutate('ordinary_decision_limit','三分の二以上','ordinary_decision_limit','3 * favor >= 2 * present');mutate('tie','可否不同数',None,None);mutate('decision_body','別の会',None,None);mutate('decision_population','投票者',None,None)
  if not '議事'in str(q):mutate('quorum_limit','三人以上','quorum_limit','present >= 3')
 result={'reader':sha(P(__file__).read_bytes()),'source':sha(src),'scope':'Single ordinary meeting in quoted pair; primary body only (not incorporation); total/present are counts of the stated group, not votes cast. No inference as to abstentions, regular chair vote, sufficiency of attendance, procedure elsewhere, commencement, or legal outcome. Decisions use ordinary threshold except express tie goes to named office.','rows':out,'tests':tests}
 print(len(out),[a['index'] for a in out if 'read'in a],collections.Counter(a.get('skip')for a in out),len(tests))
 dest=P(__file__).with_name('jaread.json');dest.write_text(json.dumps(result,ensure_ascii=False,indent=1))
