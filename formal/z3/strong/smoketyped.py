from typed import *
import sys

def tests():
 n=0
 def reject(fun,*args):
  nonlocal n
  try:fun(*args)
  except (KeyError,ValueError,TypeError):n+=1
  else:raise AssertionError(fun)
 t='§ 一 The board must seat 20 members for 2 years from election.'
 r=rule(t,origin='index',provision='test')
 def a(q):
  i=t.index(q);return dict(start=i,end=i+len(q),quote=q)
 subjects=[dict(role='who',value='board',**a('The board')),dict(role='mode',value='must',**a('must'))]
 q=dict(role='quantity',value=dict(value=20,unit='members',round='unstated'),parts={'/value':a('20'),'/unit':a('members'),'/round':a('20 members')},**a('20 members'))
 clock=dict(role='period',value=dict(duration=2,unit='years',start='election'),parts={'/duration':a('2 years'),'/unit':a('years'),'/start':a('election')},**a('2 years from election'))
 rows=subjects+[q,clock]
 x=read(r,rows,'a','literal');y=read(r,rows[::-1],'b','literal');assert len(agree(x,y))==4
 assert blind(r,lambda text: subjects,'a')['fields'][0]['value']=='board'
 for f in [q,clock,dict(role='when',value={'all':[dict(subject='size',cmp='>=',value='1',unit='member')]},**a('20 members'))]:reject(read,r,[f],'id')
 reject(read,r,rows,'a','tree');reject(blind,x,lambda _:subjects,'b');reject(agree,x,x);reject(agree,x,read(r,subjects,'b'))
 for z in [dict(q,quote='20 members '),dict(q,parts={}),dict(q,parts={**q['parts'],'/round':a('members')}),dict(q,parts={**q['parts'],'/unit':a('years')}),dict(q,value=dict(q['value'],round='assumed')),dict(q,end=0)]:reject(read,r,[z],'a','literal')
 for k,v in [('number','1/2'),('date','2024-02-29'),('band',dict(lower=dict(cmp='>',value='1/3'),upper=dict(cmp='<=',value=7),unit='day')),('when',{'all':[{'atom':'wet'},{'any':[dict(subject='height',cmp='<',value='1.5',unit='m')]}],'unless':[{'atom':'temporary'}]})]:form(k,v)
 for k,v in [('number','1/0'),('number',True),('number',0.5),('date','2023-02-29'),('mode','perhaps'),('when',{'unless':[]}),('when',{'all':[]}),('when',{'all':[{}]}),('when',{'all':[{'atom':'a'}],'any':[{'atom':'b'}]})]:reject(form,k,v)
 print('profile positives ok;',n,'negative tests')
 if '--boundary' not in sys.argv:return
 graph={'a':['text'],'b':['text'],'statement':['a','b'],'observed':['statement'],'reference':['text'],'expected':['reference'],'review':['observed','expected']}
 raw={'c':b'abc'+t.encode()};u,v=preflight(raw,'c',3,x,y,graph);assert len(u)==len(v)==10
 assert u[0]['start']==3+len('§ 一 '.encode())
 reject(preflight,raw,'c',2,x,y,graph);reject(preflight,raw,'c',3,x,y,dict(graph,b=['a']));reject(preflight,raw,'c',3,x,y,dict(graph,expected=['observed']))
 print('boundary toy byte anchors',len(u),'negative tests',n)
if __name__=='__main__':tests()
