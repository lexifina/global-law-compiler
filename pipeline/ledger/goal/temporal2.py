"""Development. Complete, single-document, flat article sequences only. No outside-law inference.
Output is a dependency to inspect, never an error verdict. Dates are textual,
not inferred from metadata; overrides need express, individual scope.
"""
import re
from collections import defaultdict
import temporal as t

def rx(p):return re.compile(p,re.I)
# All words in each compound are local to one article's sentence.
whole=rx(r'^(?:this (?:act|law|regulation|order)|dieses gesetz|la présente loi|la presente (?:legge|ley)|deze wet|(?:niniejsza )?ustawa|a presente lei)\b')
when=rx(t.start.pattern.removeprefix('(?i)')+r'|\b(?:(?:enter|come) into force|in kraft (?:treten|tritt)|entrent en vigueur|entrano in vigore|entrarán en vigor|in werking (?:treedt|treden)|entram em vigor)\b')
apply=rx(r"\b(?:appl(?:ies|y) (?:from|as of)|gilt ab|s.applique à compter|si applica a decorrere|será de aplicación a partir|is van toepassing met ingang|stosuje się od|é aplicável a partir)\b")
# Only a finite, fully enumerated group; ranges and subunits rejected.
N=r'([1-9]\d{0,3})(?![\w/-])(?:\.?[º°])?'
arts=rx(r'(?<!\w)(?:articles?|artikelen|artikel|articoli|articolo|artículos?|artigos?|art\.|sections?|§)\s*'+N+r'(?:\s+(?:and|und|et|y|e|i|en)\s+'+N+r')?')
part=rx(r'\b(?:section of|paragraph|subsection|part|absatz|alinéa|comma|párrafo|ust\.|lid|apartado|nr\.|chapter|subparagraph)\b|\d\s*\(|\d\s*[–—-]\s*\d')
foreign=rx(r"\b(?:directive|treaty|regulation \(|other act|of (?:the )?(?:law|act|regulations?|order|code)|de la (?:loi|ley)|du (?:décret|code)|des gesetzes|della legge|ustawy z dnia|van de wet|da lei)\b")
exc=rx(r"(?:with the exception of|except for|mit ausnahme|à l.exception|ad eccezione|salvo|met uitzondering|z wyjątkiem|com exceção)\b")
# No general waiver of reservations. Only a reference to the act's own opening article.
derog=rx(r'^(?:by way of derogation|abweichend|par dérogation|in deroga|no obstante|in afwijking|em derrogação)\b')
end=rx(r'\b(?:repealed|revoked|abrogé[es]?|aufgehoben|entfällt|außer kraft|derogad[ao]s?|abrogat[ieoa]|vervalt|vervallen|ingetrokken|uchyla się|traci moc|revogad[oa]s?|revoga-se|ceases? to have effect|cesse de produire|cessa di avere|deix[ae] de produzir|deixará de produzir|dejará de surtir)\b')
marker=rx(r'\W*(?:repealed|revoked|abrogé|aufgehoben|derogad[ao]|abrogat[oa]|vervallen|uchylony|revogad[oa])\W*')
reserve=rx(r'\b(?:unless|pending|until|tot|do dnia|if|savings?|saving|extend\w*|later of|earlier of|provided that|only|but|except\w*|subject to|unless|continues?|bleib\w*|sofern|bis|vorbehaltlich|sauf|demeur\w+|jusqu|si la|salv\w*|restan\w*|fino|seguirá\w*|hasta|tenzij|blij\w+|totdat|stosuje się dalej|do czasu|zachow\w*|mant[eê]\w*|até|ressalv\w*)\b')
# An express use in an obligation, definition or delegated implementation.
role=rx(r'\b(?:within the meaning|shall|must|adopted under|prescribed in|defined in|in accordance|gemäß|gestützt|im sinne|nach|auf grund|au sens|prévu\w*|pris en application|conformément|en vertu|ai sensi|di cui|a norma|secondo|en el sentido|a efectos|a los efectos|en virtud|previst\w*|conforme|definid\w*|de acuerdo|bedoeld|in de zin|krachtens|op grond|volgens|rozumieniu|określon\w*|mowa|na podstawie|na aceção|na acepção|nos termos|ao abrigo|referid\w*)\b')

def check(rows):
 if not rows or len(rows)>2000:return []
 items={n:' '.join(c.split()) for n,c in rows}
 if list(items)!=list(map(str,range(1,len(rows)+1))) or any(not c or len(c)>900 for c in items.values()):return []
 default=None;beg={};finish={};use=[];marked=set();pointers=[]
 for n,c in items.items():
  if marker.fullmatch(c):marked.add(n);continue
  dates=list(t.calendar.finditer(c));refs=list(arts.finditer(c))
  killed=bool(end.search(c));starts=bool(when.search(c) or apply.search(c))
  if len(c)>600 or foreign.search(c) or part.search(c) or t.edit.search(t.cleanup.sub(' ',c)):return []
  if (exc.search(c) and not whole.search(c)) or (reserve.search(exc.sub(' ',c)) or t.excepted.search(derog.sub(' ',exc.sub(' ',c)))):return []
  if not starts and not killed:
   if dates or t.start.search(c) or t.repeal.search(c):return []
   if len(refs)==1 and not refs[0][2] and role.search(c):
    q=refs[0]
    if q[1]!=n and q[1] in items:use.append((n,q[1],q.span()))
   continue
  if killed and starts and not re.search(r'(?i)ceases? to have effect',c) or len(c)>360 or ';' in c:return []
  ds=[t.day(d) for d in dates]
  if None in ds:return []
  if whole.search(c) and not killed:
   if default or not ds or not when.search(c):return []
   default=(ds[0],n)
   if not refs:
    if len(ds)!=1 or exc.search(c):return []
    continue
   if len(ds)!=2 or not (m:=exc.search(c)) or not dates[0].end()<=m.start()<refs[0].start()<dates[1].start():return []
   if not when.search(c[refs[0].end():]) or not when.search(c[:m.start()]):return []
   ds=ds[1:]
  elif len(refs)==2 and (derog.search(c) or 'niezależnie od' in c.lower()):
   pointer=refs.pop(0 if derog.search(c) else 1)
   if pointer[2] or killed:return []
   pointers.append(pointer[1])
  if len(refs)!=1 or len(ds)>1:return []
  if not ds and (not killed or not (t.cleanup.search(c) or any(x in marked for x in refs[0].groups()))):return []
  for x in filter(None,refs[0].groups()):
   table=finish if killed else beg
   if x in table or x not in items or n==x:return []
   table[x]=(ds[0] if ds else None,n)
 if not default or any(p!=default[1] for p in pointers) or marked-set(finish):return []
 if default[1] in beg or default[1] in finish:return []
 answers=[]
 for src,dst,span in use:
  a,ka=beg.get(src,default);b,kb=beg.get(dst,default)
  base=dict(source=src,target=dst,span=span,a=a,b=b,starts=[ka,kb],flag=True)
  if a<b and not finish and dst not in marked:answers.append(dict(base,type='nb-07'))
  if dst in finish:
   z,kz=finish[dst];z=z or default[0]
   y,ky=finish.get(src,(None,None))
   if src in finish and not y:y=default[0]
   if y is None or y>max(z,a):answers.append(dict(base,type='nb-08',end=z,repeal=kz,source_end=y))
 return answers
