import re
laws={'23853':2005,'29060':2019,'27293':2019}
cite=re.compile(r'\bley\s+(?:n[.º°o\s]*)?(23853|29060|27293)\b',re.I)
old=re.compile(r'derog|deróg|anterior|modific|históri|entonces|trámite iniciado|vigencia de|antes de|transitori|dej[ao]r? sin efecto|sustitu|reemplaz|bajo el marco|(?:19\d\d|20[01]\d)\b',re.I)
hook=re.compile(r'conform(?:e|idad)|en mérito|al amparo|en virtud|en aplicación|en cumplimiento|de acuerdo|previst[oa]|dispuest[oa]|establecid[oa]|en uso|facultades|art[ií]culo|según|en el marco|regid[oa]|deberá|se aplica',re.I)
def hits(s,y):
 if not y or len(s)>1800:return
 for m in cite.finditer(s):
  if y<laws[m[1]] or s.count(m[0])!=1:continue
  left=s[max(0,m.start()-180):m.start()];right=s[m.end():m.end()+140]
  if old.search(left+right) or not hook.search(left):continue
  yield m[1],m[0]
internal=re.compile(r'\bart[íi]culo\s+(\d{1,3})[º°]?\s+de\s+(?:la\s+presente\s+(?:ley|ordenanza)|(?:este|el presente)\s+reglamento)\b',re.I)
def over(s,nums):
 if len(nums)<3 or max(nums)!=len(nums) or min(nums)!=1:return
 for m in internal.finditer(s):
  if int(m[1])>max(nums) and not re.search('modif|incorpora|sustit|anexo|texto siguiente|“',s,re.I):yield m[0]
