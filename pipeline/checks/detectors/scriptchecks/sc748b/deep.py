from civil import *
import hashlib,collections,calendar,itertools
sha=lambda t:hashlib.sha256(t.encode()).hexdigest()
eng='('+'|'.join(calendar.month_name[1:])+')'
rep=re.compile(r'Directive (\d{2,4})/(\d+)/(?:EEC|EC|EU) is (?:hereby )?repealed (?:with effect )?from (\d+) '+eng+r' (\d{4})\b')
head=re.compile(r'^Directive (?:\(EU\) )?(\d{2,4})/(\d+)(?:/(?:EEC|EC|EU))? [^\d]{0,65}of (\d+) '+eng+r' (\d{4})\b')
ref=re.compile(r'(?i)\b(?:dyrektyw|směrnic|smernic)\w*\s+(?:(?:rady|parlamentu europejskiego i rady|evropského parlamentu a rady|európskeho parlamentu a rady|komisji|komise|komisie)\s+)?(?:č\.\s*)?(\d{2,4})/(\d+)/(?:EHS|ES|EU|EWG|WE|UE)\b')
hook=re.compile(r'(?i)(?:art\.|čl\.|článk\w*|załącznik\w*|příloh\w*|príloh\w*|podle|podľa|zgodnie z)\s*[^.;\n]{0,32}$')
acro=re.compile(r'\b([A-ZÁČĎÉĽŁŚŽŠŘÚŤŻ][^\W\d_]+(?: [^\W\d_]+){1,6})\s+\((?:(?:dále jen|ďalej len|zwan\w* dalej)\s+)?[„“"]?([A-Z]{3,9})[”"“]?\)')
def number(y,n):return str(int(y)+(1900 if len(y)==2 else 0))+'/'+str(int(n))
def witness(t,rule):
 for m in rule.finditer(t):
  y,n,d,b,a=m.groups();dt=datetime.date(int(a),list(calendar.month_name).index(b),int(d))
  if rule==rep and dt>=datetime.date(2026,12,19):continue
  yield number(y,n),str(dt),m.group()
def definitions(t):
 for m in acro.finditer(t):
  if m[2]!="EHS" and m[2]=="".join(x[0] for x in m[1].split()):yield m[2],m[1].lower()
def compare(t,l):
 for m in ref.finditer(t):
  key=number(*m.groups());s=t[max(0,m.start()-90):m.start()];suffix=t[m.end():m.end()+50]
  if hook.search(s) and not re.search('(?i)uchyl|zruš|zmienia|mění|mení|wdraż|dříve|původn',s):yield 'D1',key,None,m.group()
  z=re.match(r'\s+(?:z dnia|ze dne|z)\s+(\d{1,2})\.?\s+(\w+)\s+(\d{4})\b',suffix,re.I)
  if z and z[2].lower() in months[l].split():
   try:dt=datetime.date(int(z[3]),months[l].split().index(z[2].lower())+1,int(z[1]))
   except ValueError:continue
   yield 'date',key,str(dt),m.group()+z.group()
def collisions(names):
 for (a,i),(b,j) in itertools.combinations(names,2):
  if i!=j and not {x[:4] for x in a.split()}&{x[:4] for x in b.split()}:yield a,i,b,j
if __name__=='__main__':
 data=[];idx={'D1':{},'date':{}};stats=collections.Counter();defs=collections.defaultdict(set);hits=[];refs=[]
 for r in gzip.open('eu.gz'):
  u,a,i,t,url,h=json.loads(r)
  if u!='eu':data.append((u,a,i,t,url,h));continue
  kind='date' if i=='title' else 'D1'
  for key,dt,w in witness(t,head if kind=='date' else rep):
   if kind=='date' and not url.endswith('3'+key.split('/')[0]+'L'+key.split('/')[1].zfill(4)):continue
   idx[kind][key]=[dt,w,url,a,i,sha(t)]
 for u,a,i,t,url,h in data:
  for ab,name in definitions(t):defs[u,a,ab].add((name,i));stats[u,'definition']+=1
  for kind,key,dt,w in compare(t,'cs' if u=='cz' else u):
   stats[u,kind]+=1;target=idx[kind].get(key)
   if not target:continue
   stats[u,kind,'linked']+=1
   if dt!=target[0]:hits.append([kind,u,a,i,w,sha(t),url,target])
 for (u,a,ab),names in defs.items():
  for pair in collisions(sorted(names)):hits.append(['definition',u,a,ab,pair])
 print({k:len(v) for k,v in idx.items()},stats,collections.Counter(tuple(r[:2]) for r in hits));json.dump(hits,open('new.json','w'));json.dump(idx['D1'],open('repeal.json','w'))
