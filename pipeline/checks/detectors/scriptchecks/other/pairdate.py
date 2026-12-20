import regex as re,datetime as dt,functools
letters='אבגדהוזחטיכלמנסעפצקרשת';nums=dict(zip(letters,[*range(1,10),*range(10,100,10),100,200,300,400]))
def value(s):return sum(nums.get(c,0) for c in s)
def leap(y):return (7*y+1)%19<7
@functools.cache
def start(y):
 n=(235*y-234)//19
 days,parts=divmod(5604+13753*n,25920);d=1+29*n+days
 if parts>=19440 or d%7==2 and parts>=9924 and not leap(y) or d%7==1 and parts>=16789 and leap(y-1):d+=1
 return d+int(d%7 in (0,3,5))
base=dt.date(2023,9,16)
@functools.cache
def hm(y):
 length=start(y+1)-start(y)
 assert length in ([383,384,385] if leap(y) else [353,354,355])
 return dict([('תשרי',30),('חשון',30 if length%10==5 else 29),('כסלו',29 if length%10==3 else 30),('טבת',29),('שבט',30)]+([('אדר א',30),('אדר ב',29)] if leap(y) else [('אדר',29)])+list(zip('ניסן אייר סיון תמוז אב אלול'.split(),[30,29,30,29,30,29])))
def convert(y,m,d):
 if m not in hm(y):return None
 if not 1<=d<=hm(y)[m]:return 'invalid'
 day=start(y)-start(5784)+d-1
 for k,n in hm(y).items():
  if k==m:return base+dt.timedelta(days=day)
  day+=n
civil='ינואר פברואר מרס אפריל מאי יוני יולי אוגוסט ספטמבר אוקטובר נובמבר דצמבר'.split();civil+=['מרץ']
q=r'''[״"׳']?''';mo='|'.join(set(hm(5784))|set(hm(5785))|{'חשוון','מרחשוון','מרחשון','סיוון','כסליו','אדר ראשון','אדר שני'})
pattern=re.compile(r'(?<![א-ת])([א-ל]'+q+'[א-ט]?) ב('+mo+')'+q+' ה?'+q+'(תש(?:[יכלמנסעפצ]'+q+'[א-ט]|'+q+'[חטיכלמנסעפצ])) '+r'\((\d{1,2}) ב('+'|'.join(civil)+r') (19\d\d|20\d\d)\)')
def pairs(t):
 for m in pattern.finditer(t):
  d,mo,y,j,z,w=m.groups();mo=mo.replace('מרחש','חש').replace('וו','ו').replace('כסליו','כסלו').replace('ראשון','א').replace('שני','ב')
  if not re.fullmatch(r'[א-י]|י[א-דז-ט]|ט[וז]|כ[א-ט]?|ל',re.sub(q,'',d)):continue
  h=convert(5000+value(y),mo,value(d))
  if not isinstance(h,dt.date):continue
  try:g=dt.date(int(w),1+civil.index(z if z!='מרץ' else 'מרס'),int(j))
  except ValueError:continue
  yield m,h,g
def matches(t,l):
 if l=='he':
  for m,h,g in pairs(t):
   if abs((h-g).days)>1:yield m.span()
if __name__=='__main__':
 for s in ['א׳ בתשרי התשפ״ד (16 בספטמבר 2023)','ט״ו בניסן התשפ״ד (23 באפריל 2024)','י״ד באדר ב׳ התשפ״ד (24 במרס 2024)','א׳ בתשרי התשפ״ה (3 באוקטובר 2024)','ה׳ באייר התש״ח (14 במאי 1948)','א׳ בתשרי התשפ״ג (26 בספטמבר 2022)']:
  [(m,h,g)]=pairs(s);assert h==g,(s,h,g)
  assert not list(matches(s,'he')) and list(matches(s[:-5]+str(g.year+1)+')','he'))
 for day in ['16 באוקטובר','19 בספטמבר']:
  assert list(matches('א׳ בתשרי התשפ״ד ('+day+' 2023)','he'))
 for pre in ['א׳ בתשרי','ב׳ בתשרי','א׳ באדר','ל׳ באדר ב׳','י״ה בתשרי']:
  assert not list(matches(pre+' התשפ״ד (17 בספטמבר 2023)','he'))
 print('8 planted 11 controls')
