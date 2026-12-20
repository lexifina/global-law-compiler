import re
from .refs import series,EU1,EU2,SERIES
terms={'R':r'regulation|règlement|regolamento|reglamento|verordnung|regulamento|reglament|regeling|verordening|nařízení|uredbe|uredba|förordning|forordning|κανονισμ[όο][ςυ]|rozporządzenie|määrus|regulamentul',
'L':r'directive|direttiva|directiva|richtlinie|diretiva|richtlijn|směrnice|direktive?|direktiva|dyrektywa|οδηγία',
'D':r'decision|décision|decisión|decisione|beschluss|decisão|besluit'}
def check(t,l,e,strict):
 a=e['position'];b=a+len(e['words']);w=t[a:b]
 if w!=e['words']:return
 for _,i,j,_,reason in series(t,l):
  if (a,b)!=(i,j) or reason!=e['why']:continue
  if not strict:return (a,b,'legacy')
  if not e['url'].startswith(('http://','https://')):return
  y=int(reason.split()[-2]);era='EEC' if y<1993 else 'EC' if y<2009 else 'EU'
  stem=reason.split(':')[0];u,v=map(int,stem.split('/'));suffix=bool(EU2.fullmatch(w));n=v if suffix or y>=2015 else u
  if y in (1993,2009) or not n or (u if suffix or y>=2015 else v) not in (y,y-1900):return
  pre=t[:a];post=t[b:];label=re.search(r'\b(\w+)\s+$',pre)
  if not label or re.search(r'["“”«»]|\b(?:means|defined|hereinafter|denominad[ao]|attuazione|recante|ci-après|im Folgenden)\b',t,re.I):return
  if re.match(r'\s*[/–-]',post):return
  for k,p in terms.items():
   if not re.fullmatch(p,label[1],re.I):continue
   if (k=='R' and suffix) or (k=='L' and not suffix and y<2015):return
   z=f'3{y}{k}{n:04}';url,title=e['targets'].get(z,('',''))
   if not url.startswith('https://eur-lex.europa.eu/') or not url.endswith('CELEX:'+z):return
   h=re.match(r'(?i)(?:(?:commission|council|implementing|delegated) ){0,3}'+{'L':'directive','D':'decision','R':'regulation'}[k]+r'\s+',title)
   if not h:return
   m=(EU2 if suffix else EU1).match(title,h.end())
   if not m or m[1 if suffix else 2]!=stem or m[2 if suffix else 1]!=era or re.match(r'\s*[/,]',title[m.end():]):return
   return a,b,z
