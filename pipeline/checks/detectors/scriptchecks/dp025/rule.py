import re
D=r'\(?\s*(?:se\s+deroga|derogad[oa])\s*[.]?\s*\)?[.]?'
A=r'Art[ií]culo\s+([1-9]\d*)(?:o\.?|º)?\s*[.\-–:]*\s*'
F=r'([IVXL]+)\s*[.)]\s*[-–]?\s*'
R=r'art[ií]culo\s+([1-9]\d*)(?:o\.?|º)?'
L=r'(?:de (?:esta|la presente) Ley|de este ordenamiento)\b(?!\s+(?:general|federal|nacional|orgánica|de|del)\b)'
def dead(t,n):
 m=re.match(A,t,re.I)
 if not m or m[1]!=str(n):return
 if re.fullmatch(D,t[m.end():].strip(),re.I):yield '',t.strip()
 for z in re.finditer('^'+F+D+r'[ \t]*$',t,re.M|re.I):
  if len(re.findall('^'+z[1]+r'\s*[.)]',t,re.M))==1:yield z[1],z[0].strip()
def cites(t):
 for pat,ids in [(R+r'\s+'+L,(1,0)),(R+r',?\s+fracción\s+([IVXL]+),?\s+'+L,(1,2)),(r'fracción\s+([IVXL]+)\s+del\s+'+R+r'\s+'+L,(2,1))]:
  for m in re.finditer(r'\b'+pat,t,re.I):yield int(m[ids[0]]),m[ids[1]].upper() if ids[1] else '',m[0]
def direction(t,n):
 for m in re.finditer(r'\b(anterior|siguiente)\s+'+R+r'(?=[,.;]|\s+de esta Ley\b)',t,re.I):
  if (int(m[2])-n)*(1 if m[1].lower()=='anterior' else -1)>0:yield m[0]
def lists(t,n):
 sep=r'(?:,\s*|\s+(?:y|e|o|u)\s+)'
 for m in re.finditer(r'\bartículos\s+(\d+(?:'+sep+r'\d+)+)\s+'+L,t,re.I):
  for x in re.findall(r'\d+',m[1]):yield int(x),'',m[0]
 for m in re.finditer(r'\bfracci(?:ón|ones)\s+([IVXL]+(?:'+sep+r'[IVXL]+)*)\s+(?:de este artículo|del presente artículo|del '+R+r'\s+'+L+r')\b',t,re.I):
  for f in re.findall('[IVXL]+',m[1]):yield int(m[2] or n),f,m[0]
