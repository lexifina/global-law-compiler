"""Untargeted typed tokens from excerpts. No SMT, results, deck codes, examples, answers or paths."""
from strong import rule,add,validate
import re,hashlib,json,sys,gzip
from pathlib import Path
H=lambda x:hashlib.sha256(x).hexdigest()
# closed lexicon. Value assigned only when unit word directly present.
lex={
 'hour': (r'(?:hours?|valand(?:os|as|ų)|tunniks|tundi|hodin|ore|horas|godzin|годин)',{
  2:'două',24:'twenty-four|ventiquattro|vinte e quatro|dvidešimt keturias',36:'treinta y seis',48:'quarantaotto|quarantotto|quarenta e oito|nelikümmend kaheksa|keturiasdešimt aštuonias|keturiasdešimt aštuonios',60:'шістдесяти',72:'сімдесяти двох',96:'novantasei'}),
 'year': (r'(?:years?|anos|a[nñ]os|let|aastat|rokov)',{14:'quatorze|catorze',15:'quince',16:'dieciséis|dezesseis',18:'dezoito|osemnajst|kaheksateist|eighteen',25:'twenty five',7:'seven',3:'tres',2:'dos'}),
 'bed':('beds',{400:'four hundred',600:'six hundred'}),
 'term':('(?:or more )?terms',{3:'three'}),
 'month':('(?:months?|muaj)',{3:'tre',6:'gjashtë'}),
 'lek':('lekë',{200000:'dyqind mijë',100000:'njëqind mijë',50000:'pesëdhjetë mijë',300000:'treqind mijë',20000:'njëzet mijë',10000000:'dhjetë milionë'}),
 'EUR':('(?:€|euros|eurosh|euro)',{}), 'ECU':('ECU',{}), 'people':('(?:habitantes|residentes)',{}),
}
N=r'(?:[1-9]\d{0,2}(?:([., ])\d{3})(?:\1\d{3})*(?!\d)|\d+)'
def dec(s):return int(re.sub(r'[., ]','',s))
def scan(t):
 r=rule(t,reader='read19',scope='surface only');cp=[0]
 for c in t:cp.append(cp[-1]+len(c.encode()))
 def put(a,b,u,val,kind,**meta):
  add(r,'quantity',dict(n=val,unit=u,form=kind,**meta),a,b,start_byte=cp[a],end_byte=cp[b])
 for u,(unit,raw) in lex.items():
  w={s:n for n,x in raw.items()for s in x.split('|')};words='|'.join(sorted(w,key=len,reverse=True))or '(?!)'
  # brackets in both orders
  nn=N.replace('([., ])','[., ]').replace('\\1','[., ]');pat=rf'(?<!\w)(?:(?P<word>{words})(?:\s*\((?P<digit>{nn})\))?|(?P<fig>{nn})(?:\s*\((?P<spell>{words})\))?)(?:\s+de)?\s*{unit}(?!\w)'
  for m in re.finditer(pat,t,re.I):
   for a in ['word','digit','fig','spell']:
    if m[a]:put(*m.span(),u,dec(m[a])if a in ('digit','fig')else w[m[a].lower()],a,token=m.span(a))
 # deliberately separate tags from actual currency literals
 for m in re.finditer(r'\$(\d+)\.(\d{2})\b|(?<![.,\d])(\d+),(\d{2})\s*€',t):
  put(*m.span(),'cent:$'if m[1]else 'cent:EUR',int(m[1]or m[3])*100+int(m[2]or m[4]),'fixed')
 for m in re.finditer(r'(?<![一二三四五六七八九十百千〇零\d])(十八|二十|十万|五万|100,000)(歳|円)',t):
  put(*m.span(),'year'if m[2]=='歳'else'JPY',{'十八':18,'二十':20,'十万':100000,'五万':50000,'100,000':100000}[m[1]],'jp')
 for m in re.finditer(r'\((\d+)%\)',t):put(*m.span(),'pct',int(m[1]),'paren')
 for m in re.finditer(r'(?<!\d)'+N,t):
  a,b=m.span();add(r,'number',dict(n=dec(m[0])),a,b,start_byte=cp[a],end_byte=cp[b])
 for m in re.finditer(r'\b(?:entre|de|inferior a|hasta)\s+(\d[.\d]*)(?:\s+(?:a|y)\s+(\d[.\d]*))?\s+(?:habitantes|residentes|\| \d+ \|)',t,re.I):
  put(*m.span(),'population-cue',list(map(dec,filter(None,m.groups()))),'row')
 for m in re.finditer(r'\b(?:prohíbe|prohibido|proibição|menores de|lower threshold of|not be less than|born|nasci\w+|nazcan|geburt|né|est français|intermediary|supplier|private use|monitoruesi|administrator\w*|fija|nga|deri në|mbi|from|to|before|after|during|hasta|no excederá|exceda|immediately|detained|prazo|voz|más de)\b',t,re.I):
  a,b=m.span();add(r,'condition',m[0].lower(),a,b,start_byte=cp[a],end_byte=cp[b])
 validate(r);return r

def packet(a):
 assert all(H(s.encode())==k for k,s in a.items())
 return {k:scan(s)['fields'] for k,s in sorted(a.items())}
def run(a):
 out=packet(a);b=json.dumps(out,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode();print(len(out),sum(map(len,out.values())),H(b))
 with open('read19.gz','xb') as f:f.write(gzip.compress(b,mtime=0))
