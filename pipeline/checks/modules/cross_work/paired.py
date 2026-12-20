"""Standalone alignment supplement. v0.1 development, not a new release.
Call aligned(left_text,right_text,lang_left,lang_right,kind). Compare exact
integer runs with nearby lexical anchors only, never infer legal equivalence.
Offsets half-open in original Unicode. Empty right span = insertion anchor only.
"""
import re
VERSION='0.1-dev'
LANGS=frozenset('en fr de es it nl pt pl sv ru ar'.split())
REFS=r'art(?:icle[s]?|ikel[n]?|ikelen|iklarna|ículos?|icol[oi]|igos?|ykuł(?:ach|em|u|y|ów)?)|sections?|paragraphs?|secti[oó]n|paragraaf|secção|раздел|стать(?:[яеию]|ях)|المادة|للمادة|المواد|الفصل|§'
HEAD=re.compile(r'(?i)^\s{0,16}(?:(?:'+REFS+r')\s{0,5}(?:no[.])?\s{0,4}\d{1,5}[.:)]|\d{1,4}\s{0,4}§)(?!\d)')
REF=re.compile(r'(?i)(?<!\w)(?:'+REFS+r'|absatz|alinéa|comma|apartado|lid|ust\.|n\.[º°]|части|الفقرة)(?!\w)')
NUM=re.compile(r'(?<!\d)\d{1,6}(?!\d)')
FILL=re.compile(r'(?i)(?:\s|[,;()،.،]|\b(?:and|or|et|ou|und|oder|en|of|e|ed|y|o|ou|i|oraz|och|eller|и|или)\b|و){0,20}')
PAGE=re.compile(r'(?m)^[ \t]{0,48}\d{1,3}[ \t]{0,48}\r?$')
NOTE=re.compile(r'(?i)amend|corrig|gazette|modifi|footnote|inséré|alinéa abrogé')
CATEGORIES={
'day': r'days?|jours?|tage[n]?|d[ií]as?|giorn[oi]|dagen|dni|dagar|дн(?:я|ей)|يوم(?:ا|اً)?|أيام',
'week':r'weeks?|semaines?|wochen?|semanas?|settimane|weken|tygodni|veckor|недель|أسابيع',
'person':r'visitors?|person[s]?|visiteurs?|personnes?|besucher|personen|visitantes?|personas|visitatori|persone|bezoekers|pessoas|odwiedzających|osób|besökare|посетителей|зائرا|زوار',
'metre':r'met(?:er|re)s?|mètres?|metern?|metros?|metr[oi]|metrów|метров|مترا',
'hour':r'hours?|heures?|stunden|horas?|ore|uur|godzin|timmar|часов|ساعات',
'month': r'months?|mois|monaten?|mes(?:es)?|mesi|maanden|miesięcy|månader|месяцев|أشهر',
'year': r'years?|ans?|jahren?|años?|anni|jaar|jaren|anos?|lat|år|лет|سنوات'}
UNIT=re.compile('(?i)^[ \t\\n]{1,5}(?:'+'|'.join(f'(?P<{k}>{u})' for k,u in CATEGORIES.items())+r')(?!\w)')
def scoped(t):
 ignore={m.start()+i for m in PAGE.finditer(t) for i,v in enumerate(m[0]) if v.isdigit()}
 start=HEAD.match(t); start=start.end() if start else 0
 refs=[];units={};end=-100
 for m in NUM.finditer(t,start):
  a,b=m.span(); n=int(m[0]);
  if a in ignore or n==0 or NOTE.search(t[max(start,a-32):b+5]):continue
  pre=t[max(start,a-58):a]; ref=list(REF.finditer(pre))
  direct=ref and FILL.fullmatch(pre[ref[-1].end():]); connected=0<a-end<=20 and FILL.fullmatch(t[end:a]);u=UNIT.match(t[b:b+32]);
  decimal=(a>=2 and t[a-1] in '., /:\u202f\xa0' and t[a-2].isdigit()) or (t[b:b+1] in '.,/:' and t[b+1:b+2].isdigit())
  if u:
   if not decimal and not 1800<=n<=2100:
    k=u.lastgroup
    if k=='week':k='day';n*=7
    units.setdefault(k,[]).append((n,a,b))
   continue
  if direct or connected:
   if n>9999:continue
   refs.append((n,a,b));end=b
 return units,refs

def aligned(x,y,la,lb,kind):
 if la not in LANGS or lb not in LANGS or kind not in ('languages','implementation'):return
 if min(len(x),len(y))==0 or max(len(x),len(y))>3*min(len(x),len(y)):return
 L,p=scoped(x);R,q=scoped(y)
 # Compare only within the same unit. Abstain if a repeated unit may be reordered.
 D=[]
 for k,a in L.items():
  b=R.get(k,[])
  if len(a)==len(b)==1 and a[0][0]!=b[0][0]:D.append((*a[0][1:],*b[0][1:],a[0][0],b[0][0],72))
 if len(D)==1:return D[0]
 if D:return
 A=[n for n,a,b in p];B=[n for n,a,b in q]
 if A==B or abs(len(A)-len(B))>1:return
 i=next((i for i,(u,v) in enumerate(zip(A,B)) if u!=v),min(len(A),len(B)))
 if len(A)==len(B) and A[i+1:]==B[i+1:]:return (*p[i][1:],*q[i][1:],A[i],B[i],59)
 if len(A)==len(B)+1 and A[i+1:]==B[i:] and A.count(A[i])==1:
  # A single missing reference without any equal reference anchor on either side is weak.
  if not q and not L.keys()&R.keys():return
  ix=q[i][1] if i<len(q) else q[-1][2] if q else len(y)
  return (*p[i][1:],ix,ix,A[i],None,57 if q else 39)
