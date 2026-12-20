"""Anchored nomenclature transfers. Mechanical question only: is the named string at the printed destination?"""
import re,collections,unicodedata
I=re.I
# Prefix languages: noun + connector + explicit citation with singular address
loc=r'(?:section|sec\.|article|art\.|artículo|artigo|articolo|articolul|artykule|§|стать[еи]|ст\.|artikel|paragraf|член|членот|члена|articolului|articol|článku|clause)'
sub=r'(?:paragraph|subsection|sub-paragraph|point|paragraphe|alinéa|apartado|párrafo|número|n\.?º|comma|alin\.|ust\.|Absatz|lid|пункте|части|numărul)'
conn=r'(?:referred to in|mentioned in|defined (?:in|by)|described in|specified (?:in|by)|provided for (?:in|by)|listed in|set out in|prescribed (?:in|by)|visé\w* (?:à|au)|mentionné\w* (?:à|au)|prévu\w* (?:à|au|par)|défini\w* (?:à|au|par)|désigné\w* (?:à|au)|indicad[ao]s? (?:en|no|na|pelo)|previst[ao]s? (?:en|no|na|pelo|dal|dall)|mencionad[ao]s? (?:en|no|na)|a que se refiere|a que se refere|referid[ao]s? (?:en|no|na)|di cui (?:al|all)|vizat[ăe]? (?:la|de)|prevăzut[ăe]? (?:la|în|de)|określon\w* w|o któr\w* mowa w|wymienion\w* w|bedoeld in|vermeld in|genoemd in|nach|gemäß|im Sinne des|указан\w* в|предусмотренн\w* в|посочен\w* в)'
openers=r'(?:(?:this|the|le|la|el|o|do|da|pelo|pela|no|na|al|il|del|l|du|de|în|din)[’\' ])?'
pat=re.compile(r'(?<![-\w])(\w{4,38})(?:[»”\'"])?,?\s+'+conn+r'[’\'\s]+'+openers+'('+loc+'|'+sub+r')\s*\(?(\d{1,4})\)?(?![\w-])',I)
quoted=re.compile(r'[“‘"«„]([\w -]{3,42})[”’"»“]\s+(?:has the meaning (?:assigned to it|given to it|given|set out) (?:in|by)|as defined in|is defined in|au sens de|na aceção do|según se define en|im Sinne des)\s*'+openers+'('+loc+r')\s+(\d{1,4})\b',I)
external=re.compile(r'(?i)^.{0,18}?(?:of (?:the|an)|of [A-Z]|du (?:code|décret)|de (?:la |l[’\']|el )|del (?:decreto|código)|d[ao] (?:Lei|Decreto|Código)|din (?:Legea|Ordonan)|Kodeksu|der Verordnung|des Gesetzes|этого Кодекса|above|below|de la|af )',re.I)
stop=set('this that these those them such same other herein thereof following above first last second third applicable shall shall not each only time persons person referred where specified which information matter case subsection accordance provided purpose rules regulation article provisions dispositions présent présente dispositions cette mêmes ospróprios número previsto caso primeiro será sejam caso referido artigo parágrafo esta este anterior apartado siguiente previstos prima sensi cui który określony pada przepisy gesetzes nach vorschriften seinem dergelijke статье части настоящего указанные'.split())
label_rx=re.compile(r'^\s*(?:'+loc+r')\s*(\d{1,4})(?=[°º. ]|$)(?!\.[0-9])',I)
key_rx=re.compile(r'#(?:art|sec|article|section|par|§)[:_\-/](\d{1,4})$',I)
anchor=re.compile(r'(?m)(?:^|\n)\s*(?:\((\d{1,2})\)|([1-9]\d?)\.)[ \t]+(?=\S)')
sub_rx=re.compile(sub,I)
cue=re.compile(r'(?i)(?:\b(?:'+loc+'|'+sub+r')\s*\(?\d|第[一二三四五六七八九十百零〇0-9]+[条條])')
# Explicit quoted terms on East Asian addresses; no ellipsis/coreference or title-based cross-act assumptions.
kan=re.compile(r'(?<![法令律例则則])第([零〇一二三四五六七八九十百千\d]{1,8})[条條](?:(?:第[零〇一二三四五六七八九十百\d]+[款項项号]){0,2})(?:所称的?|所指的?|所謂|に規定する|にいう|中の|で定める|规定的|規定之)\s*[“「「"]([^」”"\n，。、]{2,25})[」”"]')
kanlab=re.compile(r'^\s*第([零〇一二三四五六七八九十百千\d]{1,8})[条條](?![の之])')
def label(k,l,t):
 for rx,v in [(label_rx,l),(kanlab,l),(key_rx,k),(label_rx,t[:60]),(kanlab,t[:60])]:
  if v and (m:=rx.search(v)):return m[1]

def sections(t):
 ms=list(anchor.finditer(t));out={}
 if len(ms)<2:return out
 for j,m in enumerate(ms):
  n=m[1] or m[2];a=m.end();b=ms[j+1].start() if j+1<len(ms) else len(t)
  if str(j+1)!=n:return {}
  out[n]=(a,b)
 return out

def refs(t):
 for rx in (pat,quoted,kan):
  for m in rx.finditer(t):
   if rx==kan:term=m[2];num=m[1];subsection=False
   else:
    term=m[1];num=m[3];subsection=bool(sub_rx.fullmatch(m[2]));tail=t[m.end():m.end()+80]
    if external.search(tail) or re.match(r'(?i)^(?:[\s,]+(?:and|or|et|ou|e|y|to|à|a|und|bis)\s+\(?\d|\s*[–-]|\s*(?:of this|of|de este|do presente)\s+(?:section|article))',tail):continue
   if term.casefold() not in stop:yield term,num,subsection,m.span()

def compile_act(items,lang):
 labels=collections.defaultdict(list)
 for k,l,t in items:
  if t and (n:=label(k,l,t)):labels[n].append((k,t))
 for k,l,t in items:
  if not t or len(t)>30000 or not cue.search(t):continue
  ss=None
  for term,n,subsec,(i,j) in refs(t):
   q=term.casefold();han=bool(re.search('[一-龥]',term));token=q if han else r'(?<!\w)'+re.escape(q)+r'(?!\w)';reg=re.compile(token if not han else re.escape(q))
   if subsec:
    if ss is None:ss=sections(t)
    if n not in ss:continue
    a,b=ss[n];key=k;v=t
    if a<=i<b:continue
    sib={r:(k,t,u,w) for r,(u,w) in ss.items() if r!=n and not u<=i<w}
   else:
    if len(labels.get(n,()))!=1:continue
    key,v=labels[n][0];a,b=0,len(v)
    if key==k or b>25000:continue
    sib={r:(row[0][0],row[0][1],0,len(row[0][1])) for r in ([str(int(n)+h) for h in [-2,-1,1,2]] if n.isdigit() else []) for row in [labels.get(r,[])] if len(row)==1 and row[0][0]!=k and len(row[0][1])<=25000}
   links=[(k,'reference',i,j),(key,'scope',a,b)]
   if reg.search(v[a:b].casefold()):yield 'E','meaning',dict(need=[term],provides=[term]),links;continue
   hits=[(p,x,y) for p,u,x,y in sib.values() if reg.search(u[x:y].casefold())]
   if len(hits)==1:
    p,x,y=hits[0];yield 'E','meaning',dict(need=[term],provides=[]),links+[(p,'definition',x,y)]
