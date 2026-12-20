"""Controlled legislative schedule: independent of unstructured text.
§N [Area]: Actor MODE action IF factor AND ... ; cross-references §M
Each heading and cell must parse; failures are not partial passes.
"""
from ir import *
keys='must-not must may condition exception definition field if and unless subject-to notwithstanding requires except effect age years service months seats count date resident employee relative type local member'.split()
rows={
'en':'must not|must|may|condition|exception|means|field|if|and|unless|subject to|notwithstanding|requires|except|result|age|years|service|months|capacity|seats|date|resident|employed|related|class|local|qualified',
'fr':'ne doit pas|doit|peut|condition|exception|désigne|champ|si|et|sauf si|sous réserve de|nonobstant|requiert|sauf|résultat|âge|ans|service|mois|capacité|places|date|résident|employé|apparenté|classe|local|qualifié',
'es':'no debe|debe|puede|condición|excepción|significa|ámbito|si|y|salvo si|con sujeción a|no obstante|requiere|excepto|resultado|edad|años|servicio|meses|capacidad|plazas|fecha|residente|empleado|pariente|clase|local|cualificado',
'pt':'não deve|deve|pode|condição|exceção|significa|âmbito|se|e|salvo se|sujeito a|não obstante|requer|exceto|resultado|idade|anos|serviço|meses|capacidade|lugares|data|residente|empregado|parente|classe|local|qualificado',
'de':'darf nicht|muss|darf|Bedingung|Ausnahme|bedeutet|Bereich|wenn|und|außer wenn|vorbehaltlich|ungeachtet|erfordert|außer|Ergebnis|Alter|Jahre|Dienstzeit|Monate|Kapazität|Sitze|Datum|ansässig|beschäftigt|verwandt|Klasse|lokal|qualifiziert',
'pl':'nie może|musi|może|warunek|wyjątek|oznacza|zakres|jeżeli|oraz|chyba że|z zastrzeżeniem|niezależnie od|wymaga|poza|wynik|wiek|lat|staż|miesięcy|pojemność|miejsc|data|rezydent|zatrudniony|krewny|klasa|lokalny|uprawniony',
'ru':'не должен|должен|может|условие|исключение|означает|сфера|если|и|если только не|с учетом|несмотря на|требует|кроме|результат|возраст|лет|стаж|месяцев|вместимость|мест|дата|резидент|работник|родственник|класс|местный|квалифицированный',
'ar':'يجب ألا|يجب|يجوز|شرط|استثناء|يعني|مجال|إذا|و|إلا إذا|مع مراعاة|على الرغم من|يتطلب|باستثناء|نتيجة|العمر|سنة|الخدمة|أشهر|السعة|مقاعد|التاريخ|مقيم|موظف|قريب|فئة|محلي|مؤهل'}
words={k:dict(zip(keys,s.split('|'),strict=True)) for k,s in rows.items()}

def schedule(p,c):
 t=p.text[c];w=words[p.meta['lang']];inv={v:k for k,v in w.items()};reg='|'.join(map(re.escape,list(w.values())[:7]));segments=t.split('; ')
 m=re.fullmatch(r'§(\d+) \[([^\]]+)\]: (.+?) ('+reg+r') (.+?) '+w['if']+r' (.+)',segments[0]);
 if not m:raise ValueError('shape')
 num,place,sub,mode,act,prem=m.groups();mode=inv[mode];who=norm(sub);target=norm(act);rid='§'+num
 tokens=reg+'|'+re.escape(w['if'])
 if not who or not target or place!=norm(place) and place!=norm(place).upper() or re.search(r'(?:^|\s)(?:'+tokens+r')(?=$|\s)',sub+' '+act) or not re.fullmatch(r'[1-9][0-9]*',num):raise ValueError('ambiguous header')
 if rid in p.rules:raise ValueError('duplicate')
 def key(axis,unit='bool'):return Var(who,axis,unit,frame='schedule:'+place)
 def literal(x,i):
  s=p.span(c,i,i+len(x));assert s.words==x
  for k,kind in [('resident','status'),('employee','status'),('relative','relation'),('member','term')]:
   if x==w[k]:return p.atom(s,kind,key(k))
  if x==w['type']+' '+w['local']:return p.atom(s,'category',key('class:local'))
  pat=re.fullmatch(r'(.+?) (<=|>=|=|>|<) (\d+)(?: (.+))?',x)
  if pat:
   axis,op,n,u=pat.groups();axis=inv[axis];unit=inv[u];
   if (axis,unit) in [('age','years'),('service','months'),('seats','count')]:
    return p.atom(s,'number',key(axis,'seats' if unit=='count' else unit),op,int(n))
  pat=re.fullmatch(w['date']+r' (<=|>=|=|>|<) (\d{4}-\d\d-\d\d)',x)
  if pat:return p.atom(s,'date',key('date','ordinal-day'),pat[1],datetime.date.fromisoformat(pat[2]).toordinal())
  raise ValueError('unrecognised')
 def conj(x,i):
  bits=[];sep=' '+w['and']+' '
  for f in x.split(sep):bits.append(literal(f,i));i+=len(f)+len(sep)
  return AND(*bits)
 r=Rule(rid,p.span(c),who,target,mode,conj(prem,m.start(6)),place=place,frame='schedule')
 if mode=='definition':
  if act!=w['member']:raise ValueError('undefined head')
  r.effect=literal(act,m.start(5))
 offset=len(segments[0])+2
 for branch in segments[1:]:
  for k in ['unless','effect','except','subject-to','notwithstanding','requires']:
   if branch.startswith(w[k]+' '):
    x=branch[len(w[k])+1:];start=offset+len(w[k])+1
    if k=='unless' and r.unless is False:r.unless=conj(x,start)
    elif k=='effect' and r.effect is True:r.effect=conj(x,start)
    elif k not in ['unless','effect'] and re.fullmatch(r'§\d+',x):r.links.append((k,x,p.span(c,offset,offset+len(branch))))
    else:raise ValueError('bad edge')
    break
  else:raise ValueError('unknown continuation')
  offset+=len(branch)+2
 return p.add(r)

# A closed *hypothetical schedule*, not a translation of the host act.
# Cross references are only within one schedule, person, action and place.
# A result is a nonempty interval on the separate output capacity of
# that action. We intentionally reject mixed input/output roles.
def finish(p,broken):
 sheet=[r for r in p.rules.values() if r.frame=='schedule']
 if not sheet:return
 def issue(r,reason):broken.append(p.unknown(r.source,reason))
 positive=('must','may','must-not');byid={r.id:r for r in sheet}
 outputs=set();inputs=set();fields=Counter();graph=defaultdict(set);roles=defaultdict(set)
 for r in sheet:
  inputs.update(p.vars(AND(r.guard,r.unless)))
  if r.mode=='field':fields[r.group()]+=1
  if r.mode=='definition' and (r.links or r.unless is not False):issue(r,'conditional or linked definition')
  if r.effect is not True and r.mode!='definition':
   atoms=[p.atoms[i] for i in leaves(r.effect)]
   if r.mode!='must' or not atoms or any(a.kind!='number' or a.var.measure!='seats' for a in atoms):issue(r,'only duties can constrain output capacity');continue
   lo=0;hi=None
   for a in atoms:
    outputs.add(a.var);roles[a.var].add(r.action);n=a.value
    if a.op in ('=','>','>='):lo=max(lo,n+(a.op=='>'))
    if a.op in ('=','<','<='):hi=min(hi if hi!=None else n,n-(a.op=='<'))
   if hi!=None and hi<lo:issue(r,'infeasible capacity effect alone')
  for i in leaves(AND(r.guard,r.unless,r.effect)):
   a=p.atoms[i]
   if a.kind=='term' and a.var not in p.defined:broken.append(p.unknown(a.source,'no definition'))
  if r.open:broken.extend(r.open)
 if outputs&inputs or any(len(v)>1 for v in roles.values()):issue(sheet[0],'inconsistent input/output or output identity')
 if any(n>1 for n in fields.values()):issue(sheet[0],'multiple fields for one case')
 # Direction reversal must not permit an edge whose origin is a non-rule.
 links=[(r,k,j,s)for r in sheet for k,j,s in r.links]
 for r in sheet:r.links=[]
 for r,k,j,s in links:
  t=byid.get(j)
  if not t or r.group()!=t.group() or t.mode not in {'requires':['condition'],'except':['exception']}.get(k,positive) or (r.mode not in positive and k in ('subject-to','notwithstanding')) or r.mode=='definition':
   broken.append(p.unknown(s,'bad reference, role or scope'));continue
  if k=='notwithstanding':r,t,k=t,r,'subject-to'
  if t.id in graph[r.id]:broken.append(p.unknown(s,'duplicate reference'));continue
  r.links.append((k,t.id,s));graph[r.id].add(t.id)
 # Bound expansion, including repeated paths through a DAG.
 def visit(i,path,b):
  if i in path or len(path)>16 or b<=0:raise ValueError('schedule cycle, depth or expansion')
  b-=1
  for j in graph[i]:b=visit(j,path|{i},b)
  return b
 try:
  for r in sheet:visit(r.id,set(),128)
 except ValueError as err:
  issue(r,str(err))
  # Keep the source edges for export but reject this plan wholesale.
  p.blocked.update(byid);p.drop['invalid reference graph']+=1
 if broken:
  for r in sheet:r.open=list(dict.fromkeys([*r.open,*broken]))
