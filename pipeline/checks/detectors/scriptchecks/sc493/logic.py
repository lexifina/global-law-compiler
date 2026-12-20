import json,re,gzip,hashlib,collections as C
H=lambda b:hashlib.sha256(b).hexdigest()
num=r'(\d{1,4}/(?:19|20)\d\d)\s+(?:Sb\.|Zb\.|Z\.\s*z\.)'
pl=r'z dnia (\d{1,2} [a-ząćęłńóśźż]+ (?:19|20)\d\d) r\. ([^.;\n]{8,180}?)\s*\(Dz\.\s*U\.'
def events(cc,t):
 if cc=='pl':en,ho,n='Traci moc ustawa ','zgodnie z [^.;]{0,55}ustawy ',pl
 else:en,ho,n=r'Zrušuje se zákon č\.\s*' if cc=='cz' else r'Zrušuje sa zákon č\.\s*',r'podle zákona č\.\s*' if cc=='cz' else r'podľa zákona č\.\s*',num
 for role,p in [('end',en),('host',ho)]:
  for m in re.finditer(r'\b'+p+n,t,re.I):
   if role=='end' and not re.fullmatch(r'[\s§\d().]*',t[:m.start()]):continue
   if role=='host' and re.search('(?i)zruš|traci moc|před |pred |przed |dosavad|doteraj|prechod|přechod|uchyl|dotychczas|w brzmieniu|ve znění účinném|do dnia',t):continue
   yield role,' '.join(m.groups()).lower(),m[0]
ops={'smí':1,'nesmí':0,'smie':1,'nesmie':0,'może':1,'nie może':0,'nejméně':2,'najmenej':2,'co najmniej':2,'nejvýše':3,'najviac':3,'nie więcej niż':3}
def clauses(t):
 for s in re.split(r'(?<=[.;])\s+|\n',t.lower()):
  s=re.sub(r'^(?:\(\d+\)|\d+[.)])\s*','',' '.join(s.split()))
  if not 30<=len(s)<=350:continue
  m=list(re.finditer(r'\b('+'|'.join(ops)+r')\b',s))
  if len(m)==1:
   m=m[0];o=ops[m[0]];tail=s[m.end():];v=0
   if o>=2:
    n=re.match(r' (\d+) ',tail)
    if not n:continue
    tail=tail[n.end():];v=int(n[1])
   yield (s[:m.start()],tail,o//2),o,v
  if not s.startswith(("-",)) and re.search(r"\d+ (dni|godzin|lat|dní|rokov|let|hodin|metr|m²|kg|%)",s) and re.search(r'rozumí se|rozumie sa|rozumie się|oznacza',s) and len(re.findall(r'\d+',s))==1:
   yield (re.sub(r'\d+','#',s),'',2),4,int(re.search(r'\d+',s)[0])
def conflict(o,v,p,w):return (o,p) in [(0,1),(1,0)] or (o,p)==(2,3) and v>w or (o,p)==(3,2) and v<w or o==p==4 and v!=w
def strict(role,target,w,t):
 if role=='end':
  m=re.match(r'Zrušuje sa zákon č\. '+num,t)
  return m and m[1]==target and w==m[0] and len(t)<500 and not re.search('okrem|výnim|pokiaľ|ak |v rozsahu',t)
 m=re.search(r'\b(?:postupuje|postupujú|koná|vykonáva|určuje|riadi|rozhoduje|posudzuje) (?:sa )?podľa (?:§ [\d]+ )?zákona č\. '+num,t)
 return m and m[1]==target and w==m[0] and not re.search('(?i)zrušuje|prechod|doteraj|pred |účinnosti|do roku',t)
