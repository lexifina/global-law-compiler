import re,datetime
from rule import D,norm,date,K
unit='(?:ans?|mois|jours?|heures?|minutes?|semaines?|euros?|mètres?|personnes?|membres?)'
bounds=re.compile(r'\b(?:au moins|minimum de|minimum|au minimum|au plus|maximum de|maximum|au maximum) (\d{1,6}) ('+unit+r') (?:(?:et |mais |et de |à |, )?)(au plus|maximum de|maximum|au maximum|au moins|minimum de|minimum|au minimum) (\d{1,6}) \2\b',re.I)
window=re.compile(r'\b(?:du|entre le|à partir du) '+D+r' (?:au|et le|jusqu.au) '+D+r'\b')
marker=re.compile(r'(?<!\w)(\d{1,3})°\s*[«"“]?\s*([\wÀ-ÿ][\wÀ-ÿ \'’()-]{1,55}?)\s*[»"”]?\s*:\s*([^;\n]{6,350})',re.I)
intro=re.compile(r'on entend par|il faut entendre par|sont définis comme suit|entend par\s*:',re.I)
act=re.compile(r'\b'+K+' du '+D+r' ([^.;:\n()\[\],]{24,220})(?=\s*[,.;:\n]|$)')
repealed=re.compile(r'^(?:[Ll][\'’]?)?(?:[ea] )?(.{20,320}?) est abrogée?\s*\.?$',re.I)
operative=re.compile(r'(?:conformément à|en vertu de|en application de|au sens de|visé(?:e|es|s)? (?:à|par)) [^.;\n]{0,85}$',re.I)
def detect(s):
 for m in bounds.finditer(s):
  first='max' in m[0].lower().split(m[1])[0] or 'plus' in m[0].lower().split(m[1])[0]
  second='max' in m[3].lower() or 'plus' in m[3].lower()
  if first!=second and (int(m[1])<int(m[4]) if first else int(m[1])>int(m[4])):yield 'bounds',m[0]
 if re.search(r'\d{4} (?:au|et le|jusqu.au) \d',s):
  t=norm(s)
  if len(t)==len(s):
   for m in window.finditer(t):
    a=date(*m.groups()[:3]);b=date(*m.groups()[3:])
    if a and b and a>b and not m[0].startswith('entre '):yield 'window',s[m.start():m.end()]
 if '°' in s and intro.search(s):
  seen={};prev=0
  for m in marker.finditer(s):
   if int(m[1])<=prev:seen={}
   prev=int(m[1]);k=norm(m[2]).strip()
   if k in seen and not k.endswith(' qui') and not k.startswith(('comme ', 'concernant ')):
    p=seen[k];w=s[p.start():m.end()]
    if len(w)<1800 and norm(p[3])!=norm(m[3]) and not intro.search(w) and not re.search(r'\b(?:remplac|modifi|insér|supprim|ajout)',w,re.I):yield 'definition',w
   seen[k]=m

def domestic(s):
 t=norm(s)
 if len(t)!=len(s):return
 for m in act.finditer(t):
  d=date(*m.groups()[1:4]);w=s[m.start():m.end()].strip();ending=re.search(' est abrogee?$',m[5])
  if not d:continue
  if ending and re.fullmatch(r"(?:l'|la )",t[:m.start()].strip()+' ' if t[:m.start()].endswith(' ') else t[:m.start()].strip()) and t[m.end():].strip() in ('','.'):yield 'repeal',w[:ending.start()-len(m[5])]
  elif operative.search(s[:m.start()]) and not re.search(r'abrog|transitoire|antérieur|avant le|ancienne|demeure|modifi|reste applicable|en vigueur au',s,re.I):yield 'operative',w
full=re.compile(r"(?:^|\n)\s*(?:\d+°\s*)?(la |l')"+K+r' du '+D+r' ([^;\n.]{24,240}?) est abrogee?\s*[.;]?(?=\s*(?:\n|$))')
old=re.compile(r"(?:^|\n)\s*(?:\d+°\s*)?(?:la |l')?"+K+r' du '+D+r' ([^;\n.]{24,240}?)\s*[.;]?(?=\s*(?:\n|$))')
def repeal(s):
 t=norm(s)
 if len(t)!=len(s):return
 for m in full.finditer(t):yield s[m.start(2):m.end(6)]
 if re.match('^(?:sont abrogees?|est abrogee?) *:',t):
  for m in old.finditer(t):yield s[m.start(1):m.end(5)]
def pairs(s):
 t=norm(s)
 if len(s)!=len(t):return
 for m in act.finditer(t):
  if operative.search(s[:m.start()]) and not re.search(r'abrog|transitoire|antérieur|avant le|ancienne|demeure|modifi|reste applicable|en vigueur au',s,re.I):yield s[m.start():m.end()].strip()
