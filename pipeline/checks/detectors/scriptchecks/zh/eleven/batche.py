import json,re,collections,hashlib,edge as se,sys
H=lambda s:hashlib.sha256(s.encode()).hexdigest();batch=collections.defaultdict(list);seen=set();bodies=set()
for (c,part,u,a,p,l,t,url,k,i,w,s,h),z in json.load(open('poole')):
 if not re.match(r'https://[^/]+\.gov\.(?:tw|cn)/',url) or (c,a,p) in seen or h in bodies:continue
 j=min(i,25);assert s[j:j+len(w)]==w
 det='zh-edge'
 key='zh18:'+H('|'.join([det,c,a,p,w]));kind='Repeated word'
 why='Adjacent Chinese phrase repeated across a compound boundary' if len(w)==6 else 'Consecutive Chinese list entries repeat both heading and complete text across line wraps'
 batch[det].append(dict(cc=c,part=part,unit=u,act=a,prov=p,level=l,title=t,url=url,key=key,lang='zh',kind=kind,words=w,why=f'{why} at code point {i} (zero based)',first=None,checked=[],found_by=['script'],status='flag',evidence=H(w),also=[],detector=det,version='zh18.5',standard=json.load(open('stamp.json'))[next(iter(json.load(open('stamp.json'))))]['version']))
 seen.add((c,a,p));bodies.add(h);print(c,z,s)
for det,rs in batch.items():
 print(det,len(rs));json.dump(sorted(rs,key=lambda r:r['key']),open('nd-'+det+'-01.json','w'),ensure_ascii=False)
