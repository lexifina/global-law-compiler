import re,datetime
anchor=re.compile(r'(?:19|20)\d\d(?:[.년]|\d\d\d\d)')
rx=re.compile(r'(?<![0-9])((?:19|20|21)\d)(?:년 *(\d\d?)월 *(\d\d?)일|\. *(\d\d?)\. *(\d\d?)\.)')
def run(t,c,p):
 if c!='kr' or not re.search('#(?:art|buchik):',p):return
 for m in rx.finditer(t):
  s=t[max(0,m.start()-260):m.start()];e=t[m.end():m.end()+16]
  if not anchor.search(s) or re.search('단기|기원|정정|서기',s):continue
  if m[2] and not (re.search('개정규정은 +$',s) and e.startswith('부터 적용')):continue
  if m[4] and not (re.search('<개정 +$',s) and e.startswith('>')):continue
  try:datetime.date(2000,int(m[2] or m[4]),int(m[3] or m[5]))
  except ValueError:continue
  yield 'jk-shortyear',*m.span()
if __name__=='__main__':
 a='2003.6.5> 개정규정은 203년 5월 6일부터 적용';b='2009.2.3> 예 <개정 209. 1. 5.>'
 for t in [a,b,a.replace('203년','199년'),b.replace('209.','210.')]:assert len(list(run(t,'kr','#art:1')))==1
 for t in [a[10:],b[10:],a.replace('203년','2003년'),b.replace('209.','2009.'),a.replace('5월','15월'),b.replace('개정','공포'),a.replace('부터','까지'),b.replace('예','정정'),a.replace('개정규정','서기'),b[:-1]]:assert not list(run(t,'kr','#art:2')),t
 print('4 plants and 10 controls pass')
