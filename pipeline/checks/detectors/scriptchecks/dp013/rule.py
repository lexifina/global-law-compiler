import datetime,re,unicodedata as ud
months='janvier fevrier mars avril mai juin juillet aout septembre octobre novembre decembre'.split()
def norm(x):return ''.join(c for c in ud.normalize('NFD',x.lower().replace('’',"'")) if not ud.combining(c))
D=r'(\d{1,2})(?:er)? ('+'|'.join(months)+r') ((?:19|20)\d\d)'
K='(arrete royal|arrete ministeriel|decret|loi|arrete du gouvernement (?:wallon|flamand|de la communaute francaise))'
head=re.compile('^'+D+r'\. - '+K+r' ([^.;:()\[\]]{48,220})\.?$')
ref=re.compile(r'\b'+K+' du '+D+' ')
def date(d,m,y):
 try:return datetime.date(int(y),months.index(m)+1,int(d))
 except ValueError:return None
def title(s):
 m=head.match(norm(s).strip())
 if m and (d:=date(*m.groups()[:3])) and not re.search(r'\d|modifiant|abrogeant|budget|nomination|subvention|designation|annee |\bfixant le montant',m[5]):return (m[4],m[5]),d

def citations(s,idx):
 t=norm(s)
 if len(t)!=len(s):return
 for m in ref.finditer(t):
  d=date(*m.groups()[1:]);p=m.end()
  if not d:continue
  for k,h in idx.get((m[1],t[p:p+44]),[]):
   j=p+len(h);suffix=t[j:]
   if t.startswith(h,p) and (not suffix.strip() or re.match(r'[.,;:\n\])]',suffix)):
    yield (k,h),d,s[m.start():j]
def conflict(d,e):return sum(a!=b for a,b in zip(d.timetuple()[:3],e.timetuple()[:3]))==1 and abs(d.year-e.year)<=10
