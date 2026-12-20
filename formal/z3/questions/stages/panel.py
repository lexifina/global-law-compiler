import json,re,hashlib,itertools
sha=lambda s:hashlib.sha256(s.encode()).hexdigest()
hits=re.compile(r'(?i)\b(?:days|weeks|months)\b')
rs=json.load(open('source')); rows=[]
for r in rs:
 t=r['text'];n=len(hits.findall(t));a=len(re.findall(r'(?i)\b(?:assent|assented|sign|signed|signature)\b',t));
 if not n:continue
 rows.append((min(a,n),sha(r['hash']+'sunlight7'),re.match('[a-z]+',r['id'])[0],r))
panel={}
for n,d,cc,r in sorted(rows,reverse=True):
 if cc not in panel:panel[cc]=r
cards=[];index=[];total=0
for _,_,cc,r in sorted(rows,reverse=True):
 if panel[cc]!=r or len(cards)>=17:continue
 t=r['text'];mid='T'+str(len(cards)+1);lst=list(hits.finditer(t));total+=len(lst)
 parts=[];i=0
 for j,m in enumerate(lst,1):parts+=[t[i:m.start()],f'[[{j}:{m[0]}]]'];i=m.end()
 parts.append(t[i:]);cards.append(mid+' ('+cc+')\n'+''.join(parts));index.append((mid,r['id'],len(lst)))
print(index,total,sum(map(len,cards)))
with open('cards','x') as f:f.write('\n\n'.join(cards)+'\n')
with open('index','x') as f:json.dump(index,f)
