"""Literal fragment grammar. Read text only, with no matching or answer access.
Digit streams = all maximal Unicode decimal runs, including metadata and editorial text.
No place-value semantics across separators. Preserve repetitions and leading zeros.
Also index explicit label candidates (retain ambiguous interpretations), words
and durations. Never infer applicability, concept identity, or missing limits.
"""
import sys,gzip,hashlib,json,re,itertools
from pathlib import Path
from strong import rule,add,validate
H=lambda b:hashlib.sha256(b).hexdigest()
ROM='i ii iii iv v vi vii viii ix x xi xii xiii xiv xv xvi xvii xviii xix xx xxi xxii xxiii xxiv xxv xxvi xxvii xxviii xxix xxx'.split()
L=re.compile(r'(?<![\w)])(?:\((?P<round>[a-zA-Z]{1,5}|\d{1,4})\)|(?P<half>[a-zA-Z]{1,5}|\d{1,4})\)|(?P<dot>[a-zA-Z]{1,5}|\d{1,4})\.(?=\s))')
words={}
for line in ['one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty',
             'un deux trois quatre cinq six sept huit neuf dix onze douze treize quatorze quinze seize dix-sept dix-huit dix-neuf vingt',
             'uno dos tres cuatro cinco seis siete ocho nueve diez once doce trece catorce quince dieciséis diecisiete dieciocho diecinueve veinte',
             'um dois três quatro cinco seis sete oito nove dez onze doze treze catorze quinze dezasseis dezassete dezoito dezanove vinte']:
 for i,w in enumerate(line.split(),1):words[w]=i
words.update(une=1,una=1,uma=1,duas=2,trente=30,trinta=30,thirty=30,quarante=40,cinquante=50,soixante=60,sixty=60,cinquenta=50,)
words.update({'twenty-four':24,'forty-eight':48,'dix huit':18,'twenty-one':21,'dix-huit':18,'thirty-five':35,'sixty-five':65,'sixty-two':62,'seventy':70})
nums='(?:'+ '|'.join(sorted(words,key=len,reverse=True))+r'|\d+)'
N=re.compile(r'(?<![\w-])('+nums+r')(?![\w-])',re.I)
u={}
for line in ['year years ans an año años ano anos','day days jour jours día días dia dias','hour hours heure heures hora horas','month months mois mes meses mês','week weeks semaine semaines semana semanas','member members membre membres membro membros','percent %']:
 for s in line.split():u[s]=line.split()[0]
Q=re.compile(r'(?<![\w-])('+nums+r')(?:\s*\((\d+)\))?[\s–-]*('+'|'.join(sorted(u,key=len,reverse=True))+r')(?!\w)',re.I)
V=re.compile(r'\b(one[- ]third|un tiers|three[- ]quarters|trois quarts?|two[- ]thirds|deux tiers|dois terços|dos tercios|half|moitié|metade|mitad|\d+\s*/\s*\d+)\b',re.I)
M=re.compile(r'\b(at least|no less than|not less than|more than|not more than|not exceeding|no later than|within|au moins|au plus|au plus tard|délai de|pendant|for|before|after|dentro de|máximo de|minimum|maximum|majority|majorité|maioria|unless|except|sauf|salvo)\b',re.I)
def read(x):return int(x)if x.isdecimal()else words[x.lower()]
def fields(t):
 out=[]
 def mark(m,role,v):out.append(dict(role=role,start=m.start(),end=m.end(),value=v))
 # not re-based to clause positions
 idx=0
 for isdigit,g in itertools.groupby(t,key=str.isdecimal):
  token=''.join(g);end=idx+len(token)
  if isdigit:out.append(dict(role='number',value=token,start=idx,end=end))
  idx=end
 for m in L.finditer(t):
  lab=m[m.lastgroup].lower();mark(m,'list',dict(token=lab,separator=m.lastgroup,
   arabic=int(lab)if lab.isdecimal()else None,letter=ord(lab)-96 if lab.isalpha() and len(lab)==1 else None,
   roman=1+ROM.index(lab)if lab in ROM else None))
 for m in N.finditer(t):
  if m[1].isalpha() or '-'in m[1] or ' 'in m[1]:mark(m,'number',dict(word=read(m[1])))
 for m in V.finditer(t):
  v=m[1].lower()
  if '/' in v:a='/'.join(z.strip()for z in v.split('/'))
  elif v.startswith(('one','un')):a='1/3'
  elif v.startswith(('three','trois')):a='3/4'
  elif v.startswith(('two','deux','dois','dos')):a='2/3'
  else:a='1/2'
  mark(m,'number',dict(fraction=a))
 for m in Q.finditer(t):
  v=str(read(m[1]));unit=u[m[3].lower()]
  if m[2] and str(int(m[2]))!=v:mark(m,'condition',dict(conflict=[v,m[2]],unit=unit));continue
  mark(m,'quantity',dict(value=v,unit=unit,round='none'))
 for m in M.finditer(t):mark(m,'condition',dict(marker=m[1].lower()))
 return sorted(out,key=lambda f:(f['start'],f['end']))
def literal(d):
 t=d['text'];a=d['ref'];assert H(t.encode())==a['span']
 r=rule(t,origin='reader',reader='enumerate-v1',locator=a,source_key=d['key'],scope='literal only')
 starts=[0]
 for c in t:starts.append(starts[-1]+len(c.encode()))
 for f in fields(t):
  i,j=f['start'],f['end'];add(r,**f,start_byte=a['start']+starts[i],end_byte=a['start']+starts[j])
 validate(r)
 return r
if __name__=='__main__':
 p=Path('literals.gz.new');k=n=0
 with gzip.open(p,'wt',compresslevel=2) as out:
  for d in map(json.loads,gzip.open('windows.gz')):
   r=literal(d);k+=1;n+=len(r['fields']);print(json.dumps(r,ensure_ascii=False,separators=(',',':')),file=out)
 print(k,n);p.replace('literals.gz')
