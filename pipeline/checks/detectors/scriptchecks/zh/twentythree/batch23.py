import json,re,collections,hashlib,twentythree as se,sys
H=lambda s:hashlib.sha256(s.encode()).hexdigest();batch=collections.defaultdict(list);seen=set();bodies=set()
for (c,part,u,a,p,l,t,url,k,i,w,s,h),z in json.load(open('pool23')):
 if k!="glyph" or a in seen or "GL000214" in url or "C0150094" in url or re.search("改制前|保證金|費用|退費|經費|財務|補助|補貼|獎金",t+s):continue
 m1=[m for m in se.narrow(s) if m.end()==min(i,25)+1]
 if not m1:continue
 w=m1[0][0];i-=len(w)-1
 if not any(m.start()==m1[0].start() and m[0]==w for m in se.narrow(s)) or not re.match(r'https://[^/]+\.gov\.(?:tw|cn)/',url) or (c,a,p) in seen or h in bodies:continue
 j=m1[0].start();assert s[j:j+len(w)]==w
 det='zh-fraction'
 key='zh18:'+H('|'.join([det,c,a,p,w]));kind='Wording'
 why="Phonetic letter in Chinese fraction; distinguish a source transcription"
 batch[det].append(dict(cc=c,part=part,unit=u,act=a,prov=p,level=l,title=t,url=url,key=key,lang='zh',kind=kind,words=w,why=f'{why} at code point {i} (zero based)',first=None,checked=[],found_by=['script'],status='flag',evidence=H(w),also=[],detector=det,version='zh18.9',standard=json.load(open('stamp.json'))[next(iter(json.load(open('stamp.json'))))]['version']))
 seen.add(a);seen.add((c,a,p));bodies.add(h);print(c,z,s)
for det,rs in batch.items():
 print(det,len(rs));json.dump(sorted(rs,key=lambda r:r['key']),open('nd-'+det+'-01.json','w'),ensure_ascii=False)
