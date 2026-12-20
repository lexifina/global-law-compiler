from trees import *
import sys
cue=re.compile(r'(?i)\b(shall|must|may|is required|deve\w*|pode\w*|poder\w*|puede\w*|doit|peut|doivent|peuvent|darf|dürfen|muss|müssen|ist verpflichtet|ist berechtigt|será\w*|sera|deber\w*)\b')
num=re.compile(r'\b\d+[ -](?:years|anos|años|Jahr|ans|month|monate|dias|días|jours|days|Tage|heures|horas|hours)',re.I)
for x in plans():
 u=x['unit']
 if u not in sys.argv:continue
 while os.getloadavg()[0]>87.5:time.sleep(6)
 rows=[]
 for a in read(x,3,22):
  t=' '.join(p['text'] for p in a['pp']);n=len(t);k=len(cue.findall(t));h=len(num.findall(t))
  if 420<n<2900 and k and not re.search(r'(?i)\b(amend\w*|altera\w*|modific\w*|Änderung|aprova|cria|prorrog\w*|modify|ratifi\w*|treaty|conven\w*|indenização|discretionary|declaration of|orden de)\b',a['title']):rows.append(((k+2*min(h,4))/(n**.78),a))
 rows.sort(key=lambda r:-r[0]);print(u,len(rows),flush=True)
 for i,(_,a) in enumerate(rows[:20]):Path('pool',u+str(i)).write_text(json.dumps(a,default=str,ensure_ascii=False))
