from ar_bind import *
import copy

def test():
 original=load(); seen=list(sites(*original));tests=[]
 def one(tag,i,text,expected):
  p=copy.deepcopy(original); p[i]['text']=text
  try:out=list(sites(*p));ans='accept'
  except ValueError as e:ans='reject';out=[]
  check(ans==expected,'miss '+tag)
  if ans=='accept':
   check([x[:3]for x in seen]==[x[:3]for x in out],'content')
   for k,_,s,l,r in out:check(p[k]['text'][l:r]==s,'range')
  tests.append(dict(tag=tag,index=i,mutation=sha(text.encode()),predicted=expected,actual=ans,intervals=[[l,r] for k,_,s,l,r in out if k==i]))
 for j,(i,role,s,l,r)in enumerate(seen):
  t=original[i]['text'];one('delete#'+str(j),i,t[:l]+t[r:],'reject');one('insert#'+str(j),i,t[:r]+s+t[r:],'reject')
  one('prefix#'+str(j),i,' '*(j+1)+t,'accept');one('suffix#'+str(j),i,t+'\n'*(j+1),'accept')
 for i,x,y in [(0,'dos terceras','tres quintas'),(1,'absoluta','simple'),(1,'los presentes','los votos'),(1,'Si no','Si'),(1,'dos personas','tres personas'),(1,'mayor número','menor número'),(0,'cada Cámara','una Cámara'),(1,'empate, se','duda, se'),(1,'nominal','secreto'),(1,'una sola','otra')]:
  a=original[i]['text'];one(x+'->'+y,i,a.replace(x,y,1),'reject')
 check(len({(t['index'],t['mutation'])for t in tests})==len(tests),'repeat');return tests
if __name__=='__main__':
 tests=test();print(len(tests),sum(t['actual']=='accept'for t in tests));pathlib.Path('ar-attacks.new').write_text(json.dumps(tests,ensure_ascii=False))
