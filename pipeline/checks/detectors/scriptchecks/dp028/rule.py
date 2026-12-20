import re
num=r'[1-9]\d*[a-z]{0,3}'
def body(t):return t.split('## History')[0].strip()
def dead(t):
 b=body(t);r=set()
 if re.fullmatch(r'\*?\[repealed\]\*?',b,re.I):r.add('')
 for m in re.finditer(r'^\(('+num+r')\)\s*\[repealed\]\s*$',b,re.I|re.M):
  if len(re.findall(r'^\('+m[1]+r'\)',b,re.I|re.M))==1:r.add(m[1].lower())
 return r
cite=re.compile(r'\b(?:section\s+('+num+r')\b(?:\s*\(('+num+r')\))?|subsection\s*\(('+num+r')\))',re.I)
def hits(t,n,D):
 b=body(t)
 if re.search(r'\b(?:former|previous|transitional|savings?|repeal(?:ed)?|revoked|amend(?:ed|ment)?|insert|substitute|omit|commencement|before|despite|as if)\b',b,re.I):return
 for m in cite.finditer(b):
  j=(m[1] or n).lower();k=(m[2] or m[3] or '').lower()
  if (j,k) not in D and (j,'') not in D:continue
  tail=b[m.end():m.end()+150];head=b[max(m.start()-70,0):m.start()]
  if re.search(r'\b(?:of|in|under) (?:the|that|any) [^.;\n]{0,65}(?:Act|Order|Regulations)\b',tail,re.I) or re.match(r'\s*(?:to\b|of\b(?! this (?:Act|section)\b)|[–-])',tail,re.I):continue
  if re.search(r'\b(?:Act|section|sections)\s+\d+\s*(?:,|and|or|to)?\s*$',head,re.I):continue
  yield m[0],j,k if (j,k) in D else ''
