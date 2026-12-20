"""Joint court pilot. No full decisions retained. Positions in whitespace-joined text (XML markup removed)."""
from pathlib import Path
import csv,re,gzip,collections,hashlib,sys,time,os,json,importlib,subprocess
C=collections.Counter
paths={k:Path('..')/('glc-f-courts' if k in ('nl-rvs','de-bgh') else 'glc-p6-courts')/'corpora'/k for k in ['de-bgh','de-bverwg','nl-hr','nl-rvs']}
paths.update({k:Path('lawcourt')/k for k in ['de-bag','de-bverfg']})
scopes={'refs':{'nb-02'},'cross':{'nb-04','nb-05'},'text':{'nb-03','nb-06'}}
modules={k:importlib.import_module(k) for k in scopes}
meta={k:modules[f].CHECKS[k] for f in scopes for k in scopes[f]}
# Read the bytes only for held, permitted, public decisions. Recheck the source on each row.
policy=re.compile('steuerrecht|steuerbescheid|einkommensteuer|UStG|EStG|Abgabenordnung|Zollrecht|Verbrauchsteuer|KStG|Umsatzsteuer|StGB.{0,15}Steuer|Steuerhinterziehung|belasting|belastingschuld|fiscale|inkomstenbelasting|belastingrecht|naheffing|douane',re.I)
personal=re.compile(r'(?i:\b(?:frau|herrn?|eheleute|geboren|wohnhaft|familie|kläger|angeklagte|verdachte|veroordeelde|eiser|verweerder|mevrouw|de heer|wonende|geboren|geadresseerde|betrokkene|dr\.|mr\.)\b)|\b[A-ZÄÖÜ]\.(?:[;,\s]|$)|\[[a-z]|@|https?://|[A-Za-z]+str(?:aße|\.)')
banned=re.compile(r'austlii|lii\.|bcn\.cl|leychile|ris\.bka|coe[-]ecthr',re.I)
# Cheap superset of the admission gates before normalisation; German rendered PDFs wrap lines.
gate={k:re.compile(v['gate']) for k,v in meta.items()}
fast={'de':re.compile(rb'(?i)redaktion|ersatzberecht|luftfahrzeuge|beschlossene|planwidrig|versehentlich'), 'nl':re.compile(rb'(?i)abusievelijk')}
# Additional court-only signals for the text family. Restrict to adjudication about a statute.
expl=re.compile(r'(?i)(?:Redaktionsversehen|redaktionelle[ns]?[rm]? Versehen|gesetzgeberische[rs]? Versehen|offen[bs][a-z]{1,10} Versehen)')
copy=re.compile(r'(?i)übernomm|übernahm|überführt|übertr[aä]|wortgleich|vorgänger|neufassung|überleitung|umstellung|Neuregelung|entspricht §')
loss=re.compile(r'(?i)entfall|entfiel|nicht mehr|ausgelassen|übersehen|fehlt|fehlende|unterblieb|gestrichen|Streichung|weggelassen|Berichtigung|Auslassung|Fehlen')
actor=re.compile(r'(?i)Ersatz(?:berechtigt|verpflichtet)|Gläubiger|Schuldner|Arbeitnehmer|Arbeitgeber|Vermieter|Mieter|Luftverkehrsunternehmen|Käufer|Verkäufer|Anspruchsberechtigt|Unterhaltspflichtig')
word=re.compile(r'(?i)gemeint|heißen|statt|anstelle|zu lesen|sind damit|muss es|meint|ausdruck|Begriff')
neg=re.compile(r'(?i)kein(?:em|e|es|en)? (?:[a-zäöüß]{1,18} ){0,2}(?:Versehen|Redaktionsversehen)|nicht (?:von|auf|um) ein|nicht (?:nur )?versehentlich|nicht angenommen|nicht unterstellt|nicht feststellbar')
def more(t):
 for m in expl.finditer(t):
  w=t[max(0,m.start()-540):m.end()+540]
  if '§' not in w or neg.search(w):continue
  if actor.search(w) and word.search(w):yield 'nb-03',*m.span(),77,'judicial account of role; check reversal'
  if copy.search(w) and loss.search(w):yield 'nb-06',*m.span(),80,'court account of omission on recasting; check transfer'
def scan(t,l,cc,pr,lv):
 active={k for k,v in meta.items() if l in v['langs'] and gate[k].search(t)}
 for fam,ks in scopes.items():
  if not ks & active:continue
  yield from modules[fam].scan(t,l,lv,pr,pr,title='',cc=cc,enabled=ks & active)
 if l=='de':yield from more(t)

def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def wait():
 while os.getloadavg()[0]>=88:time.sleep(12)
def run(k,d):
 wait();assert not any((q/'SEALED.md').exists() for q in (d,*d.parents))
 index=d/'decisions.csv';sig=sha(index);c=C();hits=C();looks=C();hashes={p:sha(p) for p in ['judicial.py','cross.py','text.py','refs.py']};start=time.time()
 with gzip.open(f'court/{k}.gz','wt') as dst:
  for x in csv.DictReader(index.open()):
   if not c['total']%1000:wait()
   l=k[:2];cc=l;pr=x['decision_id'];lv=x['level'];src=x['source'];url=x['official_url'];f=x['file'];c['total']+=1
   if x['language']!=l or not ('CC0' in src if l=='de' else 'Rechtspraak Open Data' in src) or banned.search(url+' '+src) or not re.fullmatch('[a-z0-9-]+[.](?:txt|xml)',f) or not f.startswith(pr) or (d/f).is_symlink():c['out']+=1;continue
   try:b=(d/f).read_bytes()
   except OSError:c['error']+=1;continue
   if not b.strip():c['empty']+=1;continue
   if not fast[l].search(b):c['clear']+=1;continue
   t=b.decode('utf-8',errors='replace')
   if l=='nl':t=re.sub(r'<[^>]{1,2000}>',' ',t)
   t=' '.join(re.sub(r'(?<=\w)-[ \t]{0,4}\r?\n[ \t]{0,5}(?=[a-zäöü])','',t).split())
   if policy.search(t):c['taxgate']+=1;continue
   c['checked']+=1;done=set()
   for key,a,end,score,why in scan(t,l,cc,pr,lv):
    if key in done:continue
    left=max(0,a-220);s=t[left:end+220];looks[key]+=1
    if personal.search(s) or policy.search(s) or banned.search(s):c['suppressed']+=1;continue
    assert 0<=a<end<=len(t)
    done.add(key);hits[key]+=1
    print(json.dumps(dict(k=key,a=a,b=end,words=t[a:end],why=why,score=score,cc=cc,part='court',level=lv,lang=l,act=pr,prov=pr,url=url,unit=k,evidence=s,position=a-left,title=k+' '+x['date']+' '+x['case_number'][:55],sha=hashlib.blake2s(t.encode(),digest_size=12).hexdigest()),ensure_ascii=False),file=dst)
 assert sig==sha(index)
 out=dict(corpus=k,counts=c,scanned=c['checked']+c['clear'],hits=hits,candidates=looks,manifest=sig,hashes=hashes,seconds=round(time.time()-start,1));Path(f'court/{k}.json').write_text(json.dumps(out));print(k,c,hits,out['seconds'],flush=True)
 if os.environ.get('DEST'):
  wait();subprocess.run(['rsync','-at','--rsync-path=nice -n12 rsync',f'court/{k}.gz',f'court/{k}.json',os.environ['DEST']+'court/'],check=True)
if __name__=='__main__':
 Path('court').mkdir(exist_ok=True)
 for k in sys.argv[1:] or paths:run(k,paths[k])
