"""Second calculation on the full words, not on extracted endpoint values or flags."""
import datetime as dt, re, hashlib, json, sys, csv
from pathlib import Path

def need(ok,k):
 if not ok:raise ValueError(k)
def check():
 src=Path('Extract.lean').read_text()
 spans={k:(la,v) for k,la,v in re.findall(r'def (\w+) : Span := ⟨"([^"]+)", \d+, \d+, "([^"]+)"⟩',src)}
 need(len(spans)==14,'spans')
 edition='/'.join(re.search('def edition : Edition := ⟨"([^"]+)","([^"]+)","([^"]+)"⟩',src).groups())
 def day(s):
  return dt.datetime.strptime(s.split('th ')[0]+' '+s.split('th ')[1],'%d %B %Y').date()
 onset=day(spans['intro'][1].split('shall come into force on ')[1].removesuffix('.'))
 def pair(k):
  text=spans[k][1];need(text.startswith(spans[k][0]+' means '),'heading')
  a,b=re.findall(r'\w+ [0-9]+th [A-Z]\w+ [0-9]{4}',text.split('. However,')[0]);return a,b
 a,b=pair('first');c,d=pair('second');expect=[]
 for reading,finish in [('printed',d),('proposal:reuse-first-close',b)]:
  asm=f'edition={edition} day={onset} subject=nominal-dates completeness=selections-unverified reading={reading} savings=all-unchecked-incl-extensions-7-8'
  for key,u,v in [('first',a,b),('second',c,finish)]:
   x,y=[day(t.split(' ',1)[1]) for t in [u,v]]
   bad=y<x,x.strftime('%A')!=u.split()[0],y.strftime('%A')!=v.split()[0]
   bits=' '.join(f'{k}={str(value).lower()}' for k,value in zip(['beforeStart','wrongStartName','wrongEndName','deviation'],[*bad,any(bad)]))
   expect.append('\t'.join([spans['sec2'][0]+' '+spans[key][0],u,v,bits,asm]))
 need(Path('out.tsv').read_bytes()==('\n'.join([*expect,'end 4',''])).encode(),'run')
 print('4 rows: nominal first and second, printed then proposal, match datetime, headings and assumptions')

def count():
 def lines(f):return Path(f).read_text().splitlines()
 x,p,r=[len(lines(f)) for f in ['Extract.lean','Periods.lean','../bound/ReadPage.lean']]
 claims=[s for s in lines('PeriodTheorems.lean') if s.startswith('theorem ')]
 need(len(claims)==8 and all(' := by' in s for s in claims),'statement changed')
 # Include full local bulk definition closure, with 8 statements, not only the weekday fragment.
 n=sum(len(lines('../'+name+'.lean')) for name in 'Bounds Calendar Cells Civil Main Numbering Packets Page Sequence Week'.split())+8
 need((n,r,x,p)==(242,95,20,70),'counts')
 extra=sum(len(lines(f)) for f in 'extract.py check.py link run PeriodReview.lean'.split())
 return 'item,physical lines\n'+''.join(f'{k},{i}\n' for k,i in [('shared rules and eight statements',n),('whole word reader',r),('source spans',x),('two readings',p),('statements including controls',len(claims)),('union',n+r+x+p+len(claims)),('separate source comparison review and build',extra)])
if __name__=='__main__':
 if sys.argv[1:]==['--table']:sys.stdout.write(count())
 else:
  need(not sys.argv[1:] and Path('lines.csv').read_text()==count(),'reading budget');check()
