from local3 import *
import json,glob,gzip
# Explicit later paragraph, enumerated deleted item at target with same article identity.
def dead(t,p):
 if not re.fullmatch(r'.*#art:[0-9]+',p) or not t.startswith('제'+p.split(':')[-1]+'조('):return
 if re.search(r'생략|경과조치|종전|개정한다|적용례|부 *칙|다른 조례|이동|신설|[│┃]',t):return
 ps=list(re.finditer(r'(?m)(?:^ *|\) *)([①-⑳])',t))
 if [ord(x[1])-9311 for x in ps]!=list(range(1,len(ps)+1)) or len(ps)<2:return
 first=t[ps[0].end():ps[1].start()];ls=list(re.finditer(r'(?m)^ *(\d+)\.(?!\d)',first))
 if len(ls)<2 or [int(x[1]) for x in ls]!=list(range(1,len(ls)+1)):return
 for x in ls:
  if not re.match(r' *<삭제,? *20\d\d\. *\d{1,2}\. *\d{1,2}\. *> *(?:\n|$)',first[x.end():]):continue
  for m in re.finditer(r'(?m)(?:^④ |^② |^③ |다만, )(?P<w>제1항 *제'+x[1]+r'호)(?=의 경우|에 따라|에 해당)',t):
   if m.start()>ps[1].start()-1:yield 'jk-void',*m.span('w')
def run(t,c,p):
 yield from emissions(t,c,p)
 if c=='kr':yield from dead(t,p)
if __name__=='__main__':
 a='제2조(신고) ① 신고한다.\n1. 주소\n2.<삭제, 2024. 9. 30.>\n② 제1항제2호에 따라 정한다.';b=a.replace('② ','② 정한다. 다만, ').replace('제2호에 따라','제2호의 경우');p='z#art:2'
 for t in (a,b):
  assert len(list(dead(t,p)))==1
  for u,v in [('제2호','제1호'),('삭제','개정'),('①','②'),('② ','② 법 제2조 ' if t==a else '종전'),('2.<','3.<')]:assert not list(dead(t.replace(u,v),p))
 print('2 plants 10 controls')
 for f in sorted(glob.glob('*.kr-*.gz')):
  part,u,_=f.split('.');z=gzip.open(f,'rt');meta=json.loads(next(z))
  for a,p,t in map(json.loads,z):
   for d,i,j in dead(t,p):print(json.dumps([part,u,'kr',a,p,meta[a],d,i,j,t[i:j],t[i-12:j+12]],ensure_ascii=False))
