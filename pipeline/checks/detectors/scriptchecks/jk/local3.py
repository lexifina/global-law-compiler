from release2 import *
def select(t,c,p):
 for k,i,j in [*hits(t,c,set()),*extra(t,c,set())]:
  w=t[i:j];d=second(k,c,w,t,p) if c=='kr' else release(k,c,w,t)
  if k=='date':d='date-check'
  if c=='jp' and k=='pair' and w=='「' and t[:i].endswith('以下') and re.match(r'「[ァ-ン一-龯]{2,18}という。[）)]',t[i:]):d='jk-alias'
  if c=='kr' and k=='spaced' and w=='이 조례는 이 조례는' and re.search(r'제1조\(목적\) $',t[:i]):d='jk-topic'
  if d:yield d,i,j
if __name__=='__main__':
 for bad,good,d,c in [('（以下「登録簿という。）','（以下「登録簿」という。）','jk-alias','jp'),('（以下「計画書という。）','（以下「計画書」とする。）','jk-alias','jp'),('제1조(목적) 이 조례는 이 조례는 학교','제1조(목적) 이 조례는 학교','jk-topic','kr'),('제1조(목적) 이 조례는 이 조례는 도로','제1조(목적) 이 조례는 이 조례에 따른 도로','jk-topic','kr'),('昭和62年2月29日','昭和63年2月29日','date-check','jp'),('令和五年二月二十九日','令和六年二月二十九日','date-check','jp'),('2009.2.29.','2008.2.29.','date-check','kr'),('2002년 9월 31일','2002년 9월 30일','date-check','kr')]:
  assert [x[0] for x in select(bad,c,'')]==[d] and not list(select(good,c,'')),d
 print('8 plants, 8 controls OK')
def emissions(t,c,p):
 for d,i,j in select(t,c,p):
  if d=='date-check':
   if c=='jp' and re.fullmatch(r'(?:昭和|平成|令和)\d{1,2}年2月29日',t[i:j]):
    y=int(t[i+2:j-6]);e=t[i:i+2]
    if not {'昭和':(2,63),'平成':(1,31),'令和':(2,8)}[e][0]<=y<={'昭和':63,'平成':31,'令和':8}[e]:continue
   elif c=='kr' and re.fullmatch(r'(?:19|20)\d\d\. *0?2\. *29\.',t[i:j]) and re.search(r'<개정 *$',t[:i]) and t[j:].startswith(('>',',')):pass
   else:continue
   d='jk-calendar'
  yield d,i,j
if __name__=='__main__':
 for c,t,flag in [('jp','昭和62年2月29日',1),('jp','平成32年2月29日',0),('jp','昭和63年2月29日',0),('jp','令和5年2月29日',1),('kr','<개정 2009.2.29.>',1),('kr','<개정 2011.2.29.,>',1),('kr','<개정 2012.2.29.>',0),('kr','2009.2.29.',0)]:assert len(list(emissions(t,c,'')))==flag
 print('4 bounded calendar plants, 4 controls OK')
