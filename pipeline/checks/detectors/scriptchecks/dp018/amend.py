import re,hashlib
sha=lambda t:hashlib.sha256(t.encode()).hexdigest()
art=r'\bart(?:igo|\.)\s*(\d{1,4})(?:[º°o])?(?![\w-])'
rx=re.compile(r'(?i)(?:\bo\s+|\bdo\s+|\bao\s+)'+art+r'\s*,?\s*da\s+lei\b([^:;\n]{4,210}?)\bredação\s*[:.]\s*[“"‘\'«]?\s*'+art)
cpc=re.compile(r'(?i)\blei\s+(?:federal\s+)?n[º°.o ]*5\.?869(?:\s*(?:/|,?\s+de\s+(?:11\s+de\s+janeiro\s+de\s+)?)\s*1973)\b')
def matches(t):
 for m in rx.finditer(t):
  if re.search(r'(?i)art\.|artigo|renumer|inciso|parágrafo|§|\blei\b|alínea|anexo|capítulo|\d\s+e\s+\d',m[2]):continue
  if not re.search(r'(?i)passa a (?:vigorar|ter)|seguinte redação|assim redigido',m[2]+'redação'):continue
  yield m
lead=re.compile(r'(?i)\s*(?:art\.\s*\d+\s*\.?[º°o]?\s*[.\-]?\s*)?(?:(?:fica alterado )?o (?:inciso [IVXLCDM]+|caput|§\s*\d+[º°])\s+)?')
def pilot(t,j,N):
 out=[]
 for m in matches(t):
  if not lead.fullmatch(t[:m.start()]) or re.match(r'\s*(?:[.,]\s*\d|[-–]\s*[A-Z]\b|\d)',t[m.end():]):continue
  if int(m[1])==int(m[3]) or m[1].endswith('0') and m[3]=='1':continue
  out.append((m.start(),m.end(),99 if 'passa a' in m[0] else 96))
 return out
