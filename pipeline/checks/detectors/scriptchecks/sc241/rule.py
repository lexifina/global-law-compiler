import re,datetime,json,gzip,collections,hashlib
nums={'eu':'one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty','lv':'viens divi trīs četri pieci seši septiņi astoņi deviņi desmit vienpadsmit divpadsmit trīspadsmit četrpadsmit piecpadsmit sešpadsmit septiņpadsmit astoņpadsmit deviņpadsmit divdesmit','lt':'vienas du trys keturi penki šeši septyni aštuoni devyni dešimt vienuolika dvylika trylika keturiolika penkiolika šešiolika septyniolika aštuoniolika devyniolika dvidešimt'}
lex={c:{w:i for i,w in enumerate(s.split(),1)} for c,s in nums.items()}
for c,s in [('lv','viena divas trīs četras piecas sešas septiņas astoņas deviņas'),('lt','viena dvi trys keturios penkios šešios septynios aštuonios devynios')]:lex[c].update({w:i for i,w in enumerate(s.split(),1)})
def double(c,t):
 for m in re.finditer(r'(?<![\w.,‐‑–—/-])(\d{1,3}|[^\W\d_]+)\s*\((\d{1,3}|[^\W\d_]+)\)',t):
  a,b=m[1].lower(),m[2].lower()
  if b.isdigit():a,b=b,a
  if a.isdigit() and b in lex[c] and not re.search(r'(?:ty|desmit|dešimt|hundred)\s+$',t[:m.start()],re.I):yield m[0],int(a),lex[c][b]
ref=re.compile(r'\b(?:Regulation \((?:EU|EC|EEC)\) (?:No )?\d+/\d+|Directive \d+/\d+/(?:EU|EC|EEC)) of (\d{1,2} [A-Z][a-z]+ \d{4})\b')
def refs(t):
 for m in ref.finditer(t):
  try:date=datetime.datetime.strptime(m[1],'%d %B %Y').date()
  except ValueError:continue
  yield m[0].split(' of ')[0],date.isoformat(),m[0]
def detect(rows):
 acts={};targets=collections.defaultdict(list);stats=collections.Counter();out=[]
 for row in rows:
  c,a,p,h,t,*rest=row
  if not rest:
   acts[c,a]=(p,h,t)
   if c=='eu':
    for id,y,w in refs(p):
     if p.index(w)<60 and y==t:targets[id].append((a,y,w))
   continue
  for w,n,m in double(c,t):
   stats[c,'double',n==m]+=1
   if n!=m:out.append((c,a,p,w,n,m))
  if c!='eu':continue
  stats['signature']+='Done at' in t
  for id,y,w in refs(t):
   stats['refs',len(targets[id])]+=1
   if len(targets[id])!=1:continue
   b,z,v=targets[id][0]
   if y!=z and a!=b:out.append((c,a,p,w,b,v))
 return stats,out
if __name__=='__main__':
 stats,out=detect(map(json.loads,gzip.open('data.gz')));print(stats,len(out));print(collections.Counter(x[0] for x in out));json.dump(out,open('out.json','w'))
