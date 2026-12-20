from detector import num,N,ident,C,json,gzip,re
# Literal same-unit pairs only. Adjacent bounds identify a single interval.
unit={'jp':'歳|日|年|月|時間|分|秒|箇月','kr':'세|일|년|개월|시간|분|초','tw':'歲|日|年|月|小時|分鐘|秒|個月'}
lo={'jp':'以上','kr':'이상','tw':'以上'};hi={'jp':'以下|未満','kr':'이하|미만','tw':'以下|未滿'}
absent={'jp':'改正前|旧|経過|日現在|年金の額の改定|施行の際|従前','tw':'廢止前|修正前|施行前|當時','kr':'종전|개정 전|시행 전|시행 당시'}
# short names explicitly assigned to instruments or public bodies
alias={'jp':r'([一-龥ァ-ヶー・]{3,34}(?:法|庁|機構|協会|省|銀行|公社|規則|令))(?:（[^）]{1,45}号）)?（以下「([^」]{1,15})」という。?）','kr':r'「([^」]{3,80})」\(이하[“"]([^”"]{1,18})[”"](?:이)?라한다\)','tw':r'([一-龥]{3,34}(?:法|條例|辦法|規則|部|署|機構|銀行|局|中心))（以下(?:簡稱|稱)「?([一-龥]{1,12})」?）'}
head={'jp':r'次に掲げる(?:法律|政令|省令|規則)(?:等)?は、廃止する。','kr':r'다음 각 호의 (?:법률|대통령령|부령|총리령|규칙)(?:을|를|은|는) (?:각각 )?폐지한다\.','tw':r'下列(?:法律|法規|命令|條例|辦法)(?:同時|均予|均|應予)?廢止[：。]'}
item={'jp':rf'- {N}　(.{{3,85}}?)({ident})','kr':r'\d+\.\s*「?([가-힣 ㆍ]{3,90})」?','tw':rf'{N}、「?([一-龥]{{3,50}})」?[。；]?'}
def listed(c,t):
 for h in re.finditer(head[c],t):
  for l in t[h.end():].strip().splitlines():
   if not l.strip():continue
   m=re.fullmatch(item[c],l.strip())
   if not m:break
   if m[1]!='생략':yield re.sub(r'\s','',m[1]),m[2] if c=='jp' else ''
RART=rf'第{N}条(?:の{N})*'
def scan(rows):
 titles=C.defaultdict(set);cnt=C.Counter();rr=C.defaultdict(list);names=C.defaultdict(set);out=set();D=rf'({N}|\d+)'
 for c,a,i,t in rows:
  if not i:titles[c,re.sub(r'\s','',t)].add(a);continue
  cnt[c,'input']+=1
  for name,id in listed(c,t):rr[c,name].append((i,id));cnt[c,'listed']+=1
 for c,a,i,t in rows:
  if '#art:' not in i or re.search(absent[c],t):continue
  s=re.sub(r'\s','',t)
  for m in re.finditer(rf'(?<![\d一二三四五六七八九十百千.,．]){D}({unit[c]}){lo[c]}{D}\2({hi[c]})',t if c=='jp' else s):
   cnt[c,'intervals']+=1
   if int(num(m[1]))>int(num(m[3])) or (num(m[1])==num(m[3]) and m[4] not in ('以下','이하')):out.add((c,'range',i,i,m[0]))
  for m in re.finditer(alias[c],s):
   cnt[c,'aliases']+=1;v=m[1]
   if c=='tw':v=re.split('依據|依照|設立|設置|指定|行政院|由|設|依|為|及|或|向|於|之',v)[-1]
   if len(titles.get((c,v),()))!=1:continue
   names[c,a,m[2]].add((i,v));cnt[c,'bound']+=1
  for m in re.finditer(r'第(?:[一二三四五六七八九十百千]+|\d+)[条條]|」제\d+조',s):
   left=s[max(0,m.start()-155):m.start()]
   if c=='jp' or (c=='kr' and '「' not in left):continue
   if c=='kr':left=left.rsplit('「',1)[-1]
   for j in range(len(left)-2):
    if c=='kr' and j:break
    if j and not re.search('(?:依據|依照|依|適用|違反|準用|により|及び|又は|[、。はがにをと])$',left[:j]):continue
    key=c,left[j:];cnt[c,'links']+=1
    if key in titles or key not in rr:continue
    for other,id in rr[key]:
     if other.split('#')[0]!=a:out.add((c,'D1',i,other,('「' if c=='kr' else '')+key[1]+m[0]))
  if c=='jp':
   for m in re.finditer(ident,s):
    for j in range(max(0,m.start()-85),m.start()-2):
     key=c,s[j:m.start()]
     for other,id in rr.get(key,[]):
      art=re.match(RART,s[m.end():])
      if other.split('#')[0]!=a and id==m[0] and art:out.add((c,'D1',i,other,key[1]+id+art[0]))
 for (c,a,label),defs in names.items():
  for i,v in defs:
   for j,w in defs:
    if v<w:out.add((c,'alias',i,j,v+'|'+label+'|'+w))
 return sorted(out),cnt
if __name__=='__main__':
 f,x=scan([json.loads(l) for l in gzip.open('pool.gz')]);print(x,C.Counter(tuple(i[:2]) for i in f));json.dump(f,open('more.json','w'))
