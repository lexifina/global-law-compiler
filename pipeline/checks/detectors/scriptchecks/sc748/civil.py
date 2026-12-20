import datetime,re,json,gzip,sys
months=dict(pl='stycznia lutego marca kwietnia maja czerwca lipca sierpnia września października listopada grudnia',cs='ledna února března dubna května června července srpna září října listopadu prosince',sk='januára februára marca apríla mája júna júla augusta septembra októbra novembra decembra')
days=dict(pl='poniedziałek wtorek środę|środa czwartek piątek sobotę|sobota niedzielę|niedziela',cs='pondělí úterý středu|středa čtvrtek pátek sobotu|sobota neděli|neděle',sk='pondelok utorok stredu|streda štvrtok piatok sobotu|sobota nedeľu|nedeľa')
patterns={};words={};dow={}
for l,s in days.items():
 dow[l]={w:i for i,g in enumerate(s.split()) for w in g.split('|')};wd='(?:'+'|'.join(dow[l])+')';mo='(?:'+'|'.join(months[l].split())+')'
 words[l]=[wd,r'(?:29|30|31)\.?\s*(?:'+('|'.join(months[l].split()[i] for i in [1,3,5,8,10]))+r'|0?[2469]|11)']
 patterns[l]=re.compile(r'(?<![\w./-])(?:('+wd+r'),?\s+(?:(?:dnia|dne|dňa)\s+)?)?(\d{1,2})(?:\.?\s+('+mo+r')\s+|\.\s*(\d{1,2})\.\s*)((?:19[5-9]|20[0-3])\d)\b(?:\s*\(('+wd+r')\))?',re.I)
def check(l,t):
 for m in patterns[l].finditer(t):
  w,d,b,n,y,e=m.groups();month=int(n) if n else months[l].split().index(b.lower())+1
  if not 0<int(d)<=31 or not 0<month<=12 or w and e:continue
  try:a=datetime.date(int(y),month,int(d))
  except ValueError:yield [*m.span(),'invalid'];continue
  if (w or e) and a.weekday()!=dow[l][(w or e).lower()]:yield [*m.span(),'weekday']
if __name__=='__main__':
 for r in gzip.open('b.gz'):
  u,h,a,i,t=json.loads(r);l='cs' if u[:2]=='cz' else u[:2]
  for x,y,k in check(l,t):print(json.dumps([u,h,a,i,x,y,k,t[x:y]],ensure_ascii=False))
