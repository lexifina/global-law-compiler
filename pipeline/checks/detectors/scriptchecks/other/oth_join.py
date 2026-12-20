import regex as re
v='v3-draft-2026-12-18T16:20Z'
def matches(t,l):
 if l not in ('ne','gu'):return
 w,script=('र','Devanagari') if l=='ne' else ('અને','Gujarati')
 term=r'[\p{'+script+r'}&&[\p{L}\p{M}]]{3,}'
 for m in re.finditer(r'(?V1)(?:^|\s)'+term+r' ('+w+' '+w+') '+term+r'(?=\s|$)',t):
  if t[:m.start(1)].split()[-1:]==[w] or t[m.end(1):].split()[:1]==[w]:continue
  if len(t[:m.start(1)].split())>=3 and len(t[m.end(1):].split())>=3:yield m.span(1)
if __name__=='__main__':
 import json
 for l,w,body in [('ne','र','उपलब्ध योग्यता तथा अनुभव @ कार्य सम्पादनको आधारमा'),('gu','અને','યોજના માટે નગર રચના @ શહેરી વિકાસ વિભાગ')]:
  for gap in [w+' '+w,w,w+'  '+w,w+'\n'+w,w+' '+w+' '+w,w+' '+w+',','('+w+' '+w+')']:
   a=list(matches(body.replace('@',gap),l));assert bool(a)==(gap==w+' '+w)
  assert not list(matches(w+' '+w+' '+body,l))
  assert not list(matches(body.replace('@',w+' '+w),'hi'))
 print('2 planted, 16 controls')
 json.dump(dict(version=v,found=2,planted=2,clear=16,controls=16),open('join.json','w'))
