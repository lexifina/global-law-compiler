import re
rx=re.compile(r'(?<![\u0590-\u05ff])(?:כאמור ב|כפי שנקבעו בהודעה האמורה ב|שפורסם עליהם לפי )תקנה ([1-9][0-9]{0,2})(?=[.,;](?:\s|$))')
def candidates(t):
 if re.search('תחילתן|הוראת שעה|על אף|ערב תחיל|תוקפה|תוקפן|<table>|בתקנות אלה כנוסחן',t):return
 for m in rx.finditer(t):yield m

def matches(t,lang):
 if lang=='he':
  for m in candidates(t):yield m.span()

def select(rows):
 for k,label,t in rows:
  if not t or not re.fullmatch('תקנה [1-9][0-9]{0,2}',label or ''):continue
  for m in candidates(t):
   target='תקנה '+m[1];b=[(i,y) for i,l,y in rows if (l or '').strip(' .')==target]
   if len(b)==1 and k!=b[0][0] and b[0][1]=='(בוטלה).' and k.split('#')[0]==b[0][0].split('#')[0] and k.endswith('#reg:'+label.split()[1]) and b[0][0].endswith('#reg:'+m[1]):yield k,b[0][0],m.span()
if __name__=='__main__':
 for phrase in ['כאמור ב','כפי שנקבעו בהודעה האמורה ב','שפורסם עליהם לפי ']:
  h='A#reg:3','תקנה 3';z=('A#reg:2','תקנה 2','(בוטלה).');t=phrase+'תקנה 2.';a=(*h,t)
  assert len(list(select([a,z])))==1
  for pair in [[a],[a,z,z],[a,(*z[:2],'(בוטלה). אחר')],[a,('B#reg:2',*z[1:])],[a,(*z[:1],'תקנה 2א',z[2])]]+[[(*h,x),z] for x in [t[:-1]+'א.',t[:-1]+'(א).','על אף '+t,t[:-1]+' לתקנות אחרות.']]:assert not list(select(pair))
 print('3 planted 27 controls')
