import re,unicodedata,datetime
DET='oth-jpjoin'; VERSION='20261219.1'
digits='元〇零一二三四五六七八九十0-9０-９'
r=re.compile(r'(昭和|平成|令和)(['+digits+']{1,3})年(['+digits+']{1,3})月(['+digits+']{1,3})日(?!間|分|目|[0-9０-９])')
collide=re.compile(r'(?<=[ぁ-ん一-龯])[。、，][。、，](?=[ぁ-ん一-龯])')
def num(x):
 x=unicodedata.normalize('NFKC',x).translate(str.maketrans('元〇零一二三四五六七八九','100123456789'))
 if x.count('十')==1:
  a,b=x.split('十');return int(a or 1)*10+int(b or 0) if len(a)<=1 and len(b)<=1 else None
 return int(x) if x.isdigit() else None
def detect(t):
 for m in r.finditer(t):
  y,mo,d=map(num,m.groups()[1:]);era=m[1]
  if not y or y>dict(昭和=64,平成=31,令和=20)[era] or mo is None or d is None:continue
  y+=dict(昭和=1925,平成=1988,令和=2018)[era]
  try:datetime.date(y,mo,d)
  except ValueError:
   if not re.search('[様式○□年月日]{3}|第[〇一二三四五六七八九十]+号中',t):yield m.start(),m[0],100
 for m in collide.finditer(t):
  a,b=m.span();s=t[a-14:b+14] if a>=14 else ''
  if len(s)==30 and re.fullmatch('[ぁ-んァ-ヶ一-龯。、，ー々]{30}',s) and '「' not in t and '」' not in t and not re.search('[。、，]{3}',s):yield a-14,s,90 if '。' in m[0] else 85
