import gzip,json,re,collections,hashlib,datetime
H=lambda b:hashlib.sha256(b).hexdigest()
months='- januar februar marts april maj juni juli august september oktober november december'.split()
rx=re.compile(r'\b(bekendtgørelse|lovbekendtgørelse) nr\. *(\d+) af (\d{1,2})\. (\w+) (20\d\d)\b',re.I)
def dk(t):
 for m in rx.finditer(t):
  try:dt=datetime.date(int(m[5]),months.index(m[4].lower()),int(m[3]))
  except ValueError:continue
  yield m[0],f'bulk/lta/{m[5]}/{int(m[2])}',str(dt),'BEK' if m[1].lower()=='bekendtgørelse' else 'LBK'
def se(t):
 for m in re.finditer(r'\b(lagen|förordningen) \((\d{4}:\d+)\) om ([\w -]{5,120})[.;,]',t,re.I):
  yield m[0][:-1],m[2],re.sub(r'[ -]+','-',m[3].lower()).strip('-')
if __name__=='__main__':
 meta={(u,'bulk/'+a):(dt,k) for row in map(str.split,open('meta')) if len(row)==4 for u,a,dt,k in [row]};acts={};sv={};c=collections.Counter();cand=[]
 for line in gzip.open('data.gz'):
  z=json.loads(line);p,u,a,v,f,t,title,url,l,lang,dt,i,commit=z
  if not v:
   if i:sv[i]='/'.join(a.split('/')[:3])
   acts[a]=z;continue
  if u=='se':
   for w,n,b in se(t):
    if n not in sv:continue
    c['sv']+=1;slug=sv[n].split('/')[-1].split('-',2)[-1]
    if b.replace('-','') in slug.replace('-','') or set(b.split('-')) & set(slug.split('-')) or len(b)<12:continue
    c['sv suspect']+=1
    if c['sv suspect']<18:print(w,slug)
   continue
  for w,b,d,k in dk(t):
   if b not in acts or b==a:continue
   y=acts[b];r=meta.get((y[1],b));c['dk']+=1
   if not r or k!=r[1]:continue
   c['kind']+=1
   if d==r[0]:continue
   c['date']+=1
   if t.count(w)!=1:continue
   key='norddate:'+H((u+'|'+v+'|'+w).encode())[:32]
   cand.append(dict(key=key,unit=u,act=a,prov=v,file=f,ph=H(t.encode()),url=url,level=l,lang=lang,commit=commit,words=w,target=b,targetunit=y[1],targeturl=y[7],targetcommit=y[-1],date=r[0],cited=d))
 print(c,len(cand));json.dump(cand,open('frame.json','w'))
