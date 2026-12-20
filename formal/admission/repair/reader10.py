"""Unprompted date streams; only input is the staged corpus. No pointers to day/month/year/position."""
import json,re,datetime,hashlib
from pathlib import Path
MONTHS={
 'it':'gennaio febbraio marzo aprile maggio giugno luglio agosto settembre ottobre novembre dicembre',
 'es':'enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre',
 'hr':'siječnja veljače ožujka travnja svibnja lipnja srpnja kolovoza rujna listopada studenoga prosinca',
 'dk':'januar februar marts april maj juni juli august september oktober november december',
 'lu':'janvier février mars avril mai juin juillet août septembre octobre novembre décembre',
 'sk':'januára februára marca apríla mája júna júla augusta septembra októbra novembra decembra',
 'si':'januarja februarja marca aprila maja junija julija avgusta septembra oktobra novembra decembra',
 'hu':'január február március április május június július augusztus szeptember október november december'}

def letters(c):
 month=r'(?P<m>'+ '|'.join(MONTHS[c].split())+r'|\d{1,2})'
 day=r'(?P<d>\d{1,2})(?:er|º|°)?';yr=r'(?P<y>(?:19|20)\d{2})'
 gap=r'(?:[\s./-]+(?:de\s+)?)'
 return r'(?<!\d)' + gap.join([yr,month,day] if c=='hu'else[day,month,yr])+r'(?!\d)'

def extract(c,s):
 out=[]
 for hit in re.finditer(letters(c),s,re.I):
  month=hit['m'].lower()
  try:
   n=MONTHS[c].split().index(month)+1 if not month.isdecimal() else int(month)
   date=datetime.date(int(hit['y']),n,int(hit['d']))
  except ValueError:continue
  out.append(dict(value=str(date),whole=list(hit.span()),day=list(hit.span('d'))))
 return out

def eu(s):
 m,=re.finditer(r'"adopted":"(\d{4}-\d\d-(\d\d))"',s);date=datetime.date.fromisoformat(m[1]);return [dict(value=str(date),whole=list(m.span(1)),day=list(m.span(2)))]

def main():
 b=Path('source10.json').read_bytes();assert hashlib.sha256(b).hexdigest()=='9f489cfdbb95a161485b1bbd575c93b476cd1159f6382304a3895846e4c12514'
 data=json.loads(b);matches={k:extract(v['cc'],v['content'])for k,v in data['local'].items()}
 matches.update({k:eu(v['content'])for k,v in data['eu'].items()})
 print(json.dumps(matches,sort_keys=True))
if __name__=='__main__':main()
