from extra import *
def second(k,c,w,t,p):
 if c!='kr':return
 if k=='spaced' and re.fullmatch(r'([가-힣]{1,10}할 수 있는) \1',w):return 'jk-spaced'
 if k=='pair' and not re.search(r'#art:\d+(?:-\d+)?$',p):return
 return release(k,c,w,t)
if __name__=='__main__':
 for b,g in [('저장할 수 있는 저장할 수 있는','저장할 수 있는'),('처리할 수 있는 처리할 수 있는','처리할 수 있는 처리할 수 없는')]:
  def f(t):return [second(k,'kr',t[i:j],t,'') for k,i,j in extra(t,'kr',set())]
  assert f(b)==['jk-spaced'] and not f(g)
 print('release spaced 2/2; controls clear 2/2')
