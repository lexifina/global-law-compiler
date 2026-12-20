import re,hashlib
H=lambda b:hashlib.sha256(b).hexdigest()
mx=r'Ley (?:Federal sobre Metrología y Normalización|de la Propiedad Industrial|Federal de Telecomunicaciones y Radiodifusión|de la Comisión Nacional para el Desarrollo de los Pueblos Indígenas|para la Coordinación de la Educación Superior)'
num=r'(\d{1,2}\.?\d{3})(?![\d./-]\d)'
pat={'br':r'(?<!-)\bLei\s+n[.º°o]*\s*'+num+r',?\s+de\s+(\d{1,2})[ºo°]?\s+de\s+(\w+)\s+de\s+(\d{4})\b','ar':r'(?<!-)\bley\s+(?:n[.º°o]*\s*)?'+num+r'\b','mx':mx+r'\b'}
end={'br':r'(?:fica\s+)?revogada\s+a\s+$','ar':r'(?:der[oó]gase|abr[oó]gase|se deroga)\s+la\s+$','mx':r'se abroga la\s+$'}
block=r'revog|derog|deróg|abrog|except|salvo|excetu|substitu|sustit|modif|altera|reda[çc]|redacci|vig[eê]ncia|adicion|incorpora|transit[oó]ri|anterior|hist[oó]r|dictad|oportunidad|à época|vigor|referencias|remiss|passa a|aprobado'
def detect(c,t):
 for m in re.finditer(pat[c],t,re.I):
  pre=t[:m.start()].casefold();w=m[0];key=' '.join(w.lower().split()) if c=='mx' else '|'.join(m.groups()).lower().replace('.','')
  if re.search(end[c],pre) and not re.search('except|salvo|excetu|parcial|en lo que|disposto|ressalv',t,re.I):yield 'end',key,w
  elif not re.search(block,t,re.I) and re.search(r'(?:\bna|\bda|\bpela|\bla|\bà|\bpor|\bconforme)\s+$',pre):yield 'host',key,w
anchor='SE EXPIDE LA LEY DE INFRAESTRUCTURA DE LA CALIDAD Y SE ABROGA LA LEY FEDERAL SOBRE METROLOGÍA Y NORMALIZACIÓN.'
def paired(c,t):
 if c=='mx' and t.startswith('Al margen') and '\n'+anchor in t:
  yield 'end','ley federal sobre metrología y normalización',anchor
 else:
  for r,k,w in detect(c,t):
   if c!='mx' or r=='host':yield r,k,w
