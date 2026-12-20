"""Print-level concordance only. The input selects a single citation (or matched paragraphs).
No fallback by inferred document number. Reject vague or multiple targets."""
from bind import *
import re,copy
# citation language profiles, anchored to the complete excerpt
lex={
'en':(r'(?:article|section)',r'(?:\([0-9a-z]+\))* of the (?:federal )?constitution'),
'de':(r'Art\.',r'(?: Abs\. \d+)?(?: Nr\. \d+)? (?:des Grundgesetzes|der Bundesverfassung|GG|BV)'),
'es':(r'artículo',r'(?:,? (?:inciso [0-9]+|fracción [IVXLC]+))? de la Constitución (?:Nacional|política de los estados unidos mexicanos)'),
'pt':(r'artigo',r'(?:, (?:incisos )?[IVXLC]+(?:, [IVXLC]+)*(?: e [IVXLC]+)?), da Constituição Federal')}
roman=r'(?:I{1,3}|IV|VI{0,3}|IX|X)';num=r'[1-9][0-9]{0,3}[A-Za-z]{0,2}'
def regex(lang,s,t):
 require(lang in lex);k,e=lex[lang];m=re.fullmatch(k+' ('+num+')'+e,s,re.I);us=False
 if not m and lang=='en':
  m=re.fullmatch(r'Section [0-9]+ of Article ('+roman+r') of the United States Constitution',s);us=True
 require(m,'unparsed constitutional excerpt');h=re.match(r'^(?:#+ )?(?:(?:Article\.?|Section|Art\.|Artikel|Artículo) )?('+ (roman if us else num)+r')(?=\.?(?:$| ))',t)
 require(h,'no initial target label')
 return [[A(i,*p.span(1),p[1],'top level only, retaining letters and Roman notation')] for i,p in enumerate([m,h])]

def token(lang,s,t):
 def words(u):return [(x[0],x.start(),x.end()) for x in re.finditer(r'[^\W_]+|[^\w\s]|_',u)]
 a=words(s);b=words(t);w=[p[0].lower() for p in a];marker={'en':{'article','section'},'de':{'art'},'es':{'artículo'},'pt':{'artigo'}}
 require(lang in marker);roman_mode=False
 if w[-3:]==['united','states','constitution'] and lang=='en':
  require(w[:1]==['section'] and w[1].isdecimal() and w[2:4]==['of','article'] and w[5:7]==['of','the'] and len(a)==10);idx=4;roman_mode=True
 else:
  require(w[0] in marker[lang] and len(set(w[1:])&marker[lang])==0)
  idx=1+(w[1]=='.');rest=w[idx+1:];
  if lang=='en':
   while rest and rest[0]=='(':
    require(rest[1].isalnum() and rest[2]==')');rest=rest[3:]
   require(rest in [['of','the','constitution'],['of','the','federal','constitution']])
  else:
   endings={'es':['nacional','mexicanos'],'pt':['federal'],'de':['bv','gg','grundgesetzes','bundesverfassung']}
   require(rest[-1] in endings[lang]);require(lang=='de' or any(p in rest for p in ['constitución','constituição']))
 k=0
 while b[k][0]=='#':k+=1
 if b[k][0].lower() in ['article','section','art','artikel','artículo']:
  k+=1
  if b[k][0]=='.':k+=1
 def cell(i,u,p):
  v,l,r=p
  if roman_mode:require(v in 'I II III IV V VI VII VIII IX X'.split())
  else:
   j=0
   while j<len(v) and v[j].isdigit():j+=1
   require(v.isascii() and 0<j<=4 and v[0]!='0' and (not v[j:] or v[j:].isalpha() and len(v)-j<=2))
  return [B(i,u,l,r,v)]
 return [cell(0,s,a[idx]),cell(1,t,b[k])]

# Paired excerpts of the Statute (one containing paragraph on each side).
def frames(h,s,j,t):
 require(h==j.removeprefix('## ') and re.fullmatch('Artículo [1-9][0-9]*\\. .+',h),'unmatched heading')
 cells=[];patterns=[]
 for d,u in [(1,s),(3,t)]:
  hits=list(re.finditer(r'\bartículo ([1-9][0-9]*\.[1-9][0-9]*\.[1-9][0-9]*(?: y [1-9][0-9]*)?) de la Constitución\b',u));require(len(hits)==1 and u.count('Constitución')==1)
  m=hits[0];x,y=m.span(1);patterns.append((u[:x],u[y:]));require(len(u[:x])>=24,'not enough context')
  cells.append([A(d,x,y,m[1].replace(' y ',':'),'whole dotted key. A colon retains the second item at the same level if present')])
 require(patterns[0]==patterns[1],'different paragraphs')
 return cells

def dotted(h,s,j,t):
 require(h.split()==[p for p in j.split() if p!='##'])
 cells=[];masks=[]
 for d,u in [(1,s),(3,t)]:
  w=u.split();require(w.count('artículo')==1);n=w.index('artículo')+1
  def number(v):require(v.isdecimal() and str(int(v))==v and int(v)>0);return v
  z=w[n].split('.');require(len(z)==3);v='.'.join(map(number,z));q=n+1
  if w[q]=='y':v+=':'+number(w[q+1]);q+=2
  require(w[q:q+2]==['de','la'] and w[q+2].rstrip('.,;:')=='Constitución');masks.append(w[:n]+w[q:])
  a=u.index(' artículo ')+len(' artículo ');b=u.index(' de la Constitución',a);cells.append([B(d,u,a,b,v)])
 require(masks[0]==masks[1] and len(masks[0])>=10,'insufficient or different context');return cells

def translate(q):
 k=q['type'];d=q['docs'];x=[p['text'] for p in d];l=d[0]['lang'];require(all(p['lang']==l for p in d))
 if k=='federal':
  require(len(x)==4 and l=='es');require(d[0]['ref']!=d[2]['ref'] and d[1]['ref']!=d[3]['ref'])
  return combine(q,frames(*x),dotted(*x),'printed dotted citations in queries about central authority (including autonomous regions)',
   ('Compare matching paragraphs of the same article of the Catalan Statute in two held copies. Test just the supplied occurrence, not every citation in the article.',
    'Treat the two transcriptions as corresponding at the snapshot only. Shared underlying source; no inference about federal status, power, validity or legal effect.'),'paired frames','dotted scanner')
 require(k=='constitutional' and len(x)==2)
 return combine(q,regex(l,*x),token(l,*x),'highest printed article or section labels as spelled',
   ('If this is the governing constitution and the supplied heading is the intended target, compare just its label. Here authoritative means that supplied heading by hypothesis.',
    'Compare top-level references only. No check of subparts, edition, legal status or actual intended destination.'),'whole citation grammar','citation token walk')

def checks():
 def trial2(v,k,l,*txt):trial(dict(type=k,id='c',source='test',docs=[doc(t,str(i),l) for i,t in enumerate(txt)]),translate,v)
 for l,x,h,z in [('en','Article 21A(1) of the Constitution','# Article 21A. Title','21A'),('en','Section 3 of Article II of the United States Constitution','# Article. II.','II'),('es','artículo 51 de la Constitución Nacional','# Art. 51','51'),('de','Art. 12 BV','# Art. 12 Recht','12'),('pt','artigo 10, X, da Constituição Federal','Art. 10. Texto','10')]:
  for y,v in [(h,False),(h.replace(z,'III' if z=='II' else '30'),True),('# PART VI',None),('Article 12Na1',None)]:trial2(v,'constitutional',l,x,y)
  trial2(None,'constitutional',l,x+' or '+x,h)
 h='Artículo 10. Competencia.';s='Es de aplicación en todo el territorio sin perjuicio del artículo 149.1.2 y 3 de la Constitución.'
 for y,v in [(s,False),(s.replace('2 y 3','2 y 4'),True),(s.replace('sin','con'),None),(s+s,None),(s.replace('2 y 3','-1'),None)]:trial2(v,'federal','es',h,s,'## '+h,y)
 print('30 controls (6 positive, 6 negative, 18 unknown)')

def broken(c):
 d=copy.deepcopy(c['reader_card']);x=c['rows'][0][0];t=d['readback'];v=x+'7';d['readback']=t.replace(' '+x+' because',' '+v+' because',1).replace('value '+x+' differ','value '+v+' differ');require(t!=d['readback']);return d

def sample():return read('citations/sample.json')
def drafts():
 out={}
 for q in sample():
  try:y=grounded(translate(q))['rows']
  except (IndexError,ValueError,KeyError):y=None
  out[q['id']]=y
 once('citations/drafts.json',out);return out

def cards():
 seen=set()
 for q in sample():
  h=tuple(p['text'] for p in q['docs']);
  if h not in seen:yield q
  seen.add(h)

if __name__=='__main__':
 drafts();batch('citations',cards,translate,checks,'back.json','h12',broken)
