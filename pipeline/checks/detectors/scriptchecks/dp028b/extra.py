import re
from rule import dead,body
clean=lambda t:'\n'.join(l for l in body(t).replace('**','').replace('\xa0',' ').splitlines() if not l.startswith('>'))
def polar(t):
 t=clean(t).lower()
 for m in re.finditer(r'\b(must|shall)\s+(?:both\s+)?([^.;,\n]{4,100}?)\s+(?:and|but)\s+\1\s+not\s+\2(?=[.,;\n]|$)',t):yield m[0]
 for m in re.finditer(r'\b(must|shall)\s+not\s+([^.;,\n]{4,100}?)\s+(?:and|but)\s+\1\s+\2(?=[.,;\n]|$)',t):yield m[0]
def conflict(t):
 t=clean(t).lower()
 for m in re.finditer(r'\b(?:means|includes)\s+([^;,.\n]{3,100}?)[;,]?\s+(?:and|but)\s+(?:excludes|does not include)\s+\1(?=[.,;\n]|$)',t):yield m[0]
 for m in re.finditer(r'\b(?:includes|means)\s*[—:-]?\s*\n((?:[^\n]*\n){1,12}?)\s*(?:- )?(?:\(\w+\) )?(?:but )?(?:excludes|does not include)\s+([^.;\n]{4,100})(?=[.;\n]|$)',t):
  if re.search(r'\) '+re.escape(m[2])+r'[;.]',m[1]):yield m[0]
def xref(t,titles,D):
 t=clean(t)
 if re.search(r'\b(?:historical|former|previous|transitional|savings?|repeal(?:ed)?|amend(?:ed|ment)?|insert|substitute|omit|commencement|as if|before)\b',t,re.I):return
 for m in re.finditer(r'\bsection\s+(\d+[a-z]*)(?:\(\w+\))*\s+of the ([^;,.\n]{2,110}? Act \d{4})\b',t,re.I):
  a=titles.get(m[2].lower());j=m[1].lower()
  if a and (a,j) in D:yield m[0],a,j

def whole(t,ended):
 t=clean(t)
 for a in ended:
  if a in t and not re.search(r'\b(?:former|previous|transitional|savings?|repeal(?:ed)?|amend(?:ed|ment)?|insert|substitute|omit|commencement|before|as if|until|revoked)\b',t,re.I):yield a
def select(raw,w,date,stop,same=False):
 if same or date<=stop or re.search(r'\b(?:transitional|savings?|historical|continues to have effect|immediately prior|formerly)\b',raw,re.I):return
 for line in raw.splitlines():
  if w in line and not line.startswith(('#','Compare:', '>')) and re.search(r'\bunder (?:the )?'+re.escape(w)+r'\b',line) and raw.count(line)==1:
   return line
