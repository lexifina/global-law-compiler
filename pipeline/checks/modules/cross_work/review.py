import collections as c, json,gzip,joint_guard as g,cross,pathlib as p
proof=dict(map(json.loads,gzip.open('cross_work/dateproof.gz')));a=c.Counter();b=c.Counter();d=c.defaultdict(list)
for x in map(json.loads,gzip.open('cross_work/cross.p2.jsonl.gz')):
 if x['cc']=='pt' and x['act'] not in proof:continue
 a[x['k']]+=1;r=g.reject(x)
 if r:b[x['k'],r]+=1;continue
 d[x['k']].append(x)
print(a,b)
json.dump(d,open('cross_work/filtered.json','w'),ensure_ascii=False)
for i in ('1996/96-25152','2008/e8-23200','2023/2023-22651'):
 s=p.Path('/data/lint/nat2/corpora/united-states-federal-register-law/federal-register/'+i+'.md').read_text(); title=s.splitlines()[0]; print(i,len(s),list(cross.scan(s,'en','secondary',i,i,cc='us',title=title,enabled={'na-07','na-09'})))
 for t in s.splitlines():
  if '1813' in t or '°' in t or 'minutes' in t or 'degree' in t or 'longitude' in t:print(t[:250])
