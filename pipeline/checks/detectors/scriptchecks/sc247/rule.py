import datetime,re,collections,hashlib
H=lambda b:hashlib.sha256(b).hexdigest()
def refs(cc,t):
 if cc=='tr':
  for m in re.finditer(r'(?<![\d./])(\d\d?)[./](\d\d?)[./](\d{4}) tarihli ve (\d{5}) sayılı Resm[îi] Gazete',t):
   try:d=datetime.date(int(m[3]),int(m[2]),int(m[1]))
   except ValueError:continue
   if d.year>=1980:yield (cc,int(m[4])),d.isoformat(),m[0]
 elif cc=='ua':
  for m in re.finditer(r'ВВР\)?, (\d{4}), [N№] (\d{1,2}(?:[-–]\d{1,2})?), ст\. *(\d+)\b',t):
   yield (cc,int(m[1]),int(m[3])),m[2].replace('–','-'),m[0]
 elif cc=='rs':
  for m in re.finditer(r'Зако(?:на|ну|ном|н) (о [а-яА-Яјљњћђџ -]{6,90}) \([„”"]Службени гласник РС[„”"],? бр\. ((?:\d{1,3}/\d{2}(?:, | и )){2,}\d{1,3}/\d{2})\)',t):
   chain=re.split(', | и ',m[2]);yield (cc,m[1],chain[0],chain[-1],len(chain)),','.join(chain[1:-1]),m[0]
def outliers(by,n=5):
 if len(by)!=2:return
 for x,y in [tuple(by),tuple(reversed(by))]:
  if len(by[x])==1 and len(by[y])>=n and not by[x].keys()&by[y].keys():yield x,y
def anchor(doc,right,issue):
 if (doc.get('date'),doc.get('issue'),doc.get('edition'))!=(right,str(issue),'regular'):return
 url=doc.get('index_url','');header=doc.get('index_header','') or ''
 if not url.startswith('https://www.resmigazete.gov.tr/eskiler/') or right.replace('-','') not in url:return
 if not re.fullmatch('[0-9a-f]{64}',doc.get('index_sha256','')):return
 dt=datetime.date.fromisoformat(right);month='Ocak Şubat Mart Nisan Mayıs Haziran Temmuz Ağustos Eylül Ekim Kasım Aralık'.split()[dt.month-1]
 if re.search(rf'\b0?{dt.day} {month} {dt.year}\b.*\b{issue}\b',header):return header
