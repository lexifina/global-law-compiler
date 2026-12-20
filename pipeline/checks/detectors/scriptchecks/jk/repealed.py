from jp6 import hd,article,norm,re,A
# Restrict to a bare citation opening the article or a closed list of articles,
# or a local pay-table paragraph. No suffix inference or imported scope.
opening=re.compile(r'^(?:第[0-9]+条、){0,4}'+A+r'の規定(?:により|は、|については、)')
pay=re.compile(r'(?m)^2 +前項の給料表(?:\(以下「給料表」という。\))?は、'+A+'に規定する職員')
def run(t,c,p):
 if c!='jp' or not p.endswith('#text'):return
 s=re.split(r'(?m)^(?:#+ *)?[附付] *則',norm(t))[0];ls=list(hd.finditer(s));arts={}
 for i,m in enumerate(ls):
  try:a=article(m)
  except ValueError:return
  if a in arts or (arts and a<=max(arts)):return
  e=m.end();body=s[e:ls[i+1].start() if i+1<len(ls) else None];arts[a]=(e+len(body)-len(body.lstrip()),body.strip())
 if [i for i,j in arts if not j]!=list(range(1,1+sum(not j for i,j in arts))):return
 for b,(off,u) in arts.items():
  for pat in opening,pay:
   for m in pat.finditer(u):
    try:a=article(m)
    except ValueError:continue
    if a not in arts or a[1] or a==b or not re.match(r'^削除 *(?:$|\n)',arts[a][1]):continue
    if re.search('改正前|読み替|経過措置|従前|旧条例|旧規則',u[:m.end()+80]):continue
    yield 'jk-repealed',off+m.start(),off+m.end()
if __name__=='__main__':
 n=0
 for w in ['第２条の規定により','第一条、第２条の規定は、'.replace('一','1'),'第2条の規定については、','2 前項の給料表は、第2条に規定する職員','第二条の規定は、']:
  t='## 第1条\n　例\n## 第２条\n　削除\n## 第3条\n　'+w+'例';[(d,i,j)]=run(t,'jp','#text');assert t[i:j]==w
  for a,b in [('削除','削除する。'),('削除','現行'),('## 第２条','## 第4条'),('## 第3条','## 第1条'),('## 第3条','## 附則\n## 第3条'),(w,'他条例'+w),(w,w.replace('条の規定','条の2の規定').replace('条に規定','条の2に規定')),(w,w+'従前')]:
   assert not list(run(t.replace(a,b),'jp','#text'));n+=1
 print('5 plants',n,'controls')
