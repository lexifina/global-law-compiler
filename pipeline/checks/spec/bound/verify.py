"""Closed source profile. No ingress for supplied tuples, claims, helper facts or expected verdicts."""
from pathlib import Path
import datetime as dt, calendar, json, re, subprocess, collections, sys
from sources import H,need,PANEL,CURRENT
DATA='db5512aae35cb2708edcfdfd77eeef1d44de5d91a26401b23d9a166093481d3b'
LEAF='2b50fd00a11e484d3938d4983a9b4c61eaf05b5aa3dc127db62f09cad330a375'
OLD='08c8995e5ff9088456fc91457aa1a7fa4a7dd170d9c00c2f97298821439fdad8'
MOD={'seq':'Numbering','band':'Bounds','cal':'Calendar','week':'Week'}
EXPECT={'seq':'no adjacent duplicate or upward integer skip in this series',
 'band':'two neighbouring closed integer first columns exactly partition their hull',
 'cal':'valid Gregorian date in years 1..9999','week':'Monday-zero weekday agrees with valid Gregorian date'}
J=lambda x:json.dumps(x,separators=(',',':'),sort_keys=True,ensure_ascii=True)
D=lambda x:H(J(x).encode())
ID=lambda r:'u'+D(r)
comma=lambda x:','.join(map(str,x))
def pinned(f,sha):
 p=Path(f);need(not p.is_symlink() and p.is_file(),'missing or link');b=p.read_bytes();need(H(b)==sha,'hash '+str(f));return b

def guard(r):
 need(set(r)==set('issuer label mode path provision ref file spans'.split()),'new field')
 owner=r['issuer'];need(owner in {'proof-audit','UK-Lex','cfr'} and owner!='lawspec','shared/unknown author')
 need((owner,r['mode'],r['label'].split(' ')[0]) in {('proof-audit','cal','Article'),('proof-audit','band','Schedule'),('proof-audit','band','90.619'),('proof-audit','week','Section'),('cfr','seq','(a)'),('UK-Lex','seq','Schedule'),('UK-Lex','seq','headings'),('UK-Lex','week','Section'),('UK-Lex','cal','Section')},'origin')
 ss=r['spans'];last=-1
 for i,s in enumerate(ss):
  b=s['bytes'].encode('ascii');a=s['start'];z=s['end']
  need(a>=0 and a>=last and z-a==len(b)>0,'order/length')
  need(H(b)==s['sha'] and not re.search(rb'[\t:\r\n]',b),'unbound')
  if i and r['mode']=='band':need(last+1==a,'non-neighbours')
  last=z
 need(ss,'empty')

def load():
 rows=[json.loads(s) for s in pinned('data.jsonl',DATA).splitlines()];need(len(set(map(ID,rows)))==len(rows)==233,'registry')
 for r in rows:guard(r)
 return rows

def truth(mode,text,label):
 if mode=='seq':
  pattern={'headings':r'## Section (\d+)','(a)':r'\((\d+)\)','Schedule 401':r'(\d+)'}[label]
  matches=[re.fullmatch(pattern,t,re.ASCII) for t in text];need(len(matches)>=2 and all(matches),'label')
  xs=[int(m[1]) for m in matches];v=any(a==b or b>a+1 for a,b in zip(xs,xs[1:]))
 elif mode=='band':
  ms=[re.match(r'^(\d+)-(\d+) .+$',t,re.ASCII) for t in text];need(len(text)==2 and all(ms),'column')
  a,b,c,d=xs=[int(n) for m in ms for n in m.groups()];need(a<b and c<d and a<c,'width/order')
  # Given sorted starts and nonempty rows, a gap or overlap iff successor differs.
  v=b+1!=c
 else:
  need(len(text)==1,'one date');*w,d,m,y=text[0].split(' ')
  need(len(w)==int(mode=='week') and re.fullmatch('[12][0-9]{3}',y),'fields')
  a=re.fullmatch('([1-9][0-9]?)(st|nd|rd|th)?',d);need(a,'day');i=int(a[1])
  need(a[2] in (None,'th' if i in (11,12,13) else {1:'st',2:'nd',3:'rd'}.get(i%10,'th')),'ordinal')
  xs=[int(y),list(calendar.month_name).index(m),i]
  try:date=dt.date(*xs);v=False
  except ValueError:v=True
  if w:
   need(not v,'weekday on invalid date');xs.append(list(calendar.day_name).index(w[0]));v=date.weekday()!=xs[-1]
 return xs,v

def tokens(r):return [s['bytes'] for s in r['spans']]
def anchors(r):return [f"{s['start']}:{s['end']}:{r['label']}:{s['bytes']}" for s in r['spans']]
def fact(r):return truth(r['mode'],tokens(r),r['label'])
def frame(r):return '\t'.join([ID(r),r['mode'],r['provision'],r['file'],*anchors(r)])+'\n'
def assumptions(r):return f"edition={r['provision']}/held/{r['file']} day=unknown subject=numeric-fragment completeness=partial-unverified reading=printed savings=all-unchecked"
def bind(candidate,registry):
 guard(candidate);need(ID(candidate) in registry,'not a registered selection')
 return frame(candidate)

def call(exe,pin,payload,*args):
 pinned(exe,pin);q=subprocess.run([exe,*args],input=payload.encode('ascii'),capture_output=True,timeout=45)
 need(q.returncode==0 and not q.stderr,'execution');return q.stdout.decode('ascii')
def checkout(rows,out):
 lines=out.split('\n');need(lines[-2:]==[f'end {len(rows)}',''] and len(lines)==len(rows)+2,'completeness')
 for r,line in zip(rows,lines):
  xs,v=fact(r);cols=line.split('\t');need(cols==[ID(r),r['mode'],comma(xs),str(int(v)),assumptions(r)],'row: '+line)
 return lines[:-2]
def control(r,panel):
 if r['issuer']!='proof-audit':return
 i,h,j=r['ref'].split(':');i=int(i);ss=r['spans'];xs,v=fact(r)
 span=H('\n'.join(tokens(r)).encode());tag={'cal':5,'band':2,'week':11}[r['mode']]
 need(CURRENT[i]==j and panel[i]==[h,r['file'],ss[0]['start'],ss[-1]['end'],span,[tag,*xs],v],'outside control')

def prior(rows,mode):
 selected=[r for r in rows if r['mode']==mode]; inp='';exp=''
 for r in selected:
  key=ID(r);xs,v=fact(r);sha=r['file'];inp+=f'@ {sha}\n{key} {comma(xs)}\n'
  exp+=f'{key} {int(v)} {mode} edition=formal-bulk-v2/snapshot/{sha} day=unknown subject=extracted-facts completeness=copy-unverified reading=printed savings=all-unchecked\n'
 exp+=f'end {mode} {len(selected)}\n';s=call('../printed',OLD,inp,mode);need(s==exp,'bulk path '+mode)
 return H(s.encode())

def run(rows):
 registry=set(map(ID,load()));need([ID(r) for r in rows]==list(map(ID,load())),'wrong rows')
 panel={i:a for i,*a in json.loads(pinned('../panel.json',PANEL))}
 for r in rows:control(r,panel)
 inp=''.join(bind(r,registry) for r in rows);out=call('./leaf',LEAF,inp);lines=checkout(rows,out)
 Path('in.tsv').write_text(inp);Path('out.tsv').write_text(out)
 ledger=[];summary=dict(leaf=LEAF,bulk=OLD,stdin=H(inp.encode()),stdout=H(out.encode()),manifest=DATA,rows=len(rows))
 for m in MOD:
  sample=[r for r in rows if r['mode']==m];bits=collections.Counter(int(fact(r)[1]) for r in sample)
  n=len(set(r['provision'] for r in sample));k=len(set(tuple(fact(r)[0]) for r in sample))
  need((m not in ('week','cal') or min(n,k)>=100) and len(bits)==2,'coverage')
  summary[m]=dict(rows=len(sample),distinct_keys=n,distinct_tuples=k,flags=bits[1],clear=bits[0],bulk_stdout=prior(rows,m))
 for r,line in zip(rows,lines):
  m=r['mode'];xs,v=fact(r);l=MOD[m];name='Use.'+ID(r)
  ledger.append(dict(id=ID(r),application=name,uses=[l+'.sent',l+'.correct','Held.'+m],source=r,tuple_id=D([m,xs]),
    fields=xs,bit=int(v),expectation=EXPECT[m],assumptions=assumptions(r),stdout=line,leaf=LEAF,bulk=OLD))
 Path('usage.jsonl').write_text(''.join(J(t)+'\n' for t in ledger));Path('summary.json').write_text(J(summary)+'\n');print(J(summary))
if __name__=='__main__':
 need(not sys.argv[1:],'no input');run(load())
