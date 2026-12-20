import re,json,hashlib
sha=lambda s:hashlib.sha256(s.encode()).hexdigest()
ref=re.compile(r'(?i)\bart(?:[ií]culo|\.)\s*(?:n[º°.]\s*)?([1-9]\d{0,2})\s*[º°º.]?\s+(?:de\s+(?:la|esta)\s+presente(?:\s+(?:ley|ordenanza|resoluci[oó]n)|(?=[.,;:]))|del\s+presente(?:\s+decreto|(?=[.,;:]))|de\s+esta\s+(?:ley|ordenanza))\b')
def matches(t,i,N):
 for m in ref.finditer(t):
  k=int(m[1]);pre=t[max(0,m.start()-80):m.start()]
  if k<N and k!=i:continue
  if not re.search(r'(?i)\b(?:del|el|al)\s*$',pre):continue
  if k==i and not re.search(r'(?i)(?:previst[oa]s?|establecid[oa]s?|mencionad[oa]s?|indicad[oa]s?|dispuest[oa]s?|cread[oa]s?|señalad[oa]s?|detallad[oa]s?)\s+en el\s*$',pre):continue
  yield m.start(),m.end(),100+min(20,k-N) if k>N else (80 if k==N and i<N else 10)
inc=re.compile(r'(?i)\binc(?:iso|\.)\s*([a-z])\s*\)?\s*(?:,\s*)?del?\s+(?:el\s+)?art(?:[ií]culo|\.)\s*(?:n[º°.]\s*)?([1-9]\d{0,2})\s*[º°.]?\s+(?:de\s+la\s+presente|del\s+presente|de\s+esta\s+ley)\b')
letters='abcdefghijklmnñopqrstuvwxyz'
def mismatch(t,A):
 for m in inc.finditer(t):
  k=int(m[2]);v=A.get(k,'');L=''.join(re.findall(r'(?i)(?:^|[;:.\n])\s*([a-zñ])\)',v.lower()))
  if len(L)>=2 and letters.startswith(L) and m[1].lower() not in L and not re.search(r'(?i)\b'+m[1]+r'\s*[.)]',v):yield m.start(),m.end(),60
plural=re.compile(r'(?i)\bart(?:[ií]culos|s\.)\s*((?:[1-9]\d{0,2}[º°]?\s*(?:,|y|al|a|o)\s*){1,6}[1-9]\d{0,2}[º°]?)\s+(?:de la presente|del presente|de esta ley)\b')
def many(t,N):
 for m in plural.finditer(t):
  L=list(map(int,re.findall(r'\d+',m[1])))
  if max(L)>N and max(L)%10:yield m.start(),m.end(),90
direction=re.compile(r'(?i)\b(?:en el|del|al)\s+art[ií]culo\s+(?:inmediatamente\s+)?(anterior|precedente)\b')
def relative(t,j):
 if j==1:
  for m in direction.finditer(t):yield m.start(),m.end(),58
def pilot(t,j,N):
 if not (1<=j<=N and N>=2):return []
 if re.search(r'(?i)(?:["“]\s*art|siguiente texto|presente ley\b.*(?:recurso|revisión))',t):return []
 return [h for h in [*relative(t,j),*matches(t,j,N)] if h[2] in (10,58) and t.count(t[h[0]:h[1]])==1]
