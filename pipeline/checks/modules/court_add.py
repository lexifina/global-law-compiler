"""Supplements only: previously excluded inputs and two controls."""
""
import judicial as j
from judicial import re,sys,Path,json,sha,C,csv,gzip,time,os,subprocess,hashlib
j.policy=re.compile(j.policy.pattern.replace('EStG',r'\bEStG\b').replace('UStG',r'\bUStG\b').replace('KStG',r'\bKStG\b'),re.I)
allowed={'de-bgh-57bcc9fa8c7ed00a8e066681','de-bgh-9aa21df2f22b83d19e7dfc52'}
legal=re.compile(r'(?i)(?:gesetzgeber|\b[A-ZÄÖÜ][a-zA-Z]{1,9}G\b|Gesetzesbegründung|BT-Drucks|Verordnung|\bStPO\b|nach §|Vorschrift)')
exclude=re.compile(r'(?i)Tarifvertrag|Tarifvertragsparteien|Vertragsparteien|Betriebsvereinbarung|Revisionsbegründung|nach (?:seiner|ihrer) Auffassung|macht geltend|vorgetragen|Revisionskläger|behauptet|Berufung meint')
transfer=re.compile(r'(?i)übernommen|übernahme|übernahm|überführt|übertr[aä]|wortgleich|vorgänger|neufassung|überleitung|umstellung|entspricht §|verweis|bisherige Fassung')
statute=re.compile(r'(?i)statt (?:des|der|dem|den|die)|(?:gemeint|heißen|Begriff|Wortlaut|richtig)|irrtümlich|muss es')
def refined(k,t,a,b):
 window=t[max(0,a-520):b+520]
 if k not in ['nb-03','nb-06']:return True
 if not legal.search(window) or exclude.search(window):return False
 if k=='nb-03':return bool(j.expl.search(window) and statute.search(window) and len(set(i[0].casefold() for i in j.actor.finditer(window)))>=2)
 return bool(transfer.search(window) and j.loss.search(window) and not j.neg.search(window))

def align(x,k):
 s=x['source'];f=x['file'];pr=x['decision_id'];l=k[:2];url=x['official_url'];
 if x['language']!=l or j.banned.search(s+' '+url) or not re.fullmatch('[a-z0-9-]+[.](?:txt|xml|md)',f) or not f.startswith(pr):return False
 if l=='de':
  if pr in allowed:return 'CC0' in s and f.endswith('.txt')
  return s.startswith('Held federal legal information portal') and f.endswith('.md') and 'rechtsinformationen.bund.de/' in url
 if not f.endswith('.xml') or 'rechtspraak.nl/' not in url:return False
 return s.startswith('Rechtspraak original decision XML via Maastricht Rechtspraak OpenData Archive') or (k in ('nl-cbb','nl-crvb') and s.startswith('Rechtspraak Open Data; original decision XML;'))

def run(k):
 j.wait();d=j.paths.get(k,Path('lawcourt')/k);l=k[:2];index=d/'decisions.csv';sig=sha(index);counts=C();hits=C();prior=C();start=time.time()
 assert not any((q/'SEALED.md').exists() for q in (d,*d.parents))
 stem='court/'+k+'-additional'
 with gzip.open(stem+'.gz','wt') as dst:
  for x in csv.DictReader(index.open()):
   if not align(x,k):continue
   counts['eligible']+=1;pr=x['decision_id'];f=d/x['file'];assert not f.is_symlink()
   if counts['eligible']%1200==0:j.wait()
   try:b=f.read_bytes()
   except OSError:counts['missing']+=1;continue
   if not b.strip():counts['empty']+=1;continue
   if not j.fast[l].search(b):counts['clear']+=1;continue
   t=b.decode('utf8',errors='replace')
   if l=='nl':t=re.sub(r'<[^>]{1,2000}>',' ',t)
   t=' '.join(re.sub(r'(?<=\w)-[ \t]{0,4}\r?\n[ \t]{0,5}(?=[a-zäöü])','',t).split())
   if j.policy.search(t):counts['taxgate']+=1;continue
   counts['checked']+=1;seen=set()
   for tag,a,e,score,why in j.scan(t,l,l,pr,x['level']):
    assert 0<=a<e<=len(t)
    if tag in seen:continue
    prior[tag]+=1
    if not refined(tag,t,a,e):counts['challenge']+=1;continue
    left=max(0,a-190);w=t[left:e+190]
    if j.personal.search(w) or j.policy.search(w) or j.banned.search(w):counts['suppressed']+=1;continue
    hits[tag]+=1;seen.add(tag)
    print(json.dumps(dict(k=tag,a=a,b=e,words=t[a:e],score=score,why=why,cc=l,part='court',level=x['level'],lang=l,act=pr,prov=pr,url=x['official_url'],unit=k,evidence=w,position=a-left,title=k+' '+x['date']+' '+x['case_number'][:50],sha=hashlib.blake2s(t.encode(),digest_size=12).hexdigest()),ensure_ascii=False),file=dst)
 assert sig==sha(index)
 out=dict(corpus=k,counts=counts,hits=hits,candidates=prior,manifest=sig,seconds=round(time.time()-start,1),scanned=counts['checked']+counts['clear'],hashes={p:sha(p) for p in ['court_add.py','judicial.py','cross.py','text.py','refs.py']})
 Path(stem+'.json').write_text(json.dumps(out));print(k,counts,hits,prior,flush=True)
 if os.getenv('DEST'):
  j.wait();subprocess.run(['rsync','-at','--rsync-path=nice -n12 rsync',stem+'.gz',stem+'.json',os.environ['DEST']+'court/'],check=True)
if __name__=='__main__':
 for k in sys.argv[1:]:run(k)
