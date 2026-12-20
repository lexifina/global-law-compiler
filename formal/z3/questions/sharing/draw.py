"""Usage bash kpy sharing/draw.py dev|test from formal. Original index text (not page image)."""
import sys,hashlib,re,json,time,pathlib,collections
sys.path.insert(0,'.')
from sharing.pre import *
sha=lambda s:hashlib.sha256(s.encode()).hexdigest()
S=pathlib.Path('sharing')
DEV='sg ke za mt ng'.split(); TEST='my ug bd pk lk gh zw bw tz zm'.split()
filepat=r'(?:^|/|-)constitut|(?:^|/|-)elect(?:ions?|oral|ors)\b'
black=r'(?i)amend|subsidiary|proposed|as-passed|as-made|review|interim|commission|authorities'
# select one clearly bounded age token per provision. Outside age questions and multiple thresholds welcome.
num=r'(?:\d{2}|sixteen|seventeen|eighteen|nineteen|twenty|thirty|forty|fifty|sixty|seventy|eighty)(?:[ -](?:one|two|three|four|five|six|seven|eight|nine))?'
pat=re.compile(r'(?i)\b(?:age of\s+('+num+r')\b|('+num+r')\s+years?\s+(?:of\s+age|old|or\s+(?:above|over))\b)')
# avoid side sources, individualized records, schedules, named persons; restrict to public legal rules
skip=r'(?i)\b(?:mr|mrs|ms|dr|miss|drs|messrs|sir|prof|hon|offence of|deceased|née|v\.|house no|convicted on|formerly known|schedule of|frontage)\b|[A-Z]\.[A-Z]\.'
priority=r'(?i)\b(?:elect(?:ion|ed|ions|oral|or|ors)|vot(?:e|er|ers|es|ing)|nominat(?:e|ed|ion)|candidat(?:e|es|ure)|senat(?:or|e))\b'
def fetch(cc):
 rows=[]
 for a,i,f,t in candidates(cc):
  if not (re.search(filepat,a) and not re.search(black,a) and re.search('(?:#sec:|#art:|#s:|#section:|#article:)',i)) or len(t)>7000:continue
  for m in pat.finditer(t):
   l,r=m.span(1 if m[1] else 2);s=max(0,l-575);e=min(len(t),r+290);u=t[s:e];
   if re.search(skip,u):continue
   rows.append(dict(cc=cc,act=a,prov=i,file=f,text=u,chars=[s,e],bytes=[len(t[:s].encode()),len(t[:e].encode())],hash=sha(t),local=sha(u),focus=[l-s,r-s],age=t[l:r],elect=bool(re.search(priority,u)),rank=sha('panel61:'+cc+i+'#'+str(l))))
 return rows

def pick(cc,n):
 rows=fetch(cc);seen=set();out=[]
 for d in sorted(rows,key=lambda d:(not d['elect'],d['rank'])):
  k=d['file']
  if k in seen:continue
  seen.add(k);out.append(d)
  if len(out)>=n:break
 for d in out:
  p=c.execute(f"select text,text_sha256 from '../../index/{cc}/provisions.parquet' where prov_id=? and file=?",[d['prov'],d['file']]).fetchall()
  assert len(p)==1 and d['hash']==p[0][1]==sha(p[0][0]);l,r=d['bytes'];assert p[0][0].encode()[l:r].decode()==d['text']
 print(cc,len(rows),len(out),sum(d['elect'] for d in out));return out

def once(path,s):
 with open(S/path,'x') as f:f.write(s+'\n')
 print(path,len(s),sha(s+'\n'))

def cards(xs):
 ans=[]
 for d in xs:
  l,r=d['focus'];t=d['text'];u=t[:l]+'[['+t[l:r]+']]'+t[r:];ans.append(d['id']+' ('+d['cc']+') '+('…' if d['chars'][0] else '')+u+' […]')
 return '\n\n'.join(ans)
if __name__=='__main__':
 t=time.process_time(); mode=sys.argv[1];assert mode in ['dev','test'];ccs=DEV if mode=='dev' else TEST
 xs=sorted((d for x in ccs for d in pick(x,7)),key=lambda d:d['rank']);
 for j,d in enumerate(xs):d['id']=mode[0].upper()+str(j+1)
 once(mode+'.json',json.dumps(xs,ensure_ascii=False));once(mode+'.txt',cards(xs));print(len(xs),round(time.process_time()-t,5))
