"""Constrained reading of first-meeting language (FR, PT, ES).
Requires explicit identical actor names across clauses. Never infer
participation by proxy, the size of a body from a sub-list of delegates,
or that everyone who attends must vote. Every reading has an open remainder.
"""
from ir import *
import scope
from prose import rx
from meeting import role

words={
'pt':'um dois três quatro cinco seis sete oito nove dez onze doze treze catorze quinze dezasseis dezassete dezoito dezanove vinte',
'fr':'un deux trois quatre cinq six sept huit neuf dix onze douze treize quatorze quinze seize dix-sept dix-huit dix-neuf vingt',
'es':'uno dos tres cuatro cinco seis siete ocho nueve diez once doce trece catorce quince dieciséis diecisiete dieciocho diecinueve veinte'}
NUM={l:{w:i+1 for i,w in enumerate(s.split())} for l,s in words.items()}
def ns(l):return '(?:'+ '|'.join(NUM[l]) +r'|\d{1,3})(?: \(\d{1,3}\))?'
def integer(l,t):
 n,*echo=t.lower().split();v=int(n) if n.isdecimal() else NUM[l][n]
 if v<1 or echo and int(echo[0][1:-1])!=v:return None
 return v
# Profile per language. Reject part of a longer noun group.
frbody=r"(?:conseil(?: d['’]administration| national| supérieur de (?:la magistrature|l['’]ordre)| économique et social)?|commission|comité national de surveillance|comité de direction|comité de gestion|comité de surveillance|centre|bureau)"
ptbody=r'(?:conselho(?: de administração| directivo| administrativo| diretivo| geral| fiscal| de comunicação social| de gestão)?|comissão)'
esbody=r'(?:junta directiva|directorio|consejo directivo|consejo nacional electoral)'
size={
 'fr':rx(r"\b(?:le|la|un|une) ("+frbody+r") (?:est composé[e]? de|se compose de|comprend|composée? de) ("+ns('fr')+r") membres\b"),
 'pt':rx(r'\b(?:um|o|a|uma) ('+ptbody+r'),? (?:é |será )?(?:composto|constituído|formado|composta|constituída)( no máximo)? por (?:um máximo de )?('+ns('pt')+r')(?:( a | ou )('+ns('pt')+r'))? membros\b'),
 'es':rx(r'\b(?:el|la|una?|un \(1\)) ('+esbody+r') (?:estará |será |está )?(?:integrad[oa]|compuest[oa]) por ('+ns('es')+r') miembros\b')}
frintro=r"\b(?:le|la) ("+frbody+r") (?:ne peut (?:valablement )?délibérer(?: valablement)? que (?:si|lorsque)|ne délibère valablement que (?:si|lorsque)|délibère valablement (?:si|lorsque)) "
frratio=r'(?:les )?deux tiers(?: \(2/3\))?|la moitié|la majorité(?: absolue)?'
qpat={
'fr':[
 (rx(frintro+r'(?:au moins )?('+frratio+'|'+ns('fr')+r')(?: au moins)? (?:de ses|des) membres(?: au moins)? (?:y )?(?:est présente|sont présents)\b'),'auto'),
 (rx(r"\b(?:le|la) ("+frbody+r") ne peut (?:valablement )?délibérer(?: valablement)? qu['’]en présence d['’]au moins ("+ns('fr')+r") de ses membres\b"),'auto')],
'pt':[(rx(r'\bo ('+ptbody+r') (?:não pode(?:rá)? deliberar sem (?:que esteja presente a|a? ?presença da)|só pode(?:rá)? (?:deliberar|reunir|funcionar) (?:quando estiver presente a|com a presença da|estando presente a)|reúne com a presença da) maioria(?: absoluta)? dos seus membros(?: em exercício)?\b'),'majority')],
'es':[(rx(r'\b(?:el|la) ('+esbody+r') (?:sesionará con|deliberará válidamente con la presencia de) la mitad más (?:uno|1) de sus miembros\b'),'halfplus'),
 (rx(r'\bla ('+esbody+r') requiere de un quórum formado, al menos por ('+ns('es')+r') de sus miembros\b'),'auto')]
}
# Deliberately limited to provisions naming the majority operator and denominator.
# No default for bare 'maioria' or the antecedent of 'los mismos'.
decision={
 'fr':rx(r"\b(?:les décisions sont prises|(?:la commission|il|elle) prend ses décisions|(?:il|elle) décide) à la majorité(?: absolue)? (des voix|des membres présents)\b"),
 'pt':rx(r'\b(?:as (?:deliberações|decisões)(?: do conselho de administração)? (?:são|serão) tomadas|delibera) por maioria(?: absoluta| simples)? (dos votos(?: dos membros presentes)?|dos membros presentes|dos seus membros)\b'),
 'es':rx(r'\b(?:sus acuerdos se tomarán|sus decisiones serán adoptadas) por mayoría(?: simple| absoluta)? (de votos|de los miembros presentes)\b')}
ban=rx(r"(?:\b(?:sustitúyese|dá nova redação|passa a ter|inséré un article|est remplacé par|artigo único|remplacé comme suit)\b)")
right=rx(r"(?: que | et | ou | e | a | o | y | além | de entre | de los | ayant | au | élus et | votant| plus | outros? | autres? | efectivos| efetivos| presentes| permanentes| del | des | do | pour | com | en exercice|,? salvo|,? excepto|,? sauf|,? à l['’]exception|,? além|,? dont|,? inclu|,? entre |,? excepto|,? por cada|,? sem prejuízo|,? quando|,? à condition|,? exceto)")
def safe(x,m,quorum=False):
 t=x.t[m.end():].lower()
 if t.strip() and t.lstrip()[0] not in ':,;.':
  # Qualifiers after the noun can limit a total to a subgroup.
  if not quorum or not t.startswith(' e delibera por '):return False
 if re.search(r'(?i)\b(?:executivos|efetivos|efectivos|élus|suppléants|postes supplémentaires|outros membros|autres membres|otros miembros|miembros adicionales|sem direito a voto|acresce|inclui mais)\b',t[:150]):return False
 if quorum and t.startswith(' e delibera por '):return True
 return not right.match(t)

def heads(parts,l,pattern,quorum=False):
 out=defaultdict(list)
 for x in parts:
  if not re.search(pattern[0],x.t,re.I):continue
  for pat,val in pattern[1]:
   for m in pat.finditer(x.t):out[norm(m[1])].append((x,m,val,safe(x,m,quorum)))
 return out

def roster(l,x,m,v):
 if l!='pt':
  n=integer(l,m[2]);return x.atom(m,'number',v,'=',n) if n else None
 n=integer(l,m[3]);mx=m[2] or 'máximo' in m[0].lower()
 if n is None:return
 if not m[4]:return AND(x.atom(m,'number',v,'<=',n),x.atom(m,'nonempty body',v,'>=',1)) if mx else x.atom(m,'number',v,'=',n)
 b=integer(l,m[5]);kind=norm(m[4]);a=x.atom
 if b is None or mx or n>=b:return
 if kind=='a':return AND(a(m,'number',v,'>=',n),a(m,'number',v,'<=',b))
 return OR(a(m,'number',v,'=',n),a(m,'number',v,'=',b))

def quota(l,x,m,kind,v,u):
 if kind=='auto':
  t=norm(m[2]);kind='two thirds' if 'deux tiers' in t else 'half' if t=='la moitié' else 'majority' if t.startswith('la majorité') else 'number'
 if kind=='number':
  n=integer(l,m[2]);return x.atom(m,'number',v,'>=',n) if n else None
 n,d=(2,3) if kind=='two thirds' else (1,2)
 # “mitad más uno”: weaker conventional reading; label, don't silently round.
 if kind=='halfplus':kind='majority (half plus one: floor half, then add one)'
 return x.atom(m,kind,v,'>' if kind.startswith('majority') else '>=',Linear(((n,u),(1-d,v))))

# Exclusion screen also covers subsentential overrides and amendments
# to other business of the same body. Missing a question matters less than
# folding together two distinct seats or a special majority with a default.
limits=rx(r"\b(?:nonobstant|(?:par )?dérogation|sauf|excepté|à l['’]exception|ne sont pas applicables|en (?:exercice|activité)|(?:autre|seconde?|deuxième) (?:commission|conseil|comité)|aquando|enquanto|salvo|exc[eé]pto|exceto|ressalv\w*|em exercício|sem prejuízo|sin perjuicio|(?:otra|segunda) (?:junta|comi[sç]\w*)|no obstante|exceptu\w*|en funciones|en ejercicio)\b")
def collect(p,parts):
 l=p.meta['lang'];title=p.meta.get('title') or ''
 if l not in qpat or scope.amend.search(title) or ban.search(title):return
 sz=heads(parts,l,('mi?emb',[(size[l],'')]))
 if not sz:return
 qs=heads(parts,l,('mi?emb|quórum',qpat[l]),True)
 if not sz.keys()&qs.keys() or any(ban.search(x.t) for x in parts):return
 for name,ss in sz.items():
  if len(ss)!=1 or len(qs[name])!=1:continue
  x,m,_,ok=ss[0];y,z,kind,good=qs[name][0]
  if not (ok and good) or x.c==y.c:continue
  if limits.search(x.t) or limits.search(y.t):continue
  if len({tuple(str(p.scopes[c][k]) for k in ['in_force_from','in_force_to']) for c in (x.c,y.c)})!=1:continue
  def v(t):return Var(name,t,'people',frame='meeting')
  u,b=v('sitting members'),v('members present')
  r=roster(l,x,m,u);f=quota(l,y,z,kind,b,u)
  if not r or not f:continue
  rr=x.rule(m,name,role,'must',True,effect=r,frame='meeting')
  qr=y.rule(z,name,role,'must',True,effect=f,frame='meeting')
  sub=y.atom(z,'subset',b,'<=',u)
  p.bg.append((qr.source.label()+' present subset (personal attendance)',sub,[y.unknown()]))
  mm=list(decision[l].finditer(y.t))
  if len(mm)!=1:continue
  d=mm[0];sep=y.t[z.end():d.start()]
  if d.start()<z.end() or len(sep)>38 or not re.fullmatch(r'[ .\d,;:º\-]*(?:e )?',sep,re.I):continue
  if re.search(r'(?i)procur|représenté|representad|por delegação|sem voto|podera? de voto|par écrit|voto plural|sin voto|voix consultative',y.t):continue
  if y.t[d.end():].lstrip()[:1] not in ['.',',',';','']:continue
  if norm(d[0]).startswith('as deliberações do conselho de administração') and name!='conselho de administração':continue
  if l=='fr' and (norm(d[0]).startswith('la commission ') and name!='commission' or norm(d[0]).startswith('elle ') and name!='commission' or norm(d[0]).startswith('il ') and name=='commission'):continue
  if right.match(y.t[d.end():].lower()):continue
  t=norm(d[1]);den=u if t=='dos seus membros' else b if t in ['des membres présents','dos membros presentes','de los miembros presentes'] else None
  # Require binary vote and simple inequality. No abstentions by scenario only.
  yes,no,skip=v('for'),v('against'),v('not voting')
  majority=y.atom(d,'binary strict majority (votes)' if not den else 'strict majority of '+den.measure,yes,'>',no if not den else Linear(((1,den),(-1,yes))))
  count=y.atom(d,'binary vote',b,'=',Linear(((1,yes),(1,no),(1,skip))))
  p.bg.append((y.span(d).label()+' votes + nonvoters = present',count,[y.unknown()]))
  w=y.rule(d,name,'adopt decision','diagnostic',True,effect=majority,frame='vote')
  minority=y.atom(d,'scenario: support below one third of roster',u,'>',Linear(((3,yes),)))
  full=y.atom(d,'scenario: no abstentions',skip,'=',0)
  if not hasattr(p,'minority'):p.minority=[]
  p.minority.append((rr,qr,w,minority,full))

def asks(p):
 from compose import Ask
 for r,q,w,small,full in getattr(p,'minority',[]):
  if any(t.id in p.blocked for t in [r,q,w]):continue
  terms=[(t.source.label(),t.effect) for t in (r,q,w)]+[(w.source.label()+' less than a third',small),(w.source.label()+' if no abstention',full)]
  controls=[('without '+k,AND(*(e for l,e in terms if k!=l))) for k,f in terms]
  # Structural sensitivity, NOT a legal defect even if unreachable.
  yield Ask('support',terms,'unsat',controls,[r.id,q.id,w.id],r.open+q.open+w.open)
