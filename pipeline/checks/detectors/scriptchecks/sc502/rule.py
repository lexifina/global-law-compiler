import re,hashlib,datetime
H=lambda b:hashlib.sha256(b).hexdigest()
tr=re.compile(r"(\d{1,2})[./](\d{1,2})[./](\d{4}) (?:tarihli|günlü) ve (\d{4,5}) sayılı Resm[îi] Gazete[’']?de yayımlanan ([0-9A-ZÇÖÜĞŞİ][^\n.;:()]{5,230}?Yönetmeli[kğ])")
rs=re.compile(r'(Правилник|Закон|Уредб)[ауеом]* (о [^()\n.;]{5,160}) \([„"]Службени гласник РС[”"“], бр(?:ој|\.) (\d+/\d{2,4})(?:[, и\d/]+)?\)')
ua=re.compile(r'Закон(?:у|ом|і)? України [«"](Про [^«»"\n]{6,170})[»"]')
def detect(c,t):
 out=[]
 for m in {'tr':tr,'rs':rs,'ua':ua}[c].finditer(t):
  a=t[:m.start()];b=t[m.end():];w=m[0];host=end=False
  if c=='tr':
   d,j,y,n,s=m.groups()
   try:dt=datetime.date(int(y),int(j),int(d))
   except ValueError:continue
   k=str(dt)+'|'+n+'|'+s[:-1];end=re.match(r' yürürlükten kaldırılmıştır\.',b) if s.endswith('k') else re.match(r'i yürürlükten kaldırılmıştır\.',b)
   end=end if re.search(r'(?:\(1\)|[-–]) $',a) else None
   q=re.match(r'i[’\x27]?(?:n(?:in|e|de|den|ce)| hükümlerine| hükümleri| uyarınca| kapsamında| esaslarına|ne|nde)\b',b)
   host=q and s.endswith('ğ') and not re.search('kaldır|atıf|yürürlükten|geçici|mülga|önce|değişiklik|eski|uygulanmaz|tarihi itibarıyla',t,re.I)
   if host:w+=q[0]
   if end:w+=end[0]
  elif c=='rs':
   k='|'.join(m.groups());end=a.endswith('престаје да важи ') and b.startswith('.')
   host=re.search('(?:у складу са |према |прописан[аои]? |на основу )$',a,re.I) and not re.search('преста|раниј|измен|прелаз',t,re.I)
  else:
   k=m[1];end=re.search(r'Визнати таким, що втратив чинність,? $',a) and b.startswith('.')
   host=re.search('(?:відповідно до |згідно із |передбачен[аіоу] )$',a,re.I) and not re.search('змін|втратив|поперед|перехід',t,re.I)
  if end or host:out.append(('end' if end else 'host',k,w))
 return out
