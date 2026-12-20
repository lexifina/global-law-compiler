from detector import *
def items(rows):
 d={};titles=C.defaultdict(set);cnt=C.Counter();out=[]
 for c,a,i,t in rows:
  if c!='kr':continue
  if not i:titles[re.sub(r'\s','',t)].add(a);continue
  if not re.match(R[c],t) or '삭제' not in t:continue
  for z in re.finditer(r'(?m)^([0-9]+)\. *삭제 *<[. 0-9]+> *$',t):
   ns=re.findall('['+circ+']',t[:z.start()]);p=str(circ.index(ns[-1])+1) if ns else ''
   if t.count(z[0])!=1:continue
   d[a,i.split('#art:')[-1],p,z[1]]=i,z[0].strip();cnt['deleted']+=1
 for c,a,i,t in rows:
  if c!='kr' or not i or re.search('종전|개정 전|시행 당시|시행 전|기존의|폐지|구법',t):continue
  for m in re.finditer(R[c]+r'(?:제(\d+)항)?제(\d+)호(?!의\d)',t):
   n=m[1]+(m[2] or '').replace('의','-');k=m[3] or '';v=m[4];l=t[:m.start()].rstrip();name=re.search('「([^「」]+)」$',l);f='external' if name else 'internal'
   if name:
    q=titles.get(re.sub(r'\s','',name[1]),());w=t[name.start():m.end()]
    if len(q)!=1 or a in q:continue
    b=next(iter(q))
   else:
    b=a;w=m[0];cl=re.split(r'\. |[①-⑳\n]',l)[-1]
    if re.search('법|영|령|규칙|규정」|」|같은|지침|기준|협약|조례|조약|고시|세칙|부터|내지|준용',cl):continue
    if not re.search(r'(?:^|[은는이가을를의여서면한에고로와과도다)])$',cl):continue
   cnt[f]+=1;target=d.get((b,n,k,v))
   if target and target[0]!=i and name:out.append([c,f,i,target[0],w,target[1]])
 return sorted(out),cnt
if __name__=='__main__':
 rows=[json.loads(l) for l in gzip.open('pool.gz')];h,c=scan(rows);f,x=items(rows);print(c,len(h),x,len(f));json.dump(h+f,open('hits.json','w'))
