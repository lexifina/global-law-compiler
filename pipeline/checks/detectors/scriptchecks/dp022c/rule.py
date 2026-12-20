import re,datetime as dt
months='januari februari maart april mei juni juli augustus september oktober november december'.split()
date=r'(\d{1,2}) ('+'|'.join(months)+r') (\d{4})'
window=re.compile(r'\b'+date+r'(?: om \d{1,2}[.:]\d\d uur)? (?:tot(?: en met)?|t/m|–|-) '+date+r'\b',re.I)
nums='nul een twee drie vier vijf zes zeven acht negen tien elf twaalf dertien veertien vijftien zestien zeventien achttien negentien twintig'.split()
num=dict(zip(nums,range(len(nums))))
for i,key in enumerate('twintig dertig veertig vijftig zestig zeventig tachtig negentig'.split(),2):
 num[key]=i*10
 for j in range(1,10):num[nums[j]+('ën' if j in (2,3) else 'en')+key]=i*10+j
num.update({'honderd':100,'één':1})
n='(?:'+'|'.join(num)+')';u=r'(?:%|procent|jaar|jaren|weken|maanden|dagen|uren|uur|werkdagen)'
forms=[re.compile(x,re.I) for x in [rf'(?<![\w.,-])(\d{{1,3}})\s*({u})?\s*\(({n})(?: ({u}))?\)',rf'\b({n})(?: ({u}))?\s*\((\d{{1,3}})\s*({u})?\)']]
def detect(t):
 for m in window.finditer(t):
  d=lambda j:dt.date(int(m[j+2]),months.index(m[j+1].lower())+1,int(m[j]))
  try:a,b=d(1),d(4)
  except ValueError:yield 'invalid',m;continue
  yield ('reverse' if a>b else 'ordered'),m
 for i,f in enumerate(forms):
  for m in f.finditer(t):
   x,u,y,v=m.groups();w=re.match(r'\s*('+globals()['u']+r')',t[m.end():].lower())
   units=set('procent' if q=='%' else q for q in [u,v,w and w[1]] if q)
   if len(units)!=1:continue
   if i:x,y=y,x
   yield ('mismatch' if int(x)!=num[y.lower()] else 'agree'),m
def pilot(t):
 for k,m in detect(t):
  if k=='reverse' and ' tot en met ' in m[0].lower():yield m[0]
