"""No original words or numbers emitted. Preserve label position, punctuation, newlines, script."""
from pathlib import Path
import json,re,collections,unicodedata
p=Path('blind');get=lambda x:json.load((p/x).open());rows=get('ids.json');deck=get('deck.json');missing=get('miss.json')
def shape(s):
 def subst(m):
  z=m[0]
  if z.isdecimal():return '#'
  if len(z)<4 and all(c in 'IVXivx' for c in z):return 'I'
  if len(z)==1:return 'a'
  return '_'
 s=re.sub(r'\w+',subst,s,flags=re.U);s=re.sub(r'(?:_\s*){2,}',lambda m:'_↩' if '\n' in m[0] else '_',s);return re.sub(r'[^•●№❶①②◉③④⑤ℴ¶;:–ー―—№/()（）,\[\]【】\-。・、.、§↩#\n_ aI]','?',s).replace('\n','↩')[:65]
for k in 'LRTCD':
 print(k,len(missing[k]))
 for i in missing[k][:15]:
  l,t,*_=rows[i-1];b=deck[i-1];print(i,l,''.join(b['kinds']),shape(t))
