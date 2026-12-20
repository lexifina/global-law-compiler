"""DEV only: do unresolved index spans even look like printed heads? Run from alias8. No text output."""
import re,json,gzip,runpy,hashlib,sys,time,unicodedata
from pathlib import Path
from collections import Counter,defaultdict
clock=time.process_time();D=runpy.run_path('detect');D['ready']()
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
form=r'第[ \t　]*([1-9][0-9]{0,4})[ \t　]*条(?![のノ])'
article=re.compile(form);head=re.compile(r'(?m)^[ \t　]*'+form+r'(?=[ \t　\r\n])')
digit=str.maketrans('０１２３４５６７８９','0123456789')
def shape(t):return t.translate(digit)
assert [(m[1],m.start()) for m in head.finditer(shape('第２条　\n 第1条の2　\n第３条第４項\n第六条　'))]==[('2',0)]
assert not head.search('本文第5条　');assert article.fullmatch(shape('第２条'))
rows=[]
for key in sys.argv[1:]:
 b,u=key.split(':');x,=[x for x in json.load(open('../plans/'+b+'.json')) if x['unit']==u and x['cc']=='jp' and x['part']=='local'];D['ready']()
 base=Path('../broad/results')/b/'local'/u;d=json.load(open(base/'done.json'));assert d['version']=='f7c412d75b1cc1ce741efd8775a6' and x['sig']==d['sig']
 p=Path('../data')/x['path'];D['safe'](p);assert D['sig'](p)==x['sig'];act=D['acts'](p,x);table={};acts=set();count=Counter()
 for ids,aa,t,extra in D['batches'](p,act,x):
  D['ready']()
  for i,a,txt in zip(ids,aa,t.to_pylist()):
   k,l,q,_=act[a]
   if q!='ok' or not txt or len(txt)>1500000:continue
   fp=hashlib.blake2b(('\0'.join(['jp',k,l,a,i or '',txt])).encode(),digest_size=16).hexdigest();assert fp not in table and a not in acts;acts.add(a);table[fp]=shape(txt)
 assert len(table)==d['formal']['facts']['provision'] and D['sig'](p)==x['sig'];count['rows']=len(table)
 data=defaultdict(dict)
 with gzip.open(base/'facts.gz') as g:
  for line in g:
   if line[36:39]!=b'"C"':continue
   fp,_,i,a,b,r,w,same,rem,gr=json.loads(line);assert fp in table and 0<=a<b<=len(table[fp]);z=data[fp];z[a,b]=None if (a,b) in z else (r,w,same,rem,i)
 for fp,t in table.items():
  labels=defaultdict(list)
  for m in head.finditer(t):labels[m[1]].append(m.span())
  count['rows_with_heads']+=bool(labels);count['heads']+=sum(map(len,labels.values()));count['distinct_heads']+=len(labels)
  found=False
  for (a,b),v in data[fp].items():
   if not a or not v:continue
   r,w,same,rem,i=v
   if w==i or (w and r in ('self','resolved')) or rem or not same:continue
   count['unresolved']+=1
   if '条' in t[a:b]:count['contains_char']+=1
   m=article.fullmatch(t,a,b)
   if not m or t[b:b+1] in ('の','ノ'):continue
   count['exact_simple']+=1;ls=labels.get(m[1],[])
   if not ls:count['no_head']+=1
   elif any(a<y and x<b for x,y in ls):count['in_heading']+=1
   elif len(ls)>1:count['multiple']+=1
   else:count['one_separate']+=1;found=True
  count['rows_with_one_separate']+=found
 assert count['exact_simple']==sum(count[k] for k in ('one_separate','multiple','no_head','in_heading'))
 rows.append([key,x['sig'],sha(base/'done.json'),count])
print(json.dumps(dict(rows=rows,code=sha(Path(__file__)),cpu=time.process_time()-clock,scope='Selected high-volume units. Literal decimal article surfaces only. Unique separate line-head occurrence is not identity or proof of reference. No alerts, no recall credit.'),sort_keys=True))
